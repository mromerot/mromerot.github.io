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
nombres = ["sidebar-animado.js", "filtro-tags.js", "espanol.js", "resumen-visual.js", "traducir.js"]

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
# Resúmenes visuales de artículos propios: <sección>/_<slug>-resumen-visual.html → _build/html/rv/<slug>.html
(html / "rv").mkdir(exist_ok=True)
for rv in sorted(x for x in raiz.rglob("_*-resumen-visual.html") if not ({"_build", "node_modules", ".git"} & set(x.relative_to(raiz).parts))):
    shutil.copy(rv, html / "rv" / (rv.name[1:].removesuffix("-resumen-visual.html") + ".html"))
    print(f"resumen visual copiado: rv/{rv.name[1:].removesuffix('-resumen-visual.html')}.html")

# Bloques HTML de páginas migradas de MR-Web (scripts/qmd_a_myst.py): bloques-html/ → _build/html/bloque/
if (raiz / "bloques-html").exists():
    shutil.copytree(raiz / "bloques-html", html / "bloque", dirs_exist_ok=True)
    print(f"bloques HTML copiados: {len(list((raiz / 'bloques-html').glob('*.html')))}")

# Objetos virtuales de aprendizaje (HTML puro): <sección>/_<slug>-ova.html → _build/html/ova/<slug>.html
(html / "ova").mkdir(exist_ok=True)
for ova in sorted(raiz.glob("*/_*-ova.html")):
    shutil.copy(ova, html / "ova" / (ova.name[1:].removesuffix("-ova.html") + ".html"))
    print(f"objeto virtual de aprendizaje copiado: ova/{ova.name[1:].removesuffix('-ova.html')}.html")

# Pódcast de artículos propios (scripts/podcast.py): <sección>/audio/<slug>.mp3 → _build/html/audio/<slug>.mp3
(html / "audio").mkdir(exist_ok=True)
# (o <sección>/<subsección>/audio/)
for mp3 in sorted([*raiz.glob("*/audio/*.mp3"), *raiz.glob("[!_]*/*/audio/*.mp3")]):
    shutil.copy(mp3, html / "audio" / mp3.name)
    print(f"pódcast copiado: audio/{mp3.name}")

# Direcciones viejas: hasta 2026-12-09 las páginas vivían bajo /secciones/ (p. ej. /secciones/ia/<slug>).
# GitHub Pages no redirige en el servidor: se deja en cada ruta vieja una página que lleva a la nueva,
# conservando ?tipo=… y #ancla.
import re  # sin PyYAML: el workflow no lo instala
n = 0
for f in re.findall(r"^\s*- file:\s*(\S+)", (raiz / "myst.yml").read_text(encoding="utf-8"), re.M):
    if f in ("index.md", "acerca.md", "cambios.md"):
        continue
    nueva = "/" + f.removesuffix(".md")
    vieja = html / "secciones" / f.removesuffix(".md") / "index.html"
    vieja.parent.mkdir(parents=True, exist_ok=True)
    vieja.write_text(f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Esta página se mudó</title>
<link rel="canonical" href="https://mromerot.github.io{nueva}"><meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={nueva}">
<script>location.replace("{nueva}"+location.search+location.hash)</script></head>
<body><p>Esta página se mudó a <a href="{nueva}">mromerot.github.io{nueva}</a>.</p></body></html>
""", encoding="utf-8")
    n += 1
print(f"redirecciones desde /secciones/: {n}")

# Páginas que se mudaron dentro del portal: prefijo viejo → prefijo nuevo. Cada página del toc que hoy está bajo
# el prefijo nuevo deja una redirección en su dirección vieja (misma forma que las de /secciones/).
MUDANZAS = {
    # 2026-12-14: subsección Prospectiva de Ciencia y tecnología
    "ciencia-tecnologia/prospectiva-ctei": "ciencia-tecnologia/prospectiva/prospectiva-ctei",
    "ciencia-tecnologia/futures-toolkit": "ciencia-tecnologia/prospectiva/futures-toolkit",
    # 2026-12-14: subsección Enfoques de ciencia de Ciencia y tecnología
    "ciencia-tecnologia/cienciareproduc": "ciencia-tecnologia/enfoques-ciencia/cienciareproduc",
    "ciencia-tecnologia/transdisciplina": "ciencia-tecnologia/enfoques-ciencia/transdisciplina",
    "ciencia-tecnologia/interfaz-cps": "ciencia-tecnologia/enfoques-ciencia/interfaz-cps",
    # 2026-12-14: subsección Tecnología e innovación de Ciencia y tecnología
    "ciencia-tecnologia/github-innovacion-grd": "ciencia-tecnologia/tecnologia-innovacion/github-innovacion-grd",
    "ciencia-tecnologia/desarrollo-tecnologico": "ciencia-tecnologia/tecnologia-innovacion/desarrollo-tecnologico",
    "ciencia-tecnologia/trl": "ciencia-tecnologia/tecnologia-innovacion/trl",
    "ciencia-tecnologia/transferencia": "ciencia-tecnologia/tecnologia-innovacion/transferencia",
}
n = 0
for f in re.findall(r"^\s*- file:\s*(\S+)", (raiz / "myst.yml").read_text(encoding="utf-8"), re.M):
    pagina = f.removesuffix(".md").removesuffix(".ipynb")
    for viejo, nuevo_pref in MUDANZAS.items():
        if pagina != nuevo_pref and not pagina.startswith(nuevo_pref + "/"):
            continue
        nueva = "/" + pagina
        destino = html / (viejo + pagina[len(nuevo_pref):]) / "index.html"
        if destino.exists():
            continue  # nunca pisar una página real
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Esta página se mudó</title>
<link rel="canonical" href="https://mromerot.github.io{nueva}"><meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={nueva}">
<script>location.replace("{nueva}"+location.search+location.hash)</script></head>
<body><p>Esta página se mudó a <a href="{nueva}">mromerot.github.io{nueva}</a>.</p></body></html>
""", encoding="utf-8")
        n += 1
print(f"redirecciones de páginas mudadas: {n}")
