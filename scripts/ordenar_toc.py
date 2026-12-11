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
q = yaml.safe_load((Q.MRWEB / "_quarto.yml").read_text(encoding="utf-8"))
side = q["website"]["sidebar"]
items = side["contents"] if isinstance(side, dict) else side[0]["contents"]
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
               if re.match(rf"^{sang}    - file:", l) and l.split("file:", 1)[1].strip() not in migradas_dst]
    todo = [(f, []) for f in propias] + lista
    lineas[i + 1:j] = ([f"{sang}  children:"] + emitir(todo, sang + "    ")) if todo else []
    print(f"{sec}: {len(lista)} migradas" + (f" + {len(propias)} propias" if propias else ""))
p.write_text("\n".join(lineas) + "\n", encoding="utf-8")
