#!/usr/bin/env python3
"""Reordena en myst.yml las páginas migradas de cada sección según el menú (sidebar) de MR-Web.

Lee datos/migradas.yml: cada página migrada cuelga de la página migrada más cercana que la contiene en el menú
de MR-Web, o de la página de su sección si un índice de MR-Web se registró con --indice (p. ej. grd/index.qmd →
desastres.md). Las páginas propias del portal que ya estaban como hijas de la sección se conservan primero.
Uso: python3 scripts/ordenar_toc.py
"""
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import qmd_a_myst as Q  # noqa: E402

mig = Q.migradas()
indices = {k: v for k, v in mig.items() if "/" not in v}          # índice de MR-Web → página de sección
# menú de MR-Web congelado al retirarlo (scripts/congelar_mrweb.py)
items = yaml.safe_load((Q.RAIZ / "datos/mrweb-congelado.yml").read_text(encoding="utf-8"))["sidebar"]
arboles: dict[str, list] = {}
vistos: set[str] = set()


def walk(its, cont):
    for it in its:
        if isinstance(it, str):
            it = {"href": it}
        h = it.get("href")
        hijos_cont = cont
        if h in indices and h not in vistos:
            vistos.add(h)
            hijos_cont = arboles.setdefault(indices[h], [])
        elif h in mig and h not in vistos:
            vistos.add(h)
            hijos = []
            if cont is not None:
                cont.append((mig[h], hijos))
            hijos_cont = hijos
        if it.get("contents"):
            walk(it["contents"], hijos_cont)


walk(items, None)


def emitir(lista, sang):
    out = []
    for f, hijos in lista:
        out.append(f"{sang}- file: {f}")
        if hijos:
            out.append(f"{sang}  children:")
            out += emitir(hijos, sang + "    ")
    return out


def emitir_categorias(categorias, lista, sang):
    """Un nodo con título y sin página por categoría; dentro, sus archivos. Lo que no tenga categoría va al final."""
    hijos = dict(lista)
    anidados = {f for h in hijos.values() for f, _ in h}
    out, puestos = [], set()
    for nombre, archivos in categorias.items():
        if isinstance(archivos, dict):   # familias: en el menú ya las da la página índice de cada una
            archivos = [a for l in archivos.values() for a in l]
        # un producto no es una página; `menu:` marca una página que no lleva tarjeta
        archivos = [a.removeprefix("menu:") for a in archivos if not a.startswith("producto:")]
        # si una de sus páginas se llama igual que la categoría, esa página es el encabezado (evita «X › X»)
        indice = next((a for a in archivos if re.search(rf"^title:\s*[\"']?{re.escape(nombre)}[\"']?\s*$",
                                                       (Q.RAIZ / a).read_text(encoding="utf-8"), re.M)), None)
        out += [f"{sang}- file: {indice}" if indice else f"{sang}- title: {nombre}", f"{sang}  children:"]
        suyos = dict(hijos.get(indice, []))
        dentro = [(a, hijos.get(a) or suyos.get(a, [])) for a in archivos if a != indice and (a not in anidados or a in suyos)]
        dentro += [(f, h) for f, h in suyos.items() if f not in archivos]   # hijas del índice que nadie listó
        out += emitir(dentro, sang + "    ")
        puestos |= set(archivos)
    return out + emitir([(f, h) for f, h in lista if f not in puestos], sang)


CATEGORIAS = {f"{s['id']}.md": s["categorias"] for s in
              yaml.safe_load((Q.RAIZ / "datos/secciones.yml").read_text(encoding="utf-8"))["secciones"] if s.get("categorias")}
p = Q.RAIZ / "myst.yml"
lineas = p.read_text(encoding="utf-8").splitlines()
migradas_dst = set(mig.values())
for sec, lista in arboles.items():
    i = next((k for k, l in enumerate(lineas) if l.strip() == f"- file: {sec}"), None)
    if i is None:
        continue
    sang = re.match(r"^(\s*)", lineas[i]).group(1)
    j = i + 1
    while j < len(lineas) and lineas[j].startswith(sang + " "):
        j += 1
    propias = [l.split("file:", 1)[1].strip() for l in lineas[i + 1:j]
               if re.match(rf"^{sang}    (    )?- file:" if sec in CATEGORIAS else rf"^{sang}    - file:", l) and l.split("file:", 1)[1].strip() not in migradas_dst]
    todo = [(f, []) for f in propias] + lista
    lineas[i + 1:j] = ([f"{sang}  children:"] + (emitir_categorias(CATEGORIAS[sec], todo, sang + "    ") if sec in CATEGORIAS
                                               else emitir(todo, sang + "    "))) if todo else []
    print(f"{sec}: {len(lista)} migradas" + (f" + {len(propias)} propias" if propias else ""))
p.write_text("\n".join(lineas) + "\n", encoding="utf-8")
