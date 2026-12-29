"""Caché de MyST versionada: metadatos de los DOI y copias de las imágenes externas.

Sin ella, cada despliegue consulta cientos de DOI a doi.org y descarga todas las imágenes externas (6 a 12 min),
y las citas cuya consulta falla salen sin datos en el sitio publicado.

  python3 scripts/cache_myst.py guardar     # _build → datos/cache-myst (lo corre scripts/compilar.sh)
  python3 scripts/cache_myst.py restaurar   # datos/cache-myst → _build (lo corre el workflow antes de compilar)

MyST busca los DOI en _build/cache/doi-<md5>.csl.json y las imágenes en _build/site/public/<md5 de la URL>.<ext>.
Para refrescar una entrada: borrar su archivo aquí y en _build, y compilar. Solo usa la biblioteca estándar.
"""
import hashlib
import re
import shutil
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CACHE = RAIZ / "datos/cache-myst"
PARES = {"doi": RAIZ / "_build/cache", "imagenes": RAIZ / "_build/site/public"}
FUERA = {"_build", "_archivo", "node_modules", ".git"}


def externas() -> set[str]:
    """md5 de todas las URL de las páginas: el nombre que MyST les da a las imágenes que descarga."""
    out = set()
    for f in [*RAIZ.rglob("*.md"), *RAIZ.rglob("*.ipynb")]:
        if FUERA & set(f.relative_to(RAIZ).parts):
            continue
        for u in re.findall(r'https?://[^\s<>"\\)\]]+', f.read_text(encoding="utf-8", errors="replace")):
            out.add(hashlib.md5(u.encode()).hexdigest())
    return out


def guardar() -> None:
    doi = {f.name: f for f in PARES["doi"].glob("doi-*")}
    urls, img = externas(), {}
    for f in sorted(PARES["imagenes"].glob("*")):
        if f.stem in urls and f.stat().st_size:
            img.setdefault(f.stem, []).append(f)
    # MyST deja junto al original una versión .webp que vuelve a generar: se guarda solo el original
    imagenes = {}
    for fs in img.values():
        f = next((x for x in fs if x.suffix != ".webp"), fs[0])
        imagenes[f.name] = f
    for clase, archivos in (("doi", doi), ("imagenes", imagenes)):
        d = CACHE / clase
        d.mkdir(parents=True, exist_ok=True)
        nuevos = [n for n, f in archivos.items() if not (d / n).exists() or (d / n).read_bytes() != f.read_bytes()]
        for n in nuevos:
            shutil.copyfile(archivos[n], d / n)
        print(f"caché de MyST: {len(nuevos)} {clase} nuevos ({sum(1 for _ in d.iterdir())} en total)")


def restaurar() -> None:
    for clase, destino in PARES.items():
        destino.mkdir(parents=True, exist_ok=True)
        n = 0
        for f in (CACHE / clase).glob("*"):
            if not (destino / f.name).exists():
                shutil.copyfile(f, destino / f.name)
                n += 1
        print(f"caché de MyST: {n} {clase} restaurados")


if __name__ == "__main__":
    acciones = {"guardar": guardar, "restaurar": restaurar}
    if len(sys.argv) != 2 or sys.argv[1] not in acciones:
        sys.exit(__doc__)
    acciones[sys.argv[1]]()
