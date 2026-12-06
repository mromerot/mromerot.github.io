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
nombres = ["sidebar-animado.js", "filtro-tags.js", "espanol.js"]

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
