#!/usr/bin/env python3
"""Copia datos/migradas.yml (y las reubicadas de datos/secciones.yml) a MR-Web y aplica allí las redirecciones.

Uso: python3 scripts/redirecciones_web.py   (luego commit y push en los dos repos)
MR-Web vuelve a aplicarlas sola después de cada `quarto render` (_scripts/redirecciones.py en post-render).
"""
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent
CONF = yaml.safe_load((RAIZ / "datos/secciones.yml").read_text(encoding="utf-8"))
MRWEB = (RAIZ / CONF["mrweb"]["ruta_local"]).resolve()
shutil.copy(RAIZ / "datos/migradas.yml", MRWEB / "_migradas.yml")
# Páginas que pasaron a otro repo (curso de R): ruta en MR-Web → dirección
(MRWEB / "_reubicadas.yml").write_text(
    "# Lo escribe el portal (scripts/redirecciones_web.py) desde reubicadas de datos/secciones.yml. No editar.\n"
    + "".join(f"{k}: {v['url']}\n" for k, v in CONF.get("reubicadas", {}).items()), encoding="utf-8")
subprocess.run([sys.executable, str(MRWEB / "_scripts/redirecciones.py")], check=True)
