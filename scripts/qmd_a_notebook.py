#!/usr/bin/env python3
"""Convierte una página Quarto con código ejecutable (Python o R) en un notebook del portal con sus salidas guardadas.

El portal no ejecuta código: MyST muestra las salidas guardadas en el .ipynb (Plotly interactivo incluido).
Pasos:
  1. scripts/qmd_a_myst.py convierte la página como siempre (texto, anclas, resúmenes visuales, bloques HTML…);
  2. `jupyter nbconvert --execute` ejecuta los bloques del .qmd en su carpeta de fuentes/
     (kernel python3, o ir si los bloques son {r}); una celda final calcula las expresiones en línea `{python} …`;
  3. se arma <destino>.ipynb: celdas Markdown con el texto convertido y celdas de código con sus salidas.
     echo: false → la celda oculta su código (remove-input); code-fold → código plegado (hide-input);
     una celda sin salida y con echo: false se quita (remove-cell).

Uso: python3 scripts/qmd_a_notebook.py <ruta en fuentes/ .qmd> <ruta portal .ipynb> [--toc] [--padre archivo.md] [--forzar]
La fuente está en fuentes/ (estructura de MR-Web, de donde vino; ver fuentes/README.md). Volver a correrlo
actualiza datos y figuras; el notebook no se edita a mano.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import qmd_a_myst as Q  # noqa: E402

VALLA = re.compile(r"^(`{3,})\s*\{(python|r)\b[^}]*\}\s*$")


def ejecutar(src: Path, lenguaje: str, inline: list[str]) -> list[dict]:
    """Celdas de código ejecutadas (en orden) y, al final, el valor de cada expresión en línea."""
    kernel = "ir" if lenguaje == "r" else "python3"
    # los bloques {python}/{r} del .qmd, en orden (quarto convert no separa los {r} de knitr)
    lineas, celdas, i = src.read_text(encoding="utf-8").splitlines(), [], 0
    while i < len(lineas):
        m = VALLA.match(lineas[i])
        if m:
            fin = i + 1
            while fin < len(lineas) and not lineas[fin].startswith(m.group(1)):
                fin += 1
            celdas.append({"cell_type": "code", "metadata": {}, "source": "\n".join(lineas[i + 1:fin]),
                           "outputs": [], "execution_count": None})
            i = fin
        i += 1
    nb = {"cells": celdas, "nbformat": 4, "nbformat_minor": 5,
          "metadata": {"kernelspec": {"name": kernel, "display_name": kernel, "language": lenguaje}}}
    if not celdas:
        sys.exit("La página no tiene bloques {python} ni {r}: usa scripts/qmd_a_myst.py")
    if inline:
        if lenguaje == "r":
            sys.exit("Expresiones en línea {r}: no implementado")
        codigo = ("import json as _j\nprint('@@INLINE@@' + _j.dumps([str(eval(_e)) for _e in " + json.dumps(inline) + "]))")
        nb["cells"].append({"cell_type": "code", "metadata": {}, "source": codigo, "outputs": [], "execution_count": None})
    # se ejecuta junto a la página, para que las rutas relativas a sus datos funcionen
    tmp_nb = src.parent / f"_tmp-{src.stem}-ejecutar.ipynb"
    tmp_nb.write_text(json.dumps(nb), encoding="utf-8")
    try:
        r = subprocess.run(["jupyter", "nbconvert", "--to", "notebook", "--execute", "--inplace",
                            f"--ExecutePreprocessor.kernel_name={kernel}", "--ExecutePreprocessor.timeout=1200",
                            str(tmp_nb)], capture_output=True, text=True)
        if r.returncode:
            sys.exit("Falló la ejecución:\n" + r.stderr[-2500:])
        hecho = json.loads(tmp_nb.read_text(encoding="utf-8"))
    finally:
        tmp_nb.unlink(missing_ok=True)
    return [c for c in hecho["cells"] if c["cell_type"] == "code"]


def opciones(codigo: str) -> dict[str, str]:
    return {m.group(1): m.group(2).strip().strip('"') for m in re.finditer(r"^#\|\s*([\w-]+):\s*(.*)$", codigo, re.M)}


def main():
    # Fuentes de estas páginas: fuentes/ del portal (misma estructura de MR-Web; ver fuentes/README.md)
    Q.MRWEB = Q.RAIZ / "fuentes"
    args = [a for i, a in enumerate(sys.argv[1:], 1) if not a.startswith("--") and sys.argv[i - 1] != "--padre"]
    if len(args) != 2 or not args[1].endswith(".ipynb"):
        sys.exit(__doc__)
    src_rel, dst_rel = args
    origen, destino = Q.MRWEB / src_rel, Q.RAIZ / dst_rel
    if destino.exists() and "--forzar" not in sys.argv:
        sys.exit(f"Ya existe {dst_rel} (usa --forzar)")
    qmd = origen.read_text(encoding="utf-8")
    fm = yaml_fm(qmd)
    lenguaje = "r" if re.search(r"^```\s*\{r\b", qmd, re.M) else "python"
    eco_global = str((fm.get("execute") or {}).get("echo", fm.get("echo", True))).lower() != "false"
    plegar = bool(((fm.get("format") or {}).get("html") or {}).get("code-fold")) if isinstance(fm.get("format"), dict) else False

    # 1. texto convertido (los bloques ejecutables quedan como vallas {python}/{r} tras una marca MIGRAR)
    texto, marcas, copias = Q.convertir(src_rel, dst_rel.removesuffix(".ipynb") + ".md")
    generados = dict(Q.GENERADOS)
    inline = list(dict.fromkeys(m.strip() for m in re.findall(r"(?<!`)`\{(?:python|r)\} +([^`\n]+)`", texto)))

    # 2. ejecución
    celdas = ejecutar(origen, lenguaje, inline)
    valores = []
    if inline:
        sal = "".join("".join(o.get("text", "")) for o in celdas[-1].get("outputs", []) if o.get("output_type") == "stream")
        valores = json.loads(sal.split("@@INLINE@@", 1)[1].strip().splitlines()[0])
        celdas = celdas[:-1]
        for e, v in zip(inline, valores):
            texto = re.sub(r"(?<!`)`\{(?:python|r)\} +" + re.escape(e) + r" *`", lambda _m: v, texto)

    # 3. armar el notebook
    fm_txt, cuerpo = re.match(r"^(---\n.*?\n---\n)(.*)$", texto, re.S).groups()
    md_celdas, nb_celdas, buf, k = [], [], [], 0
    lineas = cuerpo.splitlines()
    i = 0

    def cerrar_md():
        t = "\n".join(buf).strip()
        t = re.sub(r"\n*<!-- MIGRAR: bloque (?:python|r) ejecutable[^>]*-->\s*$", "", t).strip()
        if t:
            nb_celdas.append({"cell_type": "markdown", "metadata": {}, "source": t})
        buf.clear()

    buf.append(fm_txt.strip())
    while i < len(lineas):
        m = VALLA.match(lineas[i])
        if not m:
            buf.append(lineas[i]); i += 1
            continue
        fin = i + 1
        while fin < len(lineas) and not lineas[fin].startswith(m.group(1)):
            fin += 1
        codigo = "\n".join(lineas[i + 1:fin])
        cerrar_md()
        ejecutada = celdas[k]; k += 1
        if "".join(ejecutada["source"]).strip().splitlines()[:1] != codigo.strip().splitlines()[:1]:
            sys.exit(f"La celda {k} no coincide con el bloque de la página: {codigo[:60]!r}")
        op = opciones(codigo)
        eco = str(op.get("echo", eco_global)).lower() not in ("false", "fenced")
        tags = []
        if not eco:
            tags.append("remove-cell" if not ejecutada.get("outputs") else "remove-input")
        elif plegar or op.get("code-fold") in ("true", "show"):
            tags.append("hide-input")
        salidas = [o for o in ejecutada.get("outputs", []) if not (o.get("output_type") == "stream" and o.get("name") == "stderr")]
        for o in salidas:  # MyST muestra text/markdown como texto plano: se pasa a HTML con el Pandoc de Quarto
            d = o.get("data", {})
            if "text/markdown" in d and "text/html" not in d:
                md = "".join(d["text/markdown"]) if isinstance(d["text/markdown"], list) else d["text/markdown"]
                d["text/html"] = subprocess.run(["quarto", "pandoc", "-f", "markdown", "-t", "html"], input=md,
                                                capture_output=True, text=True, check=True).stdout
                del d["text/markdown"]
                d.pop("text/plain", None)
        nb_celdas.append({"cell_type": "code", "metadata": {"tags": tags} if tags else {}, "source": codigo,
                          "outputs": salidas, "execution_count": ejecutada.get("execution_count")})
        i = fin + 1
    cerrar_md()
    if k != len(celdas):
        sys.exit(f"Quedaron {len(celdas) - k} celdas ejecutadas sin bloque en la página")
    # el front matter va en la primera celda Markdown: se une a lo que siga
    nb = {"cells": nb_celdas, "nbformat": 4, "nbformat_minor": 5,
          "metadata": {"kernelspec": {"name": "ir" if lenguaje == "r" else "python3",
                                      "display_name": "R" if lenguaje == "r" else "Python 3",
                                      "language": lenguaje}, "language_info": {"name": lenguaje}}}
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
    for dst, contenido in generados.items():
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(contenido, dst) if isinstance(contenido, Path) else dst.write_text(contenido, encoding="utf-8")
    for rel, dst in copias.items():
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(Q.MRWEB / rel, dst)
    Q.registrar(src_rel, dst_rel)
    if "--toc" in sys.argv:
        Q.agregar_toc(dst_rel, sys.argv[sys.argv.index("--padre") + 1] if "--padre" in sys.argv else None)
    resto = [x for x in dict.fromkeys(marcas) if not re.match(r"código ejecutable (python|r)$", x)]
    print(f"{src_rel} → {dst_rel}: {k} celdas de código, {len(inline)} expresiones en línea"
          + (f", {len(generados)} archivos generados" if generados else ""))
    for x in resto:
        print("  MIGRAR", x)
    sys.exit(2 if resto else 0)


def yaml_fm(t: str) -> dict:
    import yaml
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", t, re.S)
    return (yaml.safe_load(m.group(1)) or {}) if m else {}


if __name__ == "__main__":
    main()
