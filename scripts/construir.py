"""Construye el «Sistema de conocimiento» a partir de MR-Web y de los repos de productos.

Escribe:
- <id>.md (en la raíz): una página por sección, con tarjetas HTML agrupadas.
- index.md           : el panal de inicio y los últimos cambios (entre marcadores <!-- auto:… -->).
- cambios.md         : el registro de cambios (git log local, sin API).
- estilo/sistema.css : estilo/fuente.css con los íconos Lucide incrustados como máscaras.

Uso: python3 scripts/construir.py   (desde la raíz del proyecto o desde cualquier carpeta)
"""
from __future__ import annotations

import html
import re
import subprocess
from datetime import date
from pathlib import Path
from urllib.parse import quote

import yaml

RAIZ = Path(__file__).resolve().parent.parent
CONF = yaml.safe_load((RAIZ / "datos/secciones.yml").read_text(encoding="utf-8"))
MRWEB = (RAIZ / CONF["mrweb"]["ruta_local"]).resolve()
URL_BASE = CONF["mrweb"]["url_base"]
PRODUCTOS = {p["id"]: p for p in CONF["productos"]}
FORZADOS = CONF.get("tipos_forzados", {})
RESUMIR = set(CONF.get("resumir", []))
EXCLUIR = set(CONF.get("excluir", []))
# Páginas migradas de MR-Web reescritas como artículo del portal: llevan tarjeta en «Artículos del portal»
# (su página de MR-Web va en excluir; datos/migradas.yml se conserva por las redirecciones)
PROMOVIDOS = set(CONF.get("promovidos", []))
ICONOS = CONF.get("iconos_tarjetas", {})
# Páginas de MR-Web ya migradas al portal (scripts/qmd_a_myst.py): ruta en MR-Web → ruta en el portal
_MIG = RAIZ / "datos/migradas.yml"
MIGRADAS: dict[str, str] = (yaml.safe_load(_MIG.read_text(encoding="utf-8")) or {}) if _MIG.exists() else {}
# MR-Web se retiró el 2026-12-11: su menú, las fechas de sus páginas y sus días del registro de cambios quedaron
# congelados (scripts/congelar_mrweb.py). Una página migrada editada después del corte toma la fecha de su commit aquí.
CONGELADO = yaml.safe_load((RAIZ / "datos/mrweb-congelado.yml").read_text(encoding="utf-8"))
CORTE = "2026-12-11"
# Páginas de MR-Web que pasaron a otro repo (no al portal): ruta en MR-Web → {repo, archivo, url, origen}
REUBICADAS: dict[str, dict] = CONF.get("reubicadas", {})
DIR_ICONOS = RAIZ / "estilo/iconos"
GENERICOS: list[str] = []   # tarjetas que cayeron en el ícono por tipo o por defecto (aviso al final)
USADOS: set[str] = set()    # íconos de tarjetas que van a estilo/sistema.css

MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
ESTADOS = {"borrador": "Borrador", "en-revision": "En revisión", "en revisión": "En revisión", "consolidado": "Consolidado"}
AMENAZAS = ("grd/ambientales/", "grd/biologicos/", "grd/extraterrestre/", "grd/geologicas/",
            "grd/hidrol-meteorologicas/", "grd/sociales/", "grd/tecnologicas/")
FECHA_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

e = lambda s: html.escape(str(s or ""), quote=True)


def fecha_es(iso: str) -> str:
    a, m, d = iso.split("-")
    return f"{int(d)} {MESES[int(m) - 1]} {a}"


# ---------------------------------------------------------------- MR-Web
def archivo(ruta: str) -> Path:
    """El archivo vivo de una página de MR-Web: el del portal si ya se migró, si no el de MR-Web."""
    if ruta in MIGRADAS:
        return RAIZ / MIGRADAS[ruta]
    if ruta in REUBICADAS:
        r = REUBICADAS[ruta]
        return (RAIZ / r["repo"] / r["archivo"]).resolve()
    return MRWEB / ruta


def fecha_pagina(ruta: str) -> str:
    """Fecha de una página sin date-modified: la congelada de MR-Web, salvo que se haya editado después del corte."""
    f = CONGELADO["fechas"].get(ruta) or ""
    if ruta in MIGRADAS:
        g = fecha_git(RAIZ, MIGRADAS[ruta])
    elif ruta in REUBICADAS:
        g = fecha_git((RAIZ / REUBICADAS[ruta]["repo"]).resolve(), REUBICADAS[ruta]["archivo"])
    else:
        g = None
    return g if g and g > CORTE and g > f else f


def front_matter(ruta: str) -> dict:
    """Front matter YAML de un .qmd/.md de MR-Web (o de su versión en el portal si ya se migró); {} si no hay."""
    p = archivo(ruta)
    if not p.exists():
        return {}
    texto = p.read_text(encoding="utf-8", errors="replace")
    if p.suffix == ".ipynb":  # notebook: el front matter va al inicio de su primera celda Markdown
        try:
            import json
            celda = next(c for c in json.loads(texto)["cells"] if c["cell_type"] == "markdown")
            texto = "".join(celda["source"]) if isinstance(celda["source"], list) else celda["source"]
        except (ValueError, StopIteration, KeyError):
            return {}
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", texto, re.S)
    if not m:
        return {}
    try:
        return yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError:
        return {}


def fecha_git(repo: Path, ruta: str | None = None) -> str | None:
    cmd = ["git", "-C", str(repo), "log", "-1", "--format=%cs"]
    if ruta:
        cmd += ["--", ruta]
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.stdout.strip() or None


def tipo_de(ruta: str, fm: dict) -> str:
    if ruta in FORZADOS:
        return FORZADOS[ruta]
    kn = fm.get("kn") or {}
    if isinstance(kn, dict) and kn.get("tipo"):
        return f"KN-{str(kn['tipo']).upper()}"
    fmt = fm.get("format")
    if (isinstance(fmt, dict) and "revealjs" in fmt) or fmt == "revealjs" or "-slides" in ruta:
        return "Diapositivas"
    if ruta.endswith(".ipynb"):
        return "Cuaderno"
    if "glosario" in ruta or "terminologia" in ruta:
        return "Glosario"
    if "futures-toolkit/" in ruta:
        return "Traducción"
    if ruta.startswith("math-stats/R/") or "/ova/" in ruta:
        return "Curso"
    if ruta.endswith(("index.qmd", "index.md")):
        return "Índice"
    if ruta.startswith(AMENAZAS):
        return "Ficha de amenaza"
    return "Página"


def sin_tildes(s: str) -> str:
    s = str(s or "").lower()
    for a, b in zip("áéíóúüñ", "aeiouun"):
        s = s.replace(a, b)
    return s


def icono_tarjeta(titulo: str, ruta: str, tipo: str, propio: str | None = None) -> str:
    """Ícono Lucide de una tarjeta; el orden está explicado en datos/secciones.yml (iconos_tarjetas)."""
    elegido, generico = None, False
    if propio:
        elegido = str(propio)
    elif ruta in (ICONOS.get("paginas") or {}):
        elegido = ICONOS["paginas"][ruta]
    else:
        nombre = re.sub(r"\.(qmd|md|ipynb)$", "", ruta.rsplit("/", 1)[-1]).replace("-", " ").replace("_", " ")
        texto = sin_tildes(f"{titulo} {nombre}")
        for r in ICONOS.get("reglas", []):
            if any(re.search(r"(?<![a-z])" + re.escape(sin_tildes(w)), texto) for w in r["palabras"]):
                elegido = r["icono"]
                break
    if not elegido:
        elegido, generico = (ICONOS.get("por_tipo") or {}).get(tipo) or ICONOS.get("defecto", "file-text"), True
    if not (DIR_ICONOS / f"{elegido}.svg").exists():
        print(f"  ⚠ falta estilo/iconos/{elegido}.svg ({titulo}); corre scripts/traer_iconos.py")
        elegido, generico = ICONOS.get("defecto", "file-text"), True
    if generico and ruta not in EXCLUIR and f"{titulo} ({ruta}) → {elegido}" not in GENERICOS:
        GENERICOS.append(f"{titulo} ({ruta}) → {elegido}")
    USADOS.add(elegido)
    return elegido


def url_mrweb(ruta: str) -> str:
    return URL_BASE + re.sub(r"\.(qmd|md|ipynb)$", ".html", ruta)


def url_pagina(ruta: str) -> str:
    """Dirección viva de una página que vino de MR-Web: en el portal, en otro repo o (si no se movió) en MR-Web."""
    if ruta in MIGRADAS:
        return "/" + re.sub(r"\.(md|ipynb)$", "", MIGRADAS[ruta])
    if ruta in REUBICADAS:
        return REUBICADAS[ruta]["url"]
    return url_mrweb(ruta)


def recortar(s: str, n: int = 150) -> str:
    s = " ".join(str(s or "").split())
    return s if len(s) <= n else s[: n - 1].rstrip(" ,;:") + "…"


def primera_oracion(ruta: str) -> str:
    """Primera oración del texto de una página de MR-Web (para tarjetas sin subtitle ni description).

    Salta front matter, bloques de código, divs/callouts (:::), títulos, imágenes, tablas, listas, citas,
    HTML y shortcodes; limpia el marcado de enlaces y énfasis. En los .ipynb usa las celdas de Markdown.
    """
    p = archivo(ruta)
    if not p.exists():
        return ""
    if p.suffix == ".ipynb":
        import json
        try:
            celdas = json.loads(p.read_text(encoding="utf-8")).get("cells", [])
        except (json.JSONDecodeError, UnicodeDecodeError):
            return ""
        texto = "\n\n".join("".join(c.get("source", [])) for c in celdas if c.get("cell_type") == "markdown")
    else:
        texto = p.read_text(encoding="utf-8", errors="replace")
        texto = re.sub(r"^---\s*\n.*?\n---\s*\n", "", texto, count=1, flags=re.S)
    texto = re.sub(r"^(```|~~~).*?^\1\s*$", "", texto, flags=re.S | re.M)
    texto = re.sub(r"<!--.*?-->", "", texto, flags=re.S)
    texto = re.sub(r"^\([\w-]+\)=\s*$", "", texto, flags=re.M)   # etiquetas de MyST (páginas migradas)
    for parrafo in re.split(r"\n\s*\n", texto):
        lineas = [l.strip() for l in parrafo.strip().splitlines() if not re.match(r"^\s*:::", l)]  # cierres de bloques
        if not lineas or re.match(r"^(#|:::|!\[|\||[-*+] |\d+[.)] |>|<|\{|\{\{<|\$\$|\\|---|===)", lineas[0]):
            continue
        t = " ".join(l.rstrip("\\") for l in lineas).replace("\\|", "|")   # saltos de línea con \\ y \\| escapado
        if re.match(r"^(Fig\.|Figura|Tabla|Fuente:)", t) or re.search(r"\s--\w", t):
            continue                                                  # pie de figura o comando
        if re.fullmatch(r"\[[^\]]*\]\([^)]*\)[.\s]*", t) or re.fullmatch(r"<?https?://\S+>?", t):
            continue                                                  # párrafo que es solo un enlace
        if re.search(r"doi\.org|\[\*?Link\.?\*?\]", t, re.I):
            continue                                                  # referencia bibliográfica
        t = re.sub(r"\[!\[[^\]]*\]\([^)]*\)(\{[^}]*\})?\]\([^)]*\)", "", t)  # imagen dentro de enlace
        t = re.sub(r"!\[[^\]]*\]\([^)]*\)(\{[^}]*\})?", "", t)    # imágenes
        t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t)             # enlaces → texto
        t = re.sub(r"\[([^\]]+)\]\{[^}]*\}", r"\1", t)             # spans de Pandoc
        t = re.sub(r"\{\{<.*?>\}\}|<[^>]+>|\[@[^\]]*\]|@[\w:-]+", "", t)  # shortcodes, HTML, citas
        t = re.sub(r"(\*\*|__|\*|_|`)", "", t)
        t = re.sub(r"\s+", " ", t).strip()
        t = re.sub(r"\s+([.,;:])", r"\1", t)                        # espacio que dejó una cita quitada
        if len(t) < 40 or not re.search(r"[a-záéíóúñ]{3}", t) or re.search(r"\]\(|\{[^}]*=", t):
            continue                                                  # muy corto o con restos de marcado
        if t.endswith(":") or len(re.findall(r"\b(de|la|el|que|los|las|del|para|con|una|por|se|es)\b", t.lower())) < 2:
            continue                                                  # presenta una lista, o no está en español
        m = re.match(r"(.{40,}?(?<!Fig)(?<!\bp)(?<!pp)(?<!etc)(?<!art)(?<!núm)(?<!Sr)(?<!Dr)[.!?])(\s|$)", t)  # no cortar en abreviaturas
        t = m.group(1) if m else t
        return t.replace('"', "", 1) if t.count('"') % 2 else t       # comilla sin pareja
    return ""


def tarjeta_mrweb(ruta: str, texto: str, paginas: int = 0) -> dict:
    fm = front_matter(ruta)
    kn = fm.get("kn") if isinstance(fm.get("kn"), dict) else {}
    f = str(fm.get("date-modified") or fm.get("date") or "")
    if not FECHA_RE.match(f):
        f = fecha_pagina(ruta)
    sub = fm.get("subtitle") or fm.get("description") or primera_oracion(ruta)
    if paginas:
        sub = (recortar(sub, 110) + " · " if sub else "") + f"{paginas} páginas"
    titulo, tipo = str(fm.get("title") or texto or ruta), tipo_de(ruta, fm)
    return {
        "href": ruta,
        "titulo": titulo,
        "icono": icono_tarjeta(titulo, ruta, tipo, fm.get("icono")),
        "sub": recortar(sub),
        "tipo": tipo,
        "estado": ESTADOS.get(str(kn.get("estado", "")).lower()),
        "fecha": f,
        "url": url_pagina(ruta),
        # «Migrada»: sin etiqueta en el pie; las reubicadas muestran su repo (p. ej., «Curso de R»)
        "origen": "Migrada" if ruta in MIGRADAS else REUBICADAS[ruta]["origen"] if ruta in REUBICADAS else "MR-Web",
    }


def tarjeta_producto(pid: str) -> dict:
    p = PRODUCTOS[pid]
    f = fecha_git((RAIZ / p["repo"]).resolve()) if p.get("repo") else None
    return {"href": f"producto:{pid}", "titulo": p["titulo"], "sub": p["sub"], "tipo": p["tipo"],
            "icono": icono_tarjeta(p["titulo"], pid, p["tipo"], p.get("icono")),
            "estado": None, "fecha": f or "", "url": p["url"], "origen": "Producto"}


def articulos_propios(sid: str) -> list[dict]:
    """Tarjetas de los artículos propios del portal: <id de sección>/<slug>.md (no los _*.md ni las subcarpetas)."""
    out = []
    for f in sorted((RAIZ / sid).glob("*.md")) if (RAIZ / sid).is_dir() else []:
        if f.name.startswith("_") or (f.relative_to(RAIZ).as_posix() in MIGRADAS.values()
                                       and f.relative_to(RAIZ).as_posix() not in PROMOVIDOS):
            continue  # las páginas migradas de MR-Web salen con su tarjeta de siempre, no como artículo propio
        m = re.match(r"^---\s*\n(.*?)\n---\s*\n", f.read_text(encoding="utf-8"), re.S)
        fm = (yaml.safe_load(m.group(1)) or {}) if m else {}
        kn = fm.get("kn") if isinstance(fm.get("kn"), dict) else {}
        rel = f.relative_to(RAIZ).as_posix()
        tipo = f"KN-{str(kn['tipo']).upper()}" if kn.get("tipo") else "Página"
        fecha = str(fm.get("date-modified") or fm.get("date") or "")
        out.append({"href": f"propio:{rel}", "titulo": fm.get("title") or f.stem, "sub": recortar(fm.get("subtitle"), 150),
                    "tipo": tipo, "icono": icono_tarjeta(fm.get("title") or f.stem, rel, tipo, fm.get("icono")),
                    "estado": ESTADOS.get(str(kn.get("estado", "")).lower()), "fecha": fecha if FECHA_RE.match(fecha) else "",
                    "url": "/" + rel.removesuffix(".md"), "origen": "Portal"})
    # lo más reciente primero
    return sorted(out, key=lambda c: c["fecha"], reverse=True)


def normalizar(item) -> dict:
    if isinstance(item, str):
        return {"href": item, "text": None, "contents": []}
    return {"href": item.get("href"), "text": item.get("section") or item.get("text"),
            "contents": item.get("contents") or []}


def buscar(items, href):
    for it in items:
        n = normalizar(it)
        if n["href"] == href:
            return n
        r = buscar(n["contents"], href)
        if r:
            return r
    return None


def contar(n: dict) -> int:
    return sum(1 + contar(normalizar(c)) for c in n["contents"])


def aplanar(n: dict) -> list[dict]:
    """Tarjetas de todo lo que cuelga de n; las subsecciones profundas se resumen en una tarjeta."""
    out = []
    for c in map(normalizar, n["contents"]):
        if c["contents"] and c["href"]:
            out.append(tarjeta_mrweb(c["href"], c["text"], paginas=contar(c)))
        elif c["contents"]:
            out += aplanar(c)
        elif c["href"]:
            out.append(tarjeta_mrweb(c["href"], c["text"]))
    return out


def grupos_de_seccion(sec: dict, sidebar) -> tuple[list[tuple[str, list[dict]]], list[str]]:
    grupos: list[tuple[str, list[dict]]] = []
    raices = []
    propios = articulos_propios(sec["id"])
    if propios:
        grupos.append(("Artículos del portal", propios))
    if sec.get("productos"):
        grupos.append(("Productos", [tarjeta_producto(p) for p in sec["productos"]]))
    for fuente in sec.get("fuentes", []):
        n = buscar(sidebar, fuente["href"])
        if n is None:
            raise SystemExit(f"No está en el sidebar de MR-Web: {fuente['href']}")
        if n["contents"]:  # la página índice de la fuente va en el botón «Abrir en MR-Web», no como tarjeta
            raices.append(fuente["href"])
        if fuente.get("grupo"):
            cards = aplanar(n) if n["contents"] else [tarjeta_mrweb(n["href"], n["text"])]
            grupos.append((fuente["grupo"], cards))
            continue
        sueltas = []
        for c in map(normalizar, n["contents"]):
            if c["contents"] and c["href"] in RESUMIR:
                sueltas.append(tarjeta_mrweb(c["href"], c["text"], paginas=contar(c)))
            elif c["contents"]:
                cards = ([tarjeta_mrweb(c["href"], c["text"])] if c["href"] else []) + aplanar(c)
                grupos.append((c["text"] or "Otros", cards))
            elif c["href"]:
                sueltas.append(tarjeta_mrweb(c["href"], c["text"]))
        if sueltas:
            pos = bool(sec.get("productos")) + bool(propios)
            grupos.insert(pos, ("Páginas", sueltas))
    # sin duplicados dentro de la sección ni la página raíz de la fuente
    vistos = set(raices) | EXCLUIR
    limpios = []
    for nombre, cards in grupos:
        uni = []
        for c in cards:
            if c["href"] in vistos:
                continue
            vistos.add(c["href"])
            uni.append(c)
        if uni:
            limpios.append((nombre, uni))
    if sec.get("categorias"):
        limpios = por_categorias(sec, [c for _, cs in limpios for c in cs])
    return limpios, raices


def por_categorias(sec: dict, cards: list[dict]) -> list[tuple[str, list[dict]]]:
    """Reagrupa las tarjetas de la sección según `categorias` de datos/secciones.yml (nombre → archivos del portal)."""
    por_url = {c["href"] if c["href"].startswith("producto:") else c["url"]: c for c in cards}
    grupos = []
    for nombre, archivos in sec["categorias"].items():
        # con familias, {subtítulo: archivos}: la página pone un subtítulo antes de las tarjetas de cada una
        familia = {a: f for f, l in archivos.items() for a in l} if isinstance(archivos, dict) else {}
        archivos = [a for a in (familia or archivos) if not a.startswith("menu:")]   # menu: = página sin tarjeta
        urls = [a if a.startswith("producto:") else "/" + re.sub(r"\.(md|ipynb)$", "", a) for a in archivos]
        for u in urls:
            if u not in por_url:
                raise SystemExit(f"{sec['id']}: «{nombre}» lista {u}, que no tiene tarjeta o está en dos categorías")
        grupos.append((nombre, [{**por_url.pop(u), "familia": familia.get(a)} for u, a in zip(urls, archivos)]))
    if por_url:
        print(f"  ⚠ {sec['id']}: sin categoría en datos/secciones.yml: {', '.join(por_url)}")
        grupos.append(("Otras", list(por_url.values())))
    return grupos


# ---------------------------------------------------------------- HTML
def slug_tag(s: str) -> str:
    s = s.lower()
    for a, b in zip("áéíóúñ", "aeioun"):
        s = s.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


# Secciones con menos tarjetas que esto llevan la nota «En construcción».
POCAS = 3

# Tipos que no llevan tag: no distinguen nada (la mayoría de las páginas son «Página»).
SIN_TAG = {"Página"}


def html_tarjeta(c: dict) -> str:
    tags = "" if c["tipo"] in SIN_TAG else f'<span class="tag tag-{slug_tag(c["tipo"])}">{e(c["tipo"])}</span>'
    if c["estado"]:
        tags += f'<span class="tag tag-estado">{e(c["estado"])}</span>'
    # Pie: el origen solo para los productos (lo demás es MR-Web); la fecha siempre a la derecha.
    pie = (f'<span>{e(c["origen"])}</span>' if c["origen"] not in ("MR-Web", "Migrada") else "") + (
        f'<span class="tarjeta-fecha">{fecha_es(c["fecha"])}</span>' if c["fecha"] else "")
    cab = (f'<span class="tarjeta-cab"><span class="tarjeta-ico i-{c["icono"]}" aria-hidden="true"></span>'
           + (f'<span class="tarjeta-tags">{tags}</span>' if tags else "") + "</span>")
    return (f'<a class="tarjeta" href="{e(c["url"])}">' + cab
            + f'<span class="tarjeta-titulo">{e(c["titulo"])}</span>'
            + (f'<span class="tarjeta-sub">{e(c["sub"])}</span>' if c["sub"] else "")
            + f'<span class="tarjeta-pie">{pie}</span></a>')


def pagina_seccion(sec: dict, sidebar) -> tuple[str, int, str]:
    grupos, raices = grupos_de_seccion(sec, sidebar)
    todas = [c for _, cs in grupos for c in cs]
    fechas = sorted((c["fecha"] for c in todas if c["fecha"]), reverse=True)
    tipos = sorted({c["tipo"] for c in todas} - SIN_TAG, key=lambda t: (not t.startswith("KN"), t))
    # «Abrir en MR-Web» solo si la sección sale de MR-Web (Tableros, p. ej., solo tiene productos)
    abrir = url_mrweb(raices[0] if raices else sec["fuentes"][0]["href"]) if sec.get("fuentes") else None
    if not any(c["origen"] == "MR-Web" for c in todas):
        abrir = None  # todo lo de la sección ya está en el portal
    n_kn = sum(c["tipo"].startswith("KN") for c in todas)
    cifra = lambda v, k: f'<span class="franja-item"><span class="franja-v">{v}</span><span class="franja-k">{k}</span></span>'
    franja = (
        '<div class="cabecera"><div class="franja">'
        + cifra(len(todas), "tarjetas" if len(todas) != 1 else "tarjeta")
        + cifra(len(grupos), "grupos" if len(grupos) != 1 else "grupo")
        + (cifra(n_kn, "artículos KN" if n_kn != 1 else "artículo KN") if n_kn else "")
        + cifra(fecha_es(fechas[0]) if fechas else "—", "último cambio")
        + "</div>" + (f'<a class="boton" href="{e(abrir)}">Abrir en MR-Web</a>' if abrir else "") + "</div>"
    )
    lineas = [
        "---",
        f"title: {sec['titulo']}",
        "site:",
        "  hide_footer_links: true",
        "  hide_outline: true",
        "---",
        "",
        "<!-- Página generada por scripts/construir.py desde datos/secciones.yml y MR-Web. No editar a mano. -->",
        "",
        f'<div class="seccion-intro"><span class="ico i-{sec["icono"]} a-{sec["animacion"]}"></span><span>{e(sec["intro"])}</span></div>',
        *([f'<div class="en-construccion"><span class="en-construccion-k">En construcción</span> Por ahora '
           f'{"reúne una tarjeta" if len(todas) == 1 else (f"reúne {len(todas)} tarjetas" if todas else "no tiene páginas")}; crecerá a medida que se '
           f'publiquen {e(sec.get("crece", "artículos en MR‑Web"))}.</div>'] if len(todas) < POCAS else []),
        "",
        franja,
        "",
        ('<div class="leyenda"><span class="leyenda-k">Filtrar por tipo</span><span class="leyenda-tags">'
         + "".join(f'<span class="tag tag-{slug_tag(t)}">{e(t)}</span>' for t in tipos) + "</span></div>") if tipos else "",
    ]
    tarjetas = lambda cs: '<div class="tarjetas">' + "".join(html_tarjeta(c) for c in cs) + "</div>"

    def bloque(cs):
        familias = list(dict.fromkeys(c.get("familia") for c in cs))
        if familias in ([], [None]):
            return tarjetas(cs)
        return "".join(f'<div class="familia"><div class="familia-titulo">{e(f)}</div>'
                       + tarjetas([c for c in cs if c.get("familia") == f]) + "</div>" for f in familias)

    if len(grupos) < 2:
        for nombre, cards in grupos:
            lineas += ["", bloque(cards)]
    else:
        # Barra de grupos (como los botones de eje del tablero PND): enlaces a cada grupo. Cada tarjeta está
        # una sola vez en la página. Sin JS, cada botón lleva a su grupo; con JS (js/filtro-tags.js) muestra
        # solo ese grupo. «Todas» lleva al inicio de los grupos.
        gid = sec["id"] + "-g-"   # el id lleva la sección: MyST resuelve los #id en todo el proyecto y los repetidos caen en otra página
        botones = [f'<a class="grupo-btn g-todas" href="#{gid}todas"><span class="grupo-num">★</span>Todas</a>']
        botones += [f'<a class="grupo-btn g-{slug_tag(n)}" href="#{gid}{slug_tag(n)}"><span class="grupo-num">{k}</span>{e(n)}</a>'
                    for k, (n, _) in enumerate(grupos, 1)]
        lineas += ["", '<div class="barra-grupos">' + "".join(botones) + "</div>", "",
                   f'<div class="grupos" id="{gid}todas">'
                   + "".join(f'<div class="grupo g-{slug_tag(n)}" id="{gid}{slug_tag(n)}"><div class="grupo-titulo">{e(n)}</div>'
                             + bloque(cs) + "</div>" for n, cs in grupos) + "</div>"]
    return "\n".join(lineas) + "\n", len(todas), fechas[0] if fechas else ""


def pagina_podcast(sec: dict) -> tuple[str, int, str]:
    """Lista de todos los pódcast (<sección>/audio/<slug>.mp3), en orden alfabético por título de su artículo.

    Usa el mismo reproductor y el mismo /audio/<slug>.mp3 que el artículo: no duplica ningún audio.
    """
    titulos = {s["id"]: s["titulo"] for s in CONF["secciones"]}
    eps = []
    # también en subsecciones: <sección>/<subsección>/audio/<slug>.mp3
    for mp3 in sorted([*RAIZ.glob("*/audio/*.mp3"), *RAIZ.glob("[!_]*/*/audio/*.mp3")]):
        md = mp3.parent.parent / f"{mp3.stem}.md"
        if not md.exists():
            print(f"  ⚠ {mp3.relative_to(RAIZ)} no tiene artículo {md.name}: no entra en la página Podcast")
            continue
        m = re.match(r"^---\s*\n(.*?)\n---\s*\n", md.read_text(encoding="utf-8"), re.S)
        fm = (yaml.safe_load(m.group(1)) or {}) if m else {}
        sid = md.relative_to(RAIZ).parts[0]
        eps.append({"slug": mp3.stem, "titulo": str(fm.get("title") or md.stem), "url": f"/{md.relative_to(RAIZ).with_suffix('').as_posix()}",
                    "seccion": titulos.get(sid, sid),
                    # un audio recién grabado aún no tiene commit
                    "fecha": fecha_git(RAIZ, mp3.relative_to(RAIZ).as_posix()) or date.today().isoformat()})
    eps.sort(key=lambda x: sin_tildes(x["titulo"]))
    ultimo = max((x["fecha"] for x in eps), default="")
    cifra = lambda v, k: f'<span class="franja-item"><span class="franja-v">{v}</span><span class="franja-k">{k}</span></span>'
    items = "".join(
        f'<div class="pod-item"><div class="pod-item-cab"><a class="pod-item-t" href="{e(x["url"])}">{e(x["titulo"])}</a>'
        f'<span class="pod-item-s">{e(x["seccion"])} · {fecha_es(x["fecha"])}</span></div>'
        f'<div class="pod-lugar pod-breve pod-src-{x["slug"]}"></div></div>' for x in eps)
    lineas = [
        "---", f"title: {sec['titulo']}", "site:", "  hide_footer_links: true", "  hide_outline: true", "---", "",
        "<!-- Página generada por scripts/construir.py desde los <sección>/audio/*.mp3. No editar a mano. -->", "",
        f'<div class="seccion-intro"><span class="ico i-{sec["icono"]} a-{sec["animacion"]}"></span><span>{e(sec["intro"])}</span></div>', "",
        '<div class="cabecera"><div class="franja">' + cifra(len(eps), "pódcast")
        + cifra(fecha_es(ultimo) if ultimo else "—", "último cambio") + "</div></div>", "",
        "Son conversaciones con voces sintéticas (Gemini) a partir del texto de cada artículo; pueden simplificar u omitir "
        "matices. El artículo es la fuente: su título lleva a él.", "",
        f'<div class="pod-lista">{items}</div>',
    ]
    return "\n".join(lineas) + "\n", len(eps), ultimo


def html_panal(conteo: dict[str, int]) -> str:
    """Panal del inicio; cada sección muestra cuántas tarjetas tiene (conteo: id → n)."""
    secs, perfiles = CONF["secciones"], CONF["perfiles"]

    def hx_sec(s):
        n = conteo.get(s["id"], 0)
        return (f'<a class="hx" href="{s["id"]}.md"><span class="hx-in">'
                f'<span class="ico i-{s["icono"]} a-{s["animacion"]}"></span>'
                f'<span class="hx-t">{e(s["titulo"])}</span>'
                f'<span class="hx-s">{f"{n} pódcast" if s.get("podcast") else f"{n} tarjeta" + ("" if n == 1 else "s")}</span></span></a>')

    def hx_perfil(p):
        return (f'<a class="hx hx-perfil" href="{e(p["url"])}"><span class="hx-in">'
                f'<span class="ico i-{p["icono"]} a-saltar"></span>'
                f'<span class="hx-t">{e(p["titulo"])}</span><span class="hx-s">{e(p["sub"])}</span></span></a>')

    # Filas de 5 (el ancho de .panal-in en estilo/fuente.css está calculado para 5): primero las secciones y
    # luego los perfiles, en el mismo flujo; las filas pares van desplazadas media celda.
    celdas = [hx_sec(s) for s in secs] + [hx_perfil(p) for p in perfiles]
    out = '<div class="panal"><div class="panal-in">'
    for k in range(0, len(celdas), 5):
        out += f'<div class="fila{" fila-par" if (k // 5) % 2 else ""}">{"".join(celdas[k:k + 5])}</div>'
    return out + "</div></div>"


# ---------------------------------------------------------------- cambios
def git_log(ruta: Path, n: int, con_archivos: bool = False) -> list[dict]:
    """Commits de un repo local: fecha, mensaje y, si se pide, archivos fuente (.qmd/.md/.ipynb) añadidos o modificados."""
    cmd = ["git", "-C", str(ruta), "log", f"-{n}", "--no-renames", "--format=@@%H%x09%cs%x09%s"]
    if con_archivos:
        cmd.append("--name-status")
    out = []
    for linea in subprocess.run(cmd, capture_output=True, text=True).stdout.splitlines():
        if linea.startswith("@@"):
            largo, f, msg = linea[2:].split("\t", 2)
            out.append({"hash": largo, "fecha": f, "msg": msg, "nuevas": [], "editadas": []})
        elif linea.strip() and out:
            estado, archivo = linea.split("\t", 1)
            nombre = archivo.rsplit("/", 1)[-1]
            if (archivo.startswith("docs/") or nombre.startswith("_") or nombre in ("README.md", "LICENSE.md")
                    or not archivo.endswith((".qmd", ".md", ".ipynb")) or not (MRWEB / archivo).exists()
                    or not (MRWEB / "docs" / Path(archivo).with_suffix(".html")).exists()):  # solo páginas publicadas
                continue
            if estado == "A":
                out[-1]["nuevas"].append(archivo)
            elif estado == "M":
                out[-1]["editadas"].append(archivo)
    return out


def titulo_pagina(ruta: str) -> str:
    if ruta in CONGELADO["titulos"]:
        return CONGELADO["titulos"][ruta]
    t = front_matter(ruta).get("title")
    return str(t) if t else Path(ruta).stem.replace("-", " ").capitalize()


def cambios(n_por_repo: int = 80) -> list[dict]:
    """Cambios legibles: una entrada por día y sitio.

    MR-Web: las páginas nuevas y actualizadas ese día (por su título, con enlace a la página).
    Productos (libros, tableros, cuadernos en su repo): cuántas actualizaciones tuvo ese día.
    Los días de MR-Web sin páginas tocadas (solo scripts, datos o el sitio compilado) no se muestran.
    """
    dias: dict[tuple[str, str], dict] = {}
    for c in CONGELADO["cambios"]:   # MR-Web retirado: sus días quedaron congelados
        dias[(c["fecha"], "MR-Web")] = {**c, "sitio": "MR-Web", "nuevas": list(c["nuevas"]), "editadas": list(c["editadas"])}
    for p in CONF["productos"]:
        if not p.get("repo"):
            continue
        ruta = (RAIZ / p["repo"]).resolve()
        for c in git_log(ruta, n_por_repo):
            d = dias.setdefault((c["fecha"], p["id"]), {"fecha": c["fecha"], "sitio": p.get("corto", p["titulo"]),
                                                       "producto": p, "n": 0})
            d["n"] += 1
    for d in dias.values():  # el log va del más reciente al más antiguo: una página creada ese día no cuenta como actualizada
        if "nuevas" in d:
            d["editadas"] = [r for r in d["editadas"] if r not in d["nuevas"]]
    lista = [d for d in dias.values() if "producto" in d or d["nuevas"] or d["editadas"]]
    return sorted(lista, key=lambda d: (d["fecha"], d["sitio"] == "MR-Web"), reverse=True)


def enlaces_paginas(rutas: list[str], maximo: int = 3) -> str:
    partes = [f'<a href="{e(url_pagina(r))}">{e(titulo_pagina(r))}</a>' for r in rutas[:maximo]]
    resto = len(rutas) - maximo
    return ", ".join(partes) + (f" y {resto} más" if resto > 0 else "")


def html_cambios(lista: list[dict], maximo: int = 3) -> str:
    items = []
    for d in lista:
        if "producto" in d:
            p = d["producto"]
            n = d["n"]
            cuerpo = (f'<span class="cambio-msg"><a href="{e(p["url"])}">{e(p["titulo"])}</a>: '
                      f'{n} actualizaci{"ón" if n == 1 else "ones"}</span>')
            tipo = p["tipo"]
        else:
            lineas = []
            if d["nuevas"]:
                lineas.append(f'<span class="cambio-linea"><span class="cambio-accion">Nueva{"s" if len(d["nuevas"]) > 1 else ""}</span> '
                              f'{enlaces_paginas(d["nuevas"], maximo)}</span>')
            if d["editadas"]:
                lineas.append(f'<span class="cambio-linea"><span class="cambio-accion">Actualizada{"s" if len(d["editadas"]) > 1 else ""}</span> '
                              f'{enlaces_paginas(d["editadas"], maximo)}</span>')
            cuerpo = '<span class="cambio-msg">' + "".join(lineas) + "</span>"
            tipo = "Sitio web"
        items.append(f'<div class="cambio"><span class="cambio-cab"><span class="cambio-repo">{e(d["sitio"])}</span>'
                     f'<span class="cambio-ver">{e(tipo)}</span><span class="cambio-fecha">{fecha_es(d["fecha"])}</span></span>{cuerpo}</div>')
    return '<div class="cambios">' + "".join(items) + "</div>"


# ---------------------------------------------------------------- escribir
def reemplazar_bloque(texto: str, nombre: str, contenido: str) -> str:
    patron = re.compile(rf"(<!-- auto:{nombre} -->\n).*?(<!-- /auto:{nombre} -->)", re.S)
    if not patron.search(texto):
        raise SystemExit(f"Falta el marcador auto:{nombre}")
    return patron.sub(lambda m: m.group(1) + contenido + "\n" + m.group(2), texto)


def escribir(ruta: Path, texto: str) -> bool:
    viejo = ruta.read_text(encoding="utf-8") if ruta.exists() else None
    if viejo == texto:
        return False
    ruta.write_text(texto, encoding="utf-8")
    return True


def uri_svg(ruta: Path) -> str:
    svg = re.sub(r"<!--.*?-->", "", ruta.read_text(encoding="utf-8"), flags=re.S)
    svg = " ".join(svg.split()).replace('stroke="currentColor"', 'stroke="black"')
    return "data:image/svg+xml," + quote(svg, safe=" =:/,';()-.")


def css() -> str:
    reglas = []
    # solo los íconos que se usan: secciones y perfiles (panal, introducción) y los de las tarjetas
    usados = USADOS | {s["icono"] for s in CONF["secciones"]} | {p["icono"] for p in CONF["perfiles"]}
    for svg in sorted(f for f in DIR_ICONOS.glob("*.svg") if f.stem in usados):
        uri = uri_svg(svg)
        reglas.append(f'.i-{svg.stem} {{ -webkit-mask-image: url("{uri}"); mask-image: url("{uri}"); }}')
    # íconos en el sidebar: enlace que termina en /<id de sección>
    for s in CONF["secciones"]:
        uri = uri_svg(RAIZ / "estilo/iconos" / f"{s['icono']}.svg")
        reglas.append(f'.myst-primary-sidebar a[href$="/{s["id"]}"]::before {{ -webkit-mask-image: url("{uri}"); mask-image: url("{uri}"); }}')
    # inicio, acerca y cambios (antes los ponía js/sidebar-animado.js)
    fijos = {'a.myst-toc-item[href="/"]': "house", 'a[href$="/acerca"]': "info", 'a[href$="/cambios"]': "history",
             # artículos propios (hijos de su página de sección en el toc); el ícono de la sección lo pone el bucle de arriba
             'a[href$="/pensamiento-sistemico-aumentado"]': "network", 'a[href$="/pensamiento-sistemico-aplicado"]': "repeat",
             'a[href$="/articulo-agentico"]': "bot",
             'a[href$="/entrenador-socratico"]': "messages-square", 'a[href$="/educacion/ova"]': "layers", 'a[href$="/educacion/metacognicion"]': "brain", 'a[href$="/tableros/diseno-tableros"]': "layout-dashboard",
             'a[href$="/oceano/resiliencia-arrecifes-pto"]': "shell",
             'a[href$="/sector-publico/politica-publica"]': "scale",
             'a[href$="/sector-publico/contratacion-publica"]': "scroll-text",
             'a[href$="/gestion-proyectos/fundraising"]': "hand-coins",
             'a[href$="/gestion-proyectos/gestion-del-conocimiento"]': "library"}
    for a, icono in fijos.items():
        uri = uri_svg(RAIZ / "estilo/iconos" / f"{icono}.svg")
        reglas.append(f'.myst-primary-sidebar {a}::before {{ -webkit-mask-image: url("{uri}"); mask-image: url("{uri}"); }}')
    sel = ", ".join([f'.myst-primary-sidebar a[href$="/{s["id"]}"]::before' for s in CONF["secciones"]]
                    + [f".myst-primary-sidebar {a}::before" for a in fijos])
    reglas.append(f"{sel} {{ content: \"\"; display: inline-block; flex: none; width: 1.05em; height: 1.05em; margin-right: .55em; "
                  "vertical-align: -0.15em; background-color: currentColor; -webkit-mask-repeat: no-repeat; mask-repeat: no-repeat; "
                  "-webkit-mask-position: center; mask-position: center; -webkit-mask-size: contain; mask-size: contain; }")
    # Barra de grupos (js/filtro-tags.js pone <html data-grupo="slug">): solo ese grupo y su botón activo
    gslugs = sorted({m for f in (RAIZ / f"{s['id']}.md" for s in CONF["secciones"])
                     for m in re.findall(r'class="grupo g-([a-z0-9-]+)"', f.read_text(encoding="utf-8"))})
    for g in gslugs:
        reglas.append(f'html[data-grupo="{g}"] .grupo:not(.g-{g}) {{ display: none !important; }}')
    # Filtro por tipo (js/filtro-tags.js pone <html data-filtro="slug">): oculta tarjetas sin el tag y grupos vacíos
    slugs = sorted({m for f in (RAIZ / f"{s['id']}.md" for s in CONF["secciones"])
                    for m in re.findall(r'class="tag tag-([a-z0-9-]+)"', f.read_text(encoding="utf-8")) if m != "estado"})
    for s in slugs:
        f = f'html[data-filtro="{s}"]'
        reglas.append(f"{f} .tarjeta:not(:has(.tag-{s})), {f} .tarjetas:not(:has(.tag-{s})), "
                      f"{f} .familia:not(:has(.tag-{s})), {f} .grupo:not(:has(.tag-{s})) {{ display: none !important; }}")
        reglas.append(f"{f} .leyenda-tags .tag-{s} {{ outline: 2px solid var(--sc-acento); outline-offset: 1px; }}")
    # botón «English» de la barra superior (partes/traducir.md, Google Translate): ícono languages
    uri = uri_svg(RAIZ / "estilo/iconos/languages.svg")
    reglas.append(':is(.myst-navbar-end, .myst-primary-sidebar-navbar-end) a[href*="translate.goog"]::before '
                  f'{{ -webkit-mask-image: url("{uri}"); mask-image: url("{uri}"); }}')
    base = (RAIZ / "estilo/fuente.css").read_text(encoding="utf-8")
    return base.replace("/* ICONOS */", "\n".join(reglas))


def js_sidebar() -> str:
    """Rellena la plantilla del sidebar con los íconos Lucide (botón del riel, panal e introducción)."""
    import json
    mapa = {"": "house", "cambios": "history", "acerca": "info"}
    mapa.update({s['id']: s["icono"] for s in CONF["secciones"]})
    iconos = {}
    for n in set(mapa.values()) | {"panel-left"} | {p["icono"] for p in CONF["perfiles"]}:
        svg = (RAIZ / "estilo/iconos" / f"{n}.svg").read_text(encoding="utf-8")
        interior = re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S).group(1)
        iconos[n] = " ".join(re.sub(r"<!--.*?-->", "", interior, flags=re.S).split()).replace(" />", "/>")
    t = (RAIZ / "js/sidebar-animado.plantilla.js").read_text(encoding="utf-8")
    t = t.replace("__ICONOS__", json.dumps(dict(sorted(iconos.items())), ensure_ascii=False))
    return t.replace("   PLANTILLA: scripts/construir.py rellena los marcadores de íconos y mapa y escribe js/sidebar-animado.js. */",
                     "   Archivo generado por scripts/construir.py desde js/sidebar-animado.plantilla.js: no editar. */")


def main() -> None:
    sidebar = CONGELADO["sidebar"]   # menú de MR-Web congelado: ordena las tarjetas de cada sección
    cambiados, resumen, conteo = [], [], {}
    for sec in CONF["secciones"]:
        texto, n, f = pagina_podcast(sec) if sec.get("podcast") else pagina_seccion(sec, sidebar)
        if escribir(RAIZ / f"{sec['id']}.md", texto):
            cambiados.append(f"{sec['id']}.md")
        resumen.append((sec["titulo"], n, f))
        conteo[sec["id"]] = n
    lista = cambios()
    idx = RAIZ / "index.md"
    t = idx.read_text(encoding="utf-8")
    t = reemplazar_bloque(t, "panal", html_panal(conteo))
    t = reemplazar_bloque(t, "cambios", html_cambios(lista[:5], maximo=2))
    if escribir(idx, t):
        cambiados.append("index.md")
    cam = RAIZ / "cambios.md"
    t = reemplazar_bloque(cam.read_text(encoding="utf-8"), "cambios", html_cambios(lista[:40], maximo=6))
    if escribir(cam, t):
        cambiados.append("cambios.md")
    if escribir(RAIZ / "js/sidebar-animado.js", js_sidebar()):
        cambiados.append("js/sidebar-animado.js")
    if escribir(RAIZ / "estilo/sistema.css", css()):
        cambiados.append("estilo/sistema.css")
    for titulo, n, f in resumen:
        print(f"  {titulo:22s} {n:3d} tarjetas  (último cambio {f or '—'})")
    print("cambiados:", ", ".join(cambiados) if cambiados else "ninguno")
    if GENERICOS:
        print(f"Tarjetas con ícono genérico (por tipo o por defecto); dales uno propio en datos/secciones.yml "
              f"(iconos_tarjetas.reglas o .paginas):")
        for g in GENERICOS:
            print("  ·", g)


if __name__ == "__main__":
    main()
