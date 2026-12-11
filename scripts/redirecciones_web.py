#!/usr/bin/env python3
"""Copia datos/migradas.yml a MR-Web (_migradas.yml) y aplica allí las redirecciones de las páginas migradas.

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
subprocess.run([sys.executable, str(MRWEB / "_scripts/redirecciones.py")], check=True)
