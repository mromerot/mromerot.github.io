"""Verifica el «Sistema de conocimiento» antes de publicar. Sale con código 1 si algo falla.

Comprobaciones:
  1. Regenerar es estable: tras una pasada de construir.py, una segunda no cambia nada.
  2. Cada sección del toc tiene al menos una tarjeta, y no hay tarjetas repetidas dentro de una sección
     (sin contar la pestaña «Todas», que las repite a propósito).
  3. Las páginas de MR-Web enlazadas existen en la copia local (MR-Web/docs/…).
  4. Los enlaces externos (tarjetas, productos, perfiles, cambios) responden 2xx/3xx.  --sin-red la omite.
  5. Si existe _build/html: cada página del toc se compiló y lleva los dos scripts inyectados.

Uso:  python3 scripts/verificar.py [--sin-red]
"""
from __future__ import annotations

import re
import subprocess
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent
CONF = yaml.safe_load((RAIZ / "datos/secciones.yml").read_text(encoding="utf-8"))
MRWEB = (RAIZ / CONF["mrweb"]["ruta_local"]).resolve()
URL_BASE = CONF["mrweb"]["url_base"]
SCRIPTS = ["sidebar-animado.js", "filtro-tags.js", "espanol.js", "resumen-visual.js"]

fallos: list[str] = []


def ok(msg: str) -> None:
    print(f"  ✓ {msg}")


def mal(msg: str) -> None:
    print(f"  ✗ {msg}")
    fallos.append(msg)


def construir() -> str:
    r = subprocess.run([sys.executable, str(RAIZ / "scripts/construir.py")], capture_output=True, text=True)
    if r.returncode:
        mal(f"construir.py falló:\n{r.stderr.strip()}")
        return ""
    return r.stdout


def estable() -> None:
    print("1. Regenerar es estable")
    construir()
    salida = construir()
    linea = next((l for l in salida.splitlines() if l.startswith("cambiados:")), "")
    if linea.strip() == "cambiados: ninguno":
        ok("la segunda pasada no cambia ningún archivo")
    elif salida:
        mal(f"la segunda pasada cambió archivos ({linea})")


def secciones() -> list[str]:
    print("2. Tarjetas por sección")
    urls = []
    for sec in CONF["secciones"]:
        texto = (RAIZ / f"{sec['id']}.md").read_text(encoding="utf-8")
        if sec.get("podcast"):  # lista de audios, no tarjetas: cada <sección>/audio/<slug>.mp3 una sola vez
            listados = re.findall(r"pod-src-([a-z0-9-]+)", texto)
            audios = [m.stem for g in ("*/audio/*.mp3", "[!_]*/*/audio/*.mp3") for m in RAIZ.glob(g)]
            if sorted(listados) == sorted(audios):
                ok(f"{sec['titulo']}: {len(listados)} pódcast, los mismos que hay en <sección>/audio/")
            else:
                mal(f"{sec['titulo']}: la lista no coincide con los audios {sorted(set(listados) ^ set(audios)) or 'repetidos'}")
            continue
        # La pestaña «Todas» repite las tarjetas: se cuentan solo las de fuera de ella o, si no hay pestañas, todas.
        partes = re.split(r":::\{tab-item\} ", texto)
        cuerpo = "".join(partes[2:]) if len(partes) > 2 else texto
        hrefs = re.findall(r'<a class="tarjeta" href="([^"]+)"', cuerpo)
        if not hrefs and not sec.get("fuentes") and not sec.get("productos"):
            print(f"  · {sec['titulo']}: sin tarjetas todavía (sección del portal sin fuentes en MR-Web)")
        elif not hrefs:
            mal(f"{sec['titulo']}: sin tarjetas")
            continue
        repetidas = sorted({h for h in hrefs if hrefs.count(h) > 1})
        if repetidas:
            mal(f"{sec['titulo']}: tarjetas repetidas {repetidas}")
        else:
            ok(f"{sec['titulo']}: {len(hrefs)} tarjeta{'' if len(hrefs) == 1 else 's'}")
        urls += hrefs
    return urls


def locales(urls: list[str]) -> None:
    print("3. Páginas de MR-Web en la copia local")
    faltan = [u for u in set(urls) if u.startswith(URL_BASE)
              and not (MRWEB / "docs" / u[len(URL_BASE):].split("#")[0]).exists()]
    for u in sorted(faltan):
        mal(f"no existe en MR-Web/docs: {u}")
    if not faltan:
        ok(f"{sum(u.startswith(URL_BASE) for u in set(urls))} páginas encontradas")
    propios = sorted(u for u in set(urls) if u.startswith("/"))
    for u in propios:
        base = RAIZ / u[1:].split("#")[0]
        if not (base.with_name(base.name + ".md").exists() or base.with_name(base.name + ".ipynb").exists()):
            mal(f"tarjeta a un artículo propio que no existe: {u}")
    if propios:
        ok(f"{len(propios)} páginas del portal con tarjeta (artículos propios y páginas migradas)")


def responde(url: str) -> tuple[str, int | str]:
    for metodo in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, method=metodo, headers={"User-Agent": "verificar-sistema-conocimiento"})
            with urllib.request.urlopen(req, timeout=20) as r:
                return url, r.status
        except urllib.error.HTTPError as e:
            if metodo == "GET" or e.code not in (403, 405, 429):
                return url, e.code
        except Exception as e:  # noqa: BLE001  (red caída, DNS, tiempo agotado)
            if metodo == "GET":
                return url, type(e).__name__
    return url, "?"


def red(urls: list[str]) -> None:
    print("4. Enlaces externos")
    otros = []
    for f in ("index.md", "cambios.md", "acerca.md"):
        otros += re.findall(r'href="(https?://[^"]+)"', (RAIZ / f).read_text(encoding="utf-8"))
        otros += re.findall(r"\]\((https?://[^)\s]+)\)", (RAIZ / f).read_text(encoding="utf-8"))
    todas = sorted({u.replace("&amp;", "&") for u in urls + otros if u.startswith("http")})
    # LinkedIn y X rechazan a los clientes automáticos (999/403/400): se informan pero no cuentan como fallo.
    bloquean = ("linkedin.com", "x.com", "twitter.com")
    with ThreadPoolExecutor(12) as ex:
        resultados = list(ex.map(responde, todas))
    malos = 0
    for url, codigo in resultados:
        if isinstance(codigo, int) and codigo < 400:
            continue
        if any(b in url for b in bloquean):
            print(f"  · {url} → {codigo} (el sitio bloquea clientes automáticos; revisar a mano)")
            continue
        mal(f"{url} → {codigo}")
        malos += 1
    if not malos:
        ok(f"{len(todas)} enlaces responden")


def compilado() -> None:
    html = RAIZ / "_build/html"
    print("5. Sitio compilado")
    if not html.exists():
        print("  · no hay _build/html (compila con scripts/compilar.sh)")
        return
    def archivos(entradas):  # el toc admite grupos con «children» (p. ej. la sección IA)
        for e in entradas:
            if "file" in e:
                yield e["file"]
            yield from archivos(e.get("children", []))
    toc = list(archivos(yaml.safe_load((RAIZ / "myst.yml").read_text(encoding="utf-8"))["project"]["toc"]))
    for f in toc:
        ruta = html / ("index.html" if f == "index.md" else f"{re.sub(r'[.](md|ipynb)$', '', f)}/index.html")
        if not ruta.exists():
            mal(f"sin compilar: {f}")
            continue
        t = ruta.read_text(encoding="utf-8")
        falta = [s for s in SCRIPTS if s not in t]
        if falta:
            mal(f"{f}: faltan {falta} (corre scripts/inyectar_js.py)")
        nuevo = (RAIZ / f).stat().st_mtime > ruta.stat().st_mtime
        if nuevo:
            print(f"  · {f} cambió después de compilar (vuelve a compilar)")
    if not any(m.startswith("sin compilar") or "faltan" in m for m in fallos):
        ok(f"{len(toc)} páginas compiladas con sus scripts")


def generadores() -> None:
    """Resúmenes visuales, cheat sheets, bloques y partes generadas del PND: ¿coinciden con lo que producen
    sus generadores (datos/generadores.yml)?"""
    print("6. HTML y partes generadas de los artículos")
    for cmd, arreglo in ([["scripts/generar_html.py", "--comprobar"], "python3 scripts/generar_html.py"],
                         [["desastres/data/pnd/construir_articulo_pnd.py", "--comprobar"], "python3 desastres/data/pnd/construir_articulo_pnd.py"]):
        r = subprocess.run([sys.executable, str(RAIZ / cmd[0]), *cmd[1:]], capture_output=True, text=True)
        if r.returncode == 0:
            ok(f"al día: {cmd[0]}")
        else:
            mal(f"desactualizado (corre {arreglo} y compila):\n" + (r.stdout + r.stderr).strip())


def rotulos() -> None:
    """¿Algún enlace a una sección cae en otra página? MyST resuelve los #rótulo en todo el proyecto: si
    el mismo rótulo está en dos páginas (las 10 secciones KN se llaman igual en todos los artículos), toma
    uno cualquiera. Un enlace a una sección del mismo artículo necesita un rótulo con prefijo propio,
    p. ej. (sbn-estado-del-conocimiento)=."""
    import json
    print("7. Enlaces a secciones con rótulo repetido")
    paginas, donde = {}, {}
    def recorrer(n, f):
        if isinstance(n, dict):
            yield n
            for v in n.values():
                yield from recorrer(v, f)
        elif isinstance(n, list):
            for v in n:
                yield from recorrer(v, f)
    for j in sorted((RAIZ / "_build" / "html").glob("*.json")):
        try:
            d = json.loads(j.read_text())
        except (ValueError, OSError):
            continue
        if not isinstance(d, dict) or "mdast" not in d:
            continue
        nodos = list(recorrer(d["mdast"], j))
        paginas[j.stem] = nodos
        for n in nodos:
            if n.get("type") in ("heading", "mystTarget", "container", "div", "admonition") and n.get("identifier"):
                donde.setdefault(n["identifier"], set()).add(j.stem)
    repetidos = {i for i, ps in donde.items() if len(ps) > 1}
    errores = []
    for pagina, nodos in paginas.items():
        propia = "/" + pagina.replace(".", "/")
        for n in nodos:
            i, url = n.get("identifier"), n.get("url") or ""
            if n.get("type") == "crossReference" and i in repetidos and pagina in donde.get(i, ()) and url not in ("", propia):
                errores.append(f"{pagina}: #{i} lleva a {url}")
    if errores:
        mal("enlaces que caen en otra página (dale al rótulo un prefijo del artículo):\n    " + "\n    ".join(errores))
    else:
        ok(f"ningún enlace a una sección propia cae en otra página ({len(repetidos)} rótulos repetidos, sin enlaces ambiguos)")


def main() -> None:
    estable()
    urls = secciones()
    locales(urls)
    if "--sin-red" in sys.argv:
        print("4. Enlaces externos\n  · omitido (--sin-red)")
    else:
        red(urls)
    compilado()
    generadores()
    rotulos()
    print()
    if fallos:
        print(f"FALLÓ: {len(fallos)} problema(s)")
        sys.exit(1)
    print("Todo bien.")


if __name__ == "__main__":
    main()
