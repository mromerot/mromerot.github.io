#!/usr/bin/env python3
"""Congela lo que construir.py leía de MR-Web, para retirarlo (2026-12-11): escribe datos/mrweb-congelado.yml con
  sidebar   el menú de MR-Web (_quarto.yml → website.sidebar.contents), que ordena las tarjetas de cada sección;
  fechas    la fecha del último commit de cada página en MR-Web (para tarjetas sin date-modified);
  cambios   los días de MR-Web del registro de cambios (páginas nuevas y editadas), con sus títulos.
Se corrió una vez, con MR-Web completo. No volver a correrlo: MR-Web ya no tiene las fuentes.
"""
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import construir as C  # noqa: E402

quarto = yaml.safe_load((C.MRWEB / "_quarto.yml").read_text(encoding="utf-8"))
sidebar = quarto["website"]["sidebar"]["contents"]
hrefs = []


def rec(x):
    if isinstance(x, dict):
        if x.get("href") and not str(x["href"]).startswith("http"):
            hrefs.append(x["href"])
        for v in x.values():
            rec(v)
    elif isinstance(x, list):
        for v in x:
            rec(v)


rec(sidebar)
fechas = {h: C.fecha_git(C.MRWEB, h) for h in dict.fromkeys(hrefs)}
dias = {}
for c in C.git_log(C.MRWEB, 80, con_archivos=True):
    d = dias.setdefault(c["fecha"], {"fecha": c["fecha"], "nuevas": [], "editadas": [], "n": 0})
    d["n"] += 1
    for r in c["nuevas"]:
        if r not in d["nuevas"]:
            d["nuevas"].append(r)
    for r in c["editadas"]:
        if r not in d["editadas"] and r not in d["nuevas"]:
            d["editadas"].append(r)
for d in dias.values():
    d["editadas"] = [r for r in d["editadas"] if r not in d["nuevas"]]
cambios = [d for d in dias.values() if d["nuevas"] or d["editadas"]]
titulos = {r: C.titulo_pagina(r) for d in cambios for r in d["nuevas"] + d["editadas"]}
salida = {"nota": "Generado una vez por scripts/congelar_mrweb.py el 2026-12-11, al retirar MR-Web. No editar.",
          "sidebar": sidebar, "fechas": fechas, "cambios": cambios, "titulos": titulos}
(C.RAIZ / "datos/mrweb-congelado.yml").write_text(yaml.safe_dump(salida, allow_unicode=True, sort_keys=False, width=200),
                                                  encoding="utf-8")
print(f"{len(fechas)} fechas, {len(cambios)} días de cambios, {len(titulos)} títulos")
