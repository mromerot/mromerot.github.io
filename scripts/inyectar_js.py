"""Inyecta js/sidebar-animado.js y js/filtro-tags.js en el sitio compilado (_build/html).

El book-theme de MyST no admite scripts propios en <head>, así que se añade tras
`myst build --html` (mismo método que cuadernos-reproducibles-landing).
Uso:  BASE_URL=/ruta python3 scripts/inyectar_js.py   (BASE_URL vacío en local)
"""
import os
import pathlib
import shutil

raiz = pathlib.Path(__file__).resolve().parent.parent
html = raiz / "_build" / "html"
base = os.environ.get("BASE_URL", "").rstrip("/")
nombres = ["sidebar-animado.js", "filtro-tags.js", "espanol.js", "resumen-visual.js"]

for nombre in nombres:
    shutil.copy(raiz / "js" / nombre, html / nombre)
    etiqueta = f'<script src="{base}/{nombre}" defer></script>'
    n = 0
    for f in html.rglob("*.html"):
        t = f.read_text(encoding="utf-8")
        if nombre in t or "</head>" not in t:
            continue
        f.write_text(t.replace("</head>", etiqueta + "</head>", 1), encoding="utf-8")
        n += 1
    print(f"{nombre} inyectado en {n} páginas")

# Después de inyectar, para que el tablero no reciba los scripts del portal.
# Resúmenes visuales de artículos propios: secciones/**/_<slug>-resumen-visual.html → _build/html/rv/<slug>.html
(html / "rv").mkdir(exist_ok=True)
for rv in sorted((raiz / "secciones").rglob("_*-resumen-visual.html")):
    shutil.copy(rv, html / "rv" / (rv.name[1:].removesuffix("-resumen-visual.html") + ".html"))
    print(f"resumen visual copiado: rv/{rv.name[1:].removesuffix('-resumen-visual.html')}.html")

# Pódcast de artículos propios (scripts/podcast.py): secciones/**/audio/<slug>.mp3 → _build/html/audio/<slug>.mp3
(html / "audio").mkdir(exist_ok=True)
for mp3 in sorted((raiz / "secciones").rglob("audio/*.mp3")):
    shutil.copy(mp3, html / "audio" / mp3.name)
    print(f"pódcast copiado: audio/{mp3.name}")
