#!/usr/bin/env python3
"""Corre los generadores de resúmenes visuales, cheat sheets y bloques de los artículos (datos/generadores.yml)
y deja su HTML adaptado al portal.

Cada generador vive junto a sus datos (<sección>/data/<tema>/…) y escribe un fragmento en una carpeta temporal;
este script lo convierte en documento del portal con el contrato de alto, tema e «ir a la sección»
(mismas funciones que scripts/qmd_a_myst.py): un resumen visual → <carpeta>/_<slug>-resumen-visual.html;
un bloque → bloques-html/<id>.html.

Uso: python3 scripts/generar_html.py [--comprobar] [--red] [filtro …]
  filtro       solo los generadores cuya ruta contiene ese texto (p. ej., dofa, pnd)
  --comprobar  no escribe: dice qué cambiaría y sale con código 1 si hay diferencias
  --red        incluye los generadores que consultan servicios en línea (red: true)
"""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import qmd_a_myst as Q  # noqa: E402

RAIZ = Q.RAIZ
BASE = RAIZ / "scripts/resumen_visual/crc_base.py"


def adaptar(h: str, destino: str) -> str:
    if destino.endswith("-resumen-visual.html"):
        return Q.rv_documento(h)[1]
    if destino.startswith("bloques-html/"):
        return Q.documento(h, Path(destino).stem)
    raise SystemExit(f"destino sin tipo conocido: {destino}")


def correr(g: dict, tmp: Path) -> dict[str, str]:
    sub = lambda a: a.format(base=BASE, tmp=tmp, raiz=RAIZ)
    script = RAIZ / g["generador"]
    entorno = {**os.environ, **{k: sub(v) for k, v in g.get("entorno", {}).items()}}
    for cmd in g.get("antes", []):
        previo = RAIZ / cmd[0]
        subprocess.run([sys.executable, str(previo), *map(sub, cmd[1:])], cwd=previo.parent, check=True,
                       env=entorno, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(script), *map(sub, g.get("args", []))], cwd=script.parent, check=True,
                   env=entorno, stdout=subprocess.DEVNULL)
    return {dst: adaptar((tmp / frag).read_text(encoding="utf-8"), dst) for frag, dst in g["salidas"].items()}


def main():
    comprobar = "--comprobar" in sys.argv
    red = "--red" in sys.argv
    filtros = [a for a in sys.argv[1:] if not a.startswith("--")]
    gens = yaml.safe_load((RAIZ / "datos/generadores.yml").read_text(encoding="utf-8"))
    cambios, omitidos = [], []
    for g in gens:
        if filtros and not any(f in g["generador"] for f in filtros):
            continue
        if g.get("red") and not red:
            omitidos.append(g["generador"])
            continue
        pdfs = {RAIZ / x: (RAIZ / x).read_bytes() for x in g.get("pdf", []) if (RAIZ / x).exists()}
        with tempfile.TemporaryDirectory() as t:
            resultado = correr(g, Path(t))
        if comprobar:   # el generador escribe su PDF directamente: se deja como estaba
            for x, datos in pdfs.items():
                x.write_bytes(datos)
        if True:
            for dst, html in resultado.items():
                p = RAIZ / dst
                if p.exists() and p.read_text(encoding="utf-8") == html:
                    continue
                cambios.append(dst)
                if not comprobar:
                    p.write_text(html, encoding="utf-8")
    verbo = "con diferencias" if comprobar else "actualizados"
    print(f"{len(cambios)} archivos {verbo}" + (":" if cambios else "."))
    for c in cambios:
        print("  ", c)
    if omitidos:
        print("Sin correr (consultan la red; usa --red):", ", ".join(omitidos))
    sys.exit(1 if (comprobar and cambios) else 0)


if __name__ == "__main__":
    main()
