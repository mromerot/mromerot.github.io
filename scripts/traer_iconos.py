"""Copia a estilo/iconos/ los íconos Lucide que datos/secciones.yml nombra y que aún no están.

Descarga el paquete lucide-static (licencia ISC) con `npm pack` en una carpeta temporal y copia solo
los SVG que faltan; nunca sobrescribe uno que ya existe (x.svg, por ejemplo, es un trazo propio).
Uso: python3 scripts/traer_iconos.py          (necesita npm y conexión)
"""
from __future__ import annotations

import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent
DESTINO = RAIZ / "estilo/iconos"
FIJOS = {"house", "history", "info", "panel-left", "arrow-up-right"}  # sidebar y botones


def nombrados() -> set[str]:
    conf = yaml.safe_load((RAIZ / "datos/secciones.yml").read_text(encoding="utf-8"))
    n = set(FIJOS)
    n |= {s["icono"] for s in conf["secciones"]}
    n |= {p["icono"] for p in conf["perfiles"]}
    n |= {p["icono"] for p in conf["productos"] if p.get("icono")}
    it = conf.get("iconos_tarjetas", {})
    n |= set((it.get("paginas") or {}).values())
    n |= {r["icono"] for r in it.get("reglas", [])}
    n |= set((it.get("por_tipo") or {}).values())
    if it.get("defecto"):
        n.add(it["defecto"])
    return n


def main() -> None:
    faltan = sorted(i for i in nombrados() if not (DESTINO / f"{i}.svg").exists())
    if not faltan:
        print("No falta ningún ícono.")
        return
    with tempfile.TemporaryDirectory() as tmp:
        r = subprocess.run(["npm", "pack", "lucide-static", "--silent"], cwd=tmp, capture_output=True, text=True)
        if r.returncode:
            sys.exit(f"npm pack lucide-static falló:\n{r.stderr}")
        tgz = next(Path(tmp).glob("lucide-static-*.tgz"))
        with tarfile.open(tgz) as t:
            t.extractall(tmp, filter="data")
        origen = Path(tmp) / "package/icons"
        no_existen = []
        for i in faltan:
            f = origen / f"{i}.svg"
            if f.exists():
                shutil.copy(f, DESTINO / f.name)
                print(f"  + {i}")
            else:
                no_existen.append(i)
        print(f"Copiados {len(faltan) - len(no_existen)} íconos de {tgz.name}.")
        if no_existen:
            sys.exit("No existen en Lucide (revisa el nombre en lucide.dev/icons): " + ", ".join(no_existen))


if __name__ == "__main__":
    main()
