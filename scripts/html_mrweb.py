#!/usr/bin/env python3
"""Pone al día en el portal el HTML que las páginas migradas siguen tomando de MR-Web: resúmenes visuales
(_<slug>-resumen-visual.html), cheat sheets y demás bloques (bloques-html/), sin tocar los .md del portal.

Los generadores de los resúmenes visuales siguen en MR-Web (_resumen-visual/kn_rv.py y cada <tema>/resumen_visual/).
Flujo: regenerar allá → `python3 scripts/html_mrweb.py` → compilar y desplegar el portal.
Repite la conversión de cada página (scripts/qmd_a_myst.py) solo para sus archivos HTML generados.

Uso: python3 scripts/html_mrweb.py [--comprobar] [ruta MR-Web …]
  --comprobar  no escribe: lista lo que cambiaría y sale con código 1 si hay algo desactualizado.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import qmd_a_myst as Q  # noqa: E402


def generados(src: str, dst: str) -> dict:
    Q.convertir(src, dst)
    return dict(Q.GENERADOS)


def main():
    comprobar = "--comprobar" in sys.argv
    pedidas = [a for a in sys.argv[1:] if not a.startswith("--")]
    mig = Q.migradas()
    cambios = []
    for src, dst in sorted(mig.items()):
        if (pedidas and src not in pedidas) or not dst.endswith((".md", ".ipynb")) or not src.endswith(".qmd"):
            continue
        if not (Q.RAIZ / dst).exists() or not (Q.MRWEB / src).exists():
            continue
        # las páginas con código (qmd_a_notebook.py) generan su HTML con el mismo nombre en .md
        for destino, contenido in generados(src, dst.removesuffix(".ipynb").removesuffix(".md") + ".md").items():
            nuevo = contenido.read_bytes() if isinstance(contenido, Path) else contenido.encode("utf-8")
            if destino.exists() and destino.read_bytes() == nuevo:
                continue
            cambios.append(destino.relative_to(Q.RAIZ).as_posix())
            if not comprobar:
                destino.parent.mkdir(parents=True, exist_ok=True)
                destino.write_bytes(nuevo)
    verbo = "desactualizados" if comprobar else "actualizados"
    print(f"{len(cambios)} archivos {verbo}" + (":" if cambios else "."))
    for c in cambios:
        print("  ", c)
    sys.exit(1 if (comprobar and cambios) else 0)


if __name__ == "__main__":
    main()
