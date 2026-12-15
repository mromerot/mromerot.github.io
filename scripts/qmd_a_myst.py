#!/usr/bin/env python3
"""Convierte una página de MR-Web (Quarto, .qmd) en una página del portal (MyST, .md).

Uso (desde la raíz del portal):
    python3 scripts/qmd_a_myst.py <ruta en MR-Web> <ruta en el portal> [--toc] [--forzar]
    python3 scripts/qmd_a_myst.py vidalaboral/cafe.qmd vida-laboral/cafe.md --toc

Qué hace:
- front matter: quita `format`, `editor`, `toc*`, `execute`; `categories` → `tags`; conserva lo demás (`kn:` incluido);
- callouts → admoniciones MyST (`collapse="true"` → `:class: dropdown`), con título;
- `layout-ncol` → `grid`; `panel-tabset` → `tab-set`/`tab-item` (cada `##` de dentro es una pestaña);
- `{{< video URL >}} pie` → `:::{iframe}` con la URL de inserción de YouTube;
- imágenes con atributos → directiva `{figure}` o `{image}`; `@fig-x` → `[](#fig-x)`;
- `[texto]{.clase}` → texto; `# **Título**` → `# Título`;
- etiqueta `(ancla)=` antes de cada `## ` con el ancla que crea Quarto, para que sigan sirviendo los enlaces #ancla;
- enlaces a otras páginas de MR-Web: a la página del portal si ya se migró (datos/migradas.yml), si no a mromerot.github.io/web;
- copia las imágenes y archivos locales enlazados a la carpeta de destino;
- bloques ```{=html} e include .html: lo simple pasa tal cual; lo que lleva <style>, <svg>, <script>, clases o
  rutas locales va a bloques-html/<id>.html (iframe que ajusta su alto); los resúmenes visuales de MR-Web se
  adaptan al contrato del portal (_<slug>-resumen-visual.html junto a la página);
- marca con <!-- MIGRAR: … --> lo que no sabe convertir (include de .qmd, código ejecutable, OJS, revealjs).
Con --toc añade la página como hija de su sección en myst.yml (o de --padre <archivo.md>). Registra el par en
datos/migradas.yml. Con --indice solo registra el par (un índice de MR-Web que reemplaza una página del portal).
Sale con código 2 si quedó algo marcado MIGRAR (la página necesita trabajo a mano).
"""
from __future__ import annotations

import json
import os
import re
import shutil
from urllib.parse import quote, unquote
import sys
import unicodedata
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent
CONF = yaml.safe_load((RAIZ / "datos/secciones.yml").read_text(encoding="utf-8"))
MRWEB = (RAIZ / CONF["mrweb"]["ruta_local"]).resolve()
URL_BASE = CONF["mrweb"]["url_base"]
MIGRADAS_YML = RAIZ / "datos/migradas.yml"

ADMON = {"note": "note", "tip": "tip", "important": "important", "warning": "warning", "caution": "caution"}
FUERA_FM = {"format", "editor", "toc", "toc-depth", "toc-title", "toc-location", "execute", "number-sections",
            "code-fold", "jupyter", "engine", "freeze", "page-layout", "title-block-banner"}
avisos: list[str] = []
CITAS = [False]                  # la página que se convierte tiene bibliografía
GENERADOS: dict[Path, str] = {}   # archivos que escribe la conversión (bloques HTML, resúmenes visuales adaptados)
BLOQUES = RAIZ / "bloques-html"   # inyectar_js.py lo copia a _build/html/bloque/

# Contrato con js/resumen-visual.js (el mismo de los resúmenes visuales del portal): alto, tema y «ir a la sección».
CONTRATO = """<script>(function(){var b=document.body;
function tema(o){b.classList.toggle('oscuro',o);b.classList.toggle('quarto-dark',o);b.classList.toggle('quarto-light',!o)}
tema(/[?&]oscuro=1/.test(location.search));
var ult=0;function alto(){var h=Math.ceil(document.documentElement.scrollHeight);if(Math.abs(h-ult)>2){ult=h;parent.postMessage({rvAlto:h},'*')}}
addEventListener('load',alto);addEventListener('resize',alto);setTimeout(alto,300);setTimeout(alto,1500);setTimeout(alto,4000);
if(window.ResizeObserver)new ResizeObserver(alto).observe(b);
addEventListener('message',function(e){var d=e.data||{};if('rvTema' in d)tema(!!d.rvTema)});
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href^="#"]');if(!a)return;
  var id=decodeURIComponent(a.getAttribute('href').slice(1));if(!id||document.getElementById(id))return;
  e.preventDefault();e.stopPropagation();parent.postMessage({rvIr:id.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'')},'*')},true);
})();</script>"""
# En el iframe, el alto lo pone el portal según el contenido: si el contenido se redibuja al cambiar el alto de la
# ventana, crece sin fin. Los manejadores de «resize» solo corren cuando cambia el ancho.
SOLO_ANCHO = """<script>(function(){var ae=EventTarget.prototype.addEventListener;
window.addEventListener=function(t,f,o){if(t!=='resize'||!f)return ae.call(window,t,f,o);var w=innerWidth;
return ae.call(window,t,function(e){if(innerWidth===w)return;w=innerWidth;return typeof f==='function'?f.call(this,e):f.handleEvent(e)},o)};
})();</script>"""
BASE_CSS = ("*,*::before,*::after{box-sizing:border-box}"
            "body{margin:0;display:flow-root;font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;"
            "font-size:16px;line-height:1.5;color:#212529}"
            "h1,h2,h3,h4,h5,h6{margin:0 0 .5rem;font-weight:500;line-height:1.2}p{margin:0 0 1rem}"
            "img,video{max-width:100%;height:auto}table{border-collapse:collapse}a{color:#0d6efd}")


def documento(cuerpo: str, titulo: str, css: str = "", cabecera: str = "") -> str:
    """HTML completo para un iframe del portal. Con reglas de tema oscuro propias (quarto-dark) va transparente;
    sin ellas, sobre fondo blanco para que se lea igual en el tema oscuro del portal."""
    tema = "quarto-dark" in cuerpo or "quarto-dark" in css or "body.oscuro" in cuerpo
    fondo = "body{background:transparent}body.oscuro{color:#e6e6e6}" if tema else \
        "body{background:#fff;border-radius:6px}"
    return (f'<!DOCTYPE html>\n<html lang="es"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><title>{titulo}</title>'
            '<meta name="generator" content="qmd_a_myst.py: adaptado de MR-Web (alto, tema e ir a la sección)">'
            f'<base target="_top">{SOLO_ANCHO}<style>{BASE_CSS}{fondo}</style>'
            + (f"<style>{css}</style>" if css.strip() else "") + cabecera +
            f"</head><body>\n{cuerpo}\n{CONTRATO}</body></html>\n")


def html_recursos(h: str, origen: Path, destino: Path, mig) -> str:
    """Reescribe src/href de un bloque que irá en /bloque/: páginas → portal o /web/; archivos → bloques-html/recursos/."""
    def r(m):
        at, q, v = m.group(1), m.group(2), m.group(3)
        if re.match(r"^[a-z]+:|^#|^//|^data:|^\$\{", v) or not v.strip():
            return m.group(0)
        ruta, _, frag = v.partition("#")
        abs_ = (MRWEB / unquote(ruta).lstrip("/")).resolve() if ruta.startswith("/") else (origen.parent / unquote(ruta)).resolve()
        try:
            rel = abs_.relative_to(MRWEB).as_posix()
        except ValueError:
            return m.group(0)
        if rel.endswith((".qmd", ".ipynb", ".md", ".html")) and not (abs_.suffix == ".html" and abs_.exists()):
            return f"{at}={q}{enlace(v, origen, destino, mig, {})}{q}"
        if not abs_.exists():
            avisos.append(f"Archivo de un bloque HTML que no existe en MR-Web: {v}")
            return f"{at}={q}{URL_BASE}{rel}{q}"
        nuevo = rel.replace(" ", "-")
        GENERADOS[BLOQUES / "recursos" / nuevo] = abs_   # Path: se copia
        return f"{at}={q}recursos/{quote(nuevo)}{('#' + frag) if frag else ''}{q}"
    return re.sub(r'\b(src|href|poster)=(["\'])([^"\']*)\2', r, h)


def bloque_html(h: str, origen: Path, destino: Path, mig, css: str, cabecera: str, n: int) -> list[str]:
    """Un bloque ```{=html} o un include .html de MR-Web. Lo simple (sin estilos, SVG, script ni rutas locales) pasa
    tal cual a MyST; lo demás va a bloques-html/<id>.html, servido como iframe que ajusta su alto."""
    visible = re.sub(r"<style\b.*?</style>|<!--.*?-->|<meta\b[^>]*>|<title>.*?</title>|</?(?:html|head|body)\b[^>]*>", "", h, flags=re.S | re.I)
    if not visible.strip():
        return []  # solo estilos o metadatos: no hay nada que mostrar
    if re.search(r'<details[^>]*class="rv-dd"', h) and 'id="rv"' in h:   # resumen visual de MR-Web
        return resumen_visual(h, origen, destino)
    simple = not re.search(r"<(style|script|svg|canvas|link|math|img|video|object)\b|\bclass=", h, re.I) and \
        not re.search(r'\b(?:src|href)="(?!https?:|mailto:|#)', h)
    if simple:
        return ["<div>"] + [x for x in h.splitlines() if x.strip()] + ["</div>"]
    ident = re.sub(r"\.md$", "", destino.relative_to(RAIZ).as_posix()).replace("/", "-").lower() + f"-{n}"
    GENERADOS[BLOQUES / f"{ident}.html"] = documento(html_recursos(h, origen, destino, mig), ident, css, cabecera)
    return [f'<div class="bloque-html bloque-src-{ident}"></div>']


# OJS (Observable JS de Quarto): el motor y el analizador de Observable corren en un bloque HTML. Cada bloque
# define todas las celdas de la página (unas usan valores de otras) y muestra solo las de su grupo; las celdas
# con nombre que no son vistas (datos intermedios) no se muestran.
OJS_JS = """<div id="ojs"></div>
<script type="module">
import {Runtime, Library, Inspector} from "https://cdn.jsdelivr.net/npm/@observablehq/runtime@5/+esm";
import {parseModule} from "https://cdn.jsdelivr.net/npm/@observablehq/parser@5/+esm";
const BLOQUES = __BLOQUES__, GRUPO = __GRUPO__;
const raiz = document.getElementById('ojs'), mod = new Runtime(new Library()).module();
const nom = r => r.type === 'ViewExpression' ? 'viewof ' + r.id.name : r.type === 'MutableExpression' ? 'mutable ' + r.id.name : r.name;
for (const b of BLOQUES) {
  for (const cell of parseModule(b.src).cells) {
    const refs = [...new Set(cell.references.map(nom))];
    let body = b.src.slice(cell.body.start, cell.body.end);
    for (const r of cell.references.filter(r => r.type !== 'Identifier').sort((x, y) => y.start - x.start))
      body = body.slice(0, r.start - cell.body.start) + '$' + nom(r).replace(' ', '$') + body.slice(r.end - cell.body.start);
    const params = refs.map(n => n.includes(' ') ? '$' + n.replace(' ', '$') : n);
    const kw = (cell.async ? 'async ' : '') + 'function' + (cell.generator ? '*' : '');
    const fn = new Function('return ' + kw + '(' + params.join(',') + ')' +
      (cell.body.type === 'BlockStatement' ? body : '{return (' + body + '\\n)}'))();
    const nombre = cell.id ? nom(cell.id) : null, vista = cell.id && cell.id.type === 'ViewExpression';
    const visible = b.grupo === GRUPO && (!nombre || vista);
    const v = mod.variable(visible ? new Inspector(raiz.appendChild(document.createElement('div'))) : undefined);
    nombre ? v.define(nombre, refs, fn) : v.define(refs, fn);
    if (vista) mod.variable().define(cell.id.id.name, ['Generators', nombre], (G, x) => G.input(x));
  }
}
</script>"""
OJS_CSS = ("#ojs>div{margin:0 0 .8rem}#ojs form{margin:.15rem 0}#ojs svg{max-width:100%;height:auto}"
           ".observablehq--error{color:#b00020;font-family:monospace;font-size:13px}")


def bloques_ojs(lineas: list[str]) -> dict[int, tuple[int, int]]:
    """{línea de inicio: (fin, grupo)} de los bloques ```{ojs}; grupo = bloques seguidos (solo líneas vacías entre ellos)."""
    out, grupo, ult_fin, i = {}, 0, None, 0
    while i < len(lineas):
        m = re.match(r"^(`{3,})\s*\{ojs\b[^}]*\}", lineas[i])
        if m:
            fin = i + 1
            while fin < len(lineas) and not lineas[fin].startswith(m.group(1)):
                fin += 1
            if ult_fin is None or any(x.strip() for x in lineas[ult_fin + 1:i]):
                grupo += 1
            out[i] = (fin, grupo)
            ult_fin, i = fin, fin
        i += 1
    return out


def resumen_visual(h: str, origen: Path, destino: Path) -> list[str]:
    """Resumen visual de MR-Web (fragmento <details class="rv-dd">) → documento con el contrato del portal,
    junto a la página como _<slug>-resumen-visual.html (inyectar_js.py lo copia a /rv/<slug>.html)."""
    titulo, doc = rv_documento(h)
    slug = resumen_visual.slug
    GENERADOS[destino.parent / f"_{slug}-resumen-visual.html"] = doc
    return [f'<div class="rv-lugar rv-src-{slug}">{titulo}</div>']


def rv_documento(h: str) -> tuple[str, str]:
    """Fragmento de resumen visual (<details class="rv-dd"> de kn_rv.py) → (título del desplegable, documento del portal).
    Lo usan este conversor y scripts/generar_html.py."""
    t = re.search(r'class="rv-dd-header-title">(.*?)</span>', h, re.S)
    titulo = re.sub(r"<[^>]+>", "", t.group(1)).strip() if t else "Resumen visual interactivo del artículo"
    cuerpo = re.sub(r"^\s*<details[^>]*>\s*<summary>.*?</summary>", "", h, count=1, flags=re.S)
    cuerpo = re.sub(r"</details>\s*$", "", cuerpo.rstrip())
    return titulo, documento(cuerpo, titulo)


resumen_visual.slug = ""


def migradas() -> dict[str, str]:
    if MIGRADAS_YML.exists():
        return yaml.safe_load(MIGRADAS_YML.read_text(encoding="utf-8")) or {}
    return {}


def ancla_quarto(texto: str) -> str:
    """El id que Pandoc/Quarto da a un encabezado: minúsculas, sin marcado, espacios → guiones, conserva tildes."""
    t = re.sub(r"\{[^}]*\}\s*$", "", texto)
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"[*_`]", "", t).strip().lower()
    t = "".join(c for c in t if c.isalnum() or c in " -_.")
    t = re.sub(r"\s+", "-", t).strip("-.")
    t = re.sub(r"^[^a-záéíóúüñ]+", "", t)  # Pandoc quita lo que va antes de la primera letra
    return t or "seccion"


def ancla_myst(t: str) -> str:
    """Las etiquetas de MyST no admiten tildes: se quitan (el id resultante es el que usa el enlace)."""
    return unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()


# ---------- divs de Pandoc (:::) → directivas MyST, con fences anidados bien contados ----------

ABRE = re.compile(r"^ {0,3}(?P<c>:{3,})\s*(?:\{(?P<attr>[^}]*)\}|(?P<cls>[\w-]+))\s*$")
CIERRA = re.compile(r"^ {0,3}:{3,}\s*$")


def attrs(s: str) -> tuple[list[str], dict[str, str]]:
    clases = re.findall(r"(?<![\w-])\.([\w-]+)", s)
    kv = {k: (v1 if v1 is not None else v2) for k, v1, v2 in
          ((m.group(1), m.group(2), m.group(3)) for m in re.finditer(r'([\w-]+)=(?:"([^"]*)"|(\S+))', s))}
    return clases, kv


def arbol(lineas: list[str]):
    """Nodos: str (línea) o dict {cls, kv, hijos}. Ignora los ::: dentro de bloques de código."""
    raiz = {"hijos": []}
    pila = [raiz]
    en_codigo = None
    for l in lineas:
        m_code = re.match(r"^(`{3,}|~{3,})", l)
        if en_codigo:
            pila[-1]["hijos"].append(l)
            if m_code and l.strip().startswith(en_codigo):
                en_codigo = None
            continue
        if m_code:
            en_codigo = m_code.group(1)
            pila[-1]["hijos"].append(l)
            continue
        m = ABRE.match(l)
        if m:
            cl, kv = attrs(m.group("attr")) if m.group("attr") is not None else ([m.group("cls")], {})
            n = {"cls": cl, "kv": kv, "hijos": [], "crudo": l}
            pila[-1]["hijos"].append(n)
            pila.append(n)
            continue
        if CIERRA.match(l) and len(pila) > 1:
            pila.pop()
            continue
        pila[-1]["hijos"].append(l)
    if len(pila) > 1:
        avisos.append("Un bloque ::: no tenía cierre; se cerró al final.")
    return raiz


def prof(n) -> int:
    hs = [prof(h) for h in n["hijos"] if isinstance(h, dict)]
    return 1 + (max(hs) if hs else 0)


def emitir(nodos, salida: list[str]):
    for n in nodos:
        if isinstance(n, str):
            salida.append(n)
            continue
        cl, kv = n["cls"], n["kv"]
        dentro = n["hijos"]
        sub_prof = max([prof(h) for h in dentro if isinstance(h, dict)] or [0])
        c = ":" * (3 + sub_prof)
        callout = next((x for x in cl if x.startswith("callout-")), None)
        mid = re.search(r"\{[^}]*#([A-Za-z][\w-]*)", n["crudo"])  # {#ancla …}: se conserva como etiqueta MyST
        if mid and not mid.group(1).startswith("viz") and (callout or not any(
                k in cl for k in ("panel-tabset", "mrw-cards-grid", "mrw-card"))):
            salida.extend(["", f"({ancla_myst(mid.group(1))})="])
        if callout:
            tipo = ADMON.get(callout.removeprefix("callout-"), "note")
            titulo = kv.get("title", "")
            # Quarto también admite el título como primer encabezado del callout
            if not titulo:
                for i, h in enumerate(dentro):
                    if isinstance(h, str) and h.strip():
                        mh = re.match(r"^#{1,6}\s+(.+)$", h)
                        if mh:
                            titulo = mh.group(1).strip()
                            dentro = dentro[:i] + dentro[i + 1:]
                        break
            salida.append(f"{c}{{{tipo}}}" + (f" {titulo}" if titulo else ""))
            if kv.get("collapse") == "true":
                salida.append(":class: dropdown")
            if n["kv"].get("icon") == "false" or n["kv"].get("appearance") == "simple":
                pass
            salida.append("")
            emitir(dentro, salida)
            salida.append(c)
        elif "panel-tabset" in cl:
            salida.append(f"{':' * (4 + sub_prof)}{{tab-set}}")
            pestana, buf = None, []

            def cerrar():
                if pestana is not None:
                    salida.append(f"{c}{{tab-item}} {pestana}")
                    emitir(buf, salida)
                    salida.append(c)
                else:
                    emitir(buf, salida)
            nivel = min([len(re.match(r"^(#+)", h).group(1)) for h in dentro
                         if isinstance(h, str) and re.match(r"^#{1,6}\s", h)] or [2])
            for h in dentro:
                mh = re.match(rf"^#{{{nivel}}}\s+(.+?)\s*(\{{[^}}]*\}})?\s*$", h) if isinstance(h, str) else None
                if mh:
                    cerrar()
                    pestana, buf = mh.group(1), []
                else:
                    buf.append(h)
            cerrar()
            salida.append(f"{':' * (4 + sub_prof)}")
        elif ("layout-ncol" in kv or "layout" in kv) and not any(
                isinstance(h, dict) or h.strip() for h in dentro):
            pass  # cuadrícula vacía en MR-Web: MyST la rechaza
        elif "layout-ncol" in kv or "layout" in kv:
            ncol = kv.get("layout-ncol", "2")
            if "layout" in kv:
                avisos.append(f"layout=\"{kv['layout']}\" se convirtió en grid de {ncol} columnas: revisa.")
            salida.append(f"{':' * (4 + sub_prof)}{{grid}} {ncol}")
            emitir(dentro, salida)
            salida.append(f"{':' * (4 + sub_prof)}")
        elif cl and set(cl) <= {"column-margin", "column-page", "column-body-outset", "column-screen", "aside"}:
            emitir(dentro, salida)
        elif "mrw-cards-grid" in cl:  # tarjetas de los índices de MR-Web → grid de cards de MyST
            salida.append(f"{':' * (4 + sub_prof)}{{grid}} 1 2 2 2")
            emitir(dentro, salida)
            salida.append(f"{':' * (4 + sub_prof)}")
        elif "mrw-card" in cl:
            cab = next((h for h in dentro if isinstance(h, dict) and "mrw-card-header" in h["cls"]), None)
            cuerpo = next((h for h in dentro if isinstance(h, dict) and "mrw-card-body" in h["cls"]), None)
            texto_cab = " ".join(l.strip() for l in (cab["hijos"] if cab else []) if isinstance(l, str) and l.strip())
            mm = re.search(r"\[([^\]]+)\]\(([^)\s]+)\)", texto_cab)
            titulo, url = (mm.group(1), mm.group(2)) if mm else (texto_cab, None)
            salida.append(f"{c}{{card}} {titulo}")
            if url:
                salida.append(f":link: {url}")
            salida.append("")
            emitir(cuerpo["hijos"] if cuerpo else [h for h in dentro if h is not cab], salida)
            salida.append(c)
        elif re.search(r"\{#refs\}", n["crudo"]):
            emitir(dentro, salida)  # lugar de la bibliografía de Quarto: MyST la pone sola
        else:
            avisos.append(f"Bloque ::: con {n['crudo'].strip()} se dejó sin envoltura.")
            salida.append(f"<!-- MIGRAR: bloque {n['crudo'].strip()} sin equivalente; se dejó solo su contenido -->")
            emitir(dentro, salida)


# ---------- línea a línea ----------

def url_video(u: str) -> str:
    m = re.match(r"https?://(?:www\.)?(?:youtu\.be/|youtube\.com/(?:watch\?v=|embed/|shorts/))([\w-]{6,})", u)
    if m:
        return f"https://www.youtube.com/embed/{m.group(1)}"
    m = re.match(r"https?://(?:www\.)?vimeo\.com/(\d+)", u)
    if m:
        return f"https://player.vimeo.com/video/{m.group(1)}"
    return u


def recurso_destino(rel: str, origen: Path, destino: Path) -> Path:
    """Dónde va en el portal un archivo de MR-Web (imagen, PDF…): junto a la página si estaba en su carpeta;
    si no, en recursos-mrweb/ con su ruta de MR-Web (así lo comparten varias páginas)."""
    try:
        d = destino.parent / (MRWEB / rel).relative_to(origen.parent)
    except ValueError:
        d = RAIZ / "recursos-mrweb" / rel
    return d.with_name(d.name.replace(" ", "-"))  # MyST no decodifica %20 en las rutas


def enlace(dest: str, origen: Path, destino: Path, mig: dict[str, str], copias: dict[str, Path]) -> str:
    """Reescribe un destino de enlace o imagen relativo (o absoluto desde la raíz de MR-Web, «/grd/…»)."""
    if dest.startswith("#"):  # ancla en la misma página: sin tildes ni %xx, como las etiquetas MyST
        return "#" + ancla_myst(unquote(dest[1:])) if len(dest) > 1 else dest
    if re.match(r"^[a-z]+:|^//|^mailto:", dest):
        return dest
    ruta, _, frag = dest.partition("#")
    if not ruta:
        return dest
    ruta = unquote(ruta)
    abs_ = (MRWEB / ruta.lstrip("/")).resolve() if ruta.startswith("/") else (origen.parent / ruta).resolve()
    try:
        rel = abs_.relative_to(MRWEB).as_posix()
    except ValueError:
        # Archivo que ya está en el portal (p. ej. fuentes/cyt/data → ciencia-tecnologia/data): enlace relativo
        # a la página de destino, para que valga aunque la página no esté en la misma carpeta que sus datos.
        if abs_.exists() and abs_.is_relative_to(RAIZ.resolve()):
            return quote(os.path.relpath(abs_, destino.resolve().parent).replace(os.sep, "/")) + ("#" + frag if frag else "")
        avisos.append(f"Enlace fuera de MR-Web: {dest}")
        return dest
    anc = ("#" + ancla_myst(frag)) if frag else ""
    if rel.endswith((".qmd", ".ipynb", ".md")):
        if rel in mig:
            otro = (RAIZ / mig[rel]).resolve()
            return Path("/" + otro.relative_to(RAIZ).as_posix().removesuffix(".md")).as_posix() + anc
        return URL_BASE + re.sub(r"\.(qmd|ipynb|md)$", ".html", rel) + ("#" + frag if frag else "")
    if rel.endswith(".html") and (MRWEB / rel.replace(".html", ".qmd")).exists():
        q = rel.replace(".html", ".qmd")
        return enlace(q + ("#" + frag if frag else ""), MRWEB / "x", destino, mig, copias) if q in mig else URL_BASE + rel
    if not abs_.exists():
        avisos.append(f"Archivo enlazado que no existe en MR-Web: {dest}")
        return URL_BASE + rel
    copias[rel] = recurso_destino(rel, origen, destino)
    return quote(os.path.relpath(copias[rel], destino.parent).replace(os.sep, "/"))


TEXTO_ENLACE = r"(?:\\.|[^\]\\])*"   # texto de enlace o alt, admite corchetes escapados \[ \]


def en_linea(l: str, origen: Path, destino: Path, mig, copias) -> str:
    return re.sub(rf"(!?\[{TEXTO_ENLACE}\])\(([^)\s]+)(\s+\"[^\"]*\")?\)",
                  lambda m: f"{m.group(1)}({enlace(m.group(2), origen, destino, mig, copias)}{m.group(3) or ''})", l)


def linea(l: str, origen: Path, destino: Path, mig, copias, marcas: list[str]) -> list[str]:
    # varios videos en la misma línea: uno por bloque
    if len(re.findall(r"\{\{<\s*video", l)) > 1:
        partes = [x for x in re.split(r"(?=\{\{<\s*video)", l) if x.strip()]
        out = []
        for x in partes:
            out += linea(x, origen, destino, mig, copias, marcas) + [""]
        return out
    # video
    m = re.match(r'^\s*\{\{<\s*video\s*"?([^"\s>]+)[^>]*>\}\}\s*(.*)$', l)
    if m:
        pie = m.group(2).strip()
        out = [f"```{{iframe}} {url_video(m.group(1))}", ":width: 100%"]
        if pie:
            out.append(pie)
        return out + ["```"]
    # etiquetas de documento HTML pegadas dentro de la página: React no puede hidratarlas (error #418)
    if re.match(r"^\s*(</?(html|head|body)\b[^>]*>|<!DOCTYPE[^>]*>|<meta\b[^>]*>|<title>.*</title>)\s*$", l, re.I):
        return []
    if re.search(r"\{\{<\s*(pagebreak|lipsum)", l):
        return []
    if re.search(r"\{\{<", l):
        marcas.append(l.strip())
        return [f"<!-- MIGRAR: shortcode {l.strip()} -->", l]
    # encabezados: quitar negrita, poner etiqueta con el ancla de Quarto
    mh = re.match(r"^(#{1,6})\s+(.+?)\s*(\{#([\w-]+)[^}]*\})?\s*$", l)
    if mh:
        texto = re.sub(r"^\*\*(.+)\*\*$", r"\1", mh.group(2).strip())
        texto = re.sub(r"(!\[[^\]]*\]\([^)]*\))\{[^}]*\}", r"\1", texto)  # imagen con atributos en un título
        texto = en_linea(texto, origen, destino, mig, copias)
        ancla = mh.group(4) or ancla_quarto(texto)
        return ["", f"({ancla_myst(ancla)})=", f"{mh.group(1)} {texto}"]
    # imagen con atributos
    mi = re.match(r"^\s*!\[(.*)\]\((\S+?)(?:\s+\"[^\"]*\")?\)\{([^}]*)\}\s*$", l)  # el pie puede traer enlaces
    if mi:
        alt, src, at = mi.groups()
        src = enlace(src, origen, destino, mig, copias)
        lab = re.search(r"#(fig-[\w-]+)", at)
        ancho = re.search(r'width="?([\w.%]+)"?', at)
        alin = re.search(r'fig-align="?(\w+)"?', at)
        if lab or alt:
            out = [f"```{{figure}} {src}"] + ([f":label: {lab.group(1)}"] if lab else [])
        else:
            out = [f"```{{image}} {src}"]
        out += ([f":width: {ancho.group(1)}"] if ancho else []) + ([f":align: {alin.group(1)}"] if alin else [])
        if alt and not lab and out[0].startswith("```{image"):
            out.append(f":alt: {alt}")
        return out + ([en_linea(alt, origen, destino, mig, copias)] if (lab or alt) else []) + ["```"]
    # imagen sola en su párrafo con texto alternativo: Quarto la muestra como figura con ese pie
    ms = re.match(r"^(\s*)!\[(.*)\]\((\S+?)(?:\s+\"[^\"]*\")?\)\s*$", l)  # el pie puede traer enlaces
    if ms and ms.group(2).strip() and not re.match(r"https?://(?:www\.)?(?:youtube\.com|youtu\.be|vimeo\.com)/", ms.group(3)):
        sang, alt, src = ms.groups()
        src = enlace(src, origen, destino, mig, copias)
        return [f"{sang}```{{figure}} {src}", f"{sang}{en_linea(alt, origen, destino, mig, copias)}", f"{sang}```"]
    # videos escritos como imagen (Quarto los inserta): se sacan de la línea y van como iframe debajo
    videos = []

    def _video(m):
        videos.append((m.group(2), m.group(1)))
        return ""
    l = re.sub(r"!\[([^\]]*)\]\((https?://(?:www\.)?(?:youtube\.com|youtu\.be|vimeo\.com)/[^)\s]+)\)(\{[^}]*\})?", _video, l)
    if videos:
        out = [l.rstrip()] if l.strip() else []
        mi = re.match(r"^(\s*)([-*+]|\d+[.)])(\s+)", l)  # dentro de un ítem de lista: alinear con su contenido
        sang = " " * len(mi.group(0)) if mi else (re.match(r"^(\s*)", l).group(1) if l.strip() else "")
        for u, alt in videos:
            out += ["", f"{sang}```{{iframe}} {url_video(u)}", f"{sang}:width: 100%"] + ([f"{sang}{alt}"] if alt else []) + [f"{sang}```", ""]
        return out
    # @usuario (redes sociales): en MyST sería una cita; se escapa. No toca correos, URLs ni @fig-…
    if not CITAS[0]:  # con bibliografía, @clave es una cita y se deja
        l = re.sub(r"(?<![\w/\\.])@(?!(?:fig|tbl|sec|eq)-)(?=\w)", r"\\@", l)
    l = re.sub(r"`([^`]*)`\{=html\}", r"\1", l)  # HTML en línea de Pandoc
    # enlaces e imágenes en línea
    l = en_linea(l, origen, destino, mig, copias)
    l = re.sub(r"(?<!\!)\[([^\]]+)\]\{[^}]*\}", r"\1", l)          # spans
    l = re.sub(r"(?<![\w@])@(fig|tbl|sec|eq)-([\w-]+)", r"[](#\1-\2)", l)  # referencias cruzadas
    return [l]


def convertir(src_rel: str, dst_rel: str) -> tuple[str, list[str], set[str]]:
    origen = MRWEB / src_rel
    destino = RAIZ / dst_rel
    mig = migradas()
    mig[src_rel] = dst_rel  # para que los enlaces a sí misma (anclas) queden internos
    txt = origen.read_text(encoding="utf-8")
    fm_m = re.match(r"^---\s*\n(.*?)\n---\s*\n", txt, re.S)
    fm = (yaml.safe_load(fm_m.group(1)) or {}) if fm_m else {}
    cuerpo = txt[fm_m.end():] if fm_m else txt
    marcas: list[str] = []
    GENERADOS.clear()
    CITAS[0] = False
    if "revealjs" in str(fm.get("format", "")):
        marcas.append("formato revealjs (diapositivas)")
    for k in list(fm):  # claves escritas con mayúscula (Title:) que Quarto no reconoce
        if k != k.lower() and k.lower() not in fm and k.lower() in ("title", "subtitle", "author", "date", "description"):
            fm[k.lower()] = fm.pop(k)
    for k in list(fm):
        if k in FUERA_FM:
            fm.pop(k)
    if fm.get("bibliography") and not re.search(r"\[@|(?<![\w@\\])@[A-Za-z][\w:-]*\d", cuerpo):
        fm.pop("bibliography")  # sin citas: la bibliografía sobra (y su ::: {#refs})
    elif fm.get("bibliography"):  # MyST lee .bib con citas [@clave]: se copia el archivo junto a la página
        CITAS[0] = True
        bibs = fm["bibliography"] if isinstance(fm["bibliography"], list) else [fm["bibliography"]]
        for b in bibs:
            if (origen.parent / b).exists():
                GENERADOS[destino.parent / b] = (origen.parent / b).resolve()
            else:
                marcas.append(f"bibliografía {b} no encontrada")
    # CSS de cabecera de la página (format: html: include-in-header / css): va a sus bloques HTML
    css, cabecera = "", ""
    fmt = (fm.get("format") or {}) if isinstance(fm.get("format"), dict) else {}
    hh = (fmt.get("html") or {}) if isinstance(fmt.get("html"), dict) else {}
    for k in ("include-in-header", "css"):
        v = hh.get(k)
        for x in (v if isinstance(v, list) else [v] if v else []):
            if isinstance(x, dict):
                cabecera += x.get("text", "")
            elif (origen.parent / x).exists():
                t = (origen.parent / x).read_text(encoding="utf-8")
                if k == "css":
                    css += t
                else:
                    css += "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", t, re.S))
                    cabecera += "".join(re.findall(r"<script.*?</script>", t, re.S))
    if "categories" in fm:
        fm["tags"] = fm.pop("categories")
    if not fm.get("lang"):
        fm["lang"] = "es"

    copias: dict[str, Path] = {}
    lineas_in = cuerpo.splitlines()
    # bloques de código especiales primero (para no tocarlos línea a línea)
    salida_pre: list[str] = []
    i = 0
    nb = 0
    ojs = bloques_ojs(lineas_in)
    fuentes_ojs = [{"src": "\n".join(lineas_in[a + 1:f]), "grupo": g} for a, (f, g) in sorted(ojs.items())]
    hechos_ojs: set[int] = set()
    while i < len(lineas_in):
        if i in ojs:  # Observable JS → bloque con el motor de Observable (uno por grupo de bloques seguidos)
            fin, g = ojs[i]
            src = "\n".join(lineas_in[i + 1:fin])
            if not re.search(r"^//\|\s*echo:\s*false", src, re.M):
                salida_pre += ["", "```javascript"] + [x for x in src.splitlines() if not x.startswith("//|")] + ["```", ""]
            ultimo = max(a for a, (_, gg) in ojs.items() if gg == g)
            if i == ultimo and g not in hechos_ojs:
                hechos_ojs.add(g)
                nb += 1
                ident = re.sub(r"\.md$", "", destino.relative_to(RAIZ).as_posix()).replace("/", "-").lower() + f"-{nb}"
                js = OJS_JS.replace("__BLOQUES__", json.dumps(fuentes_ojs, ensure_ascii=False).replace("</", "<\\/")).replace("__GRUPO__", str(g))
                GENERADOS[BLOQUES / f"{ident}.html"] = documento(js, ident, OJS_CSS)
                salida_pre.append(f'<div class="bloque-html bloque-src-{ident}"></div>')
            i = fin + 1
            continue
        l = lineas_in[i]
        mg = re.match(r"^(\s*)(`{3,}|~{3,})(?!\s*\{(?:=html|r|python|ojs|julia|bash)\b)", l)
        if mg:  # bloque de código normal (p. ej. ejemplos de Quarto): se copia sin tocar
            fin = i + 1
            while fin < len(lineas_in) and not re.match(rf"^\s*{re.escape(mg.group(2))}\s*$", lineas_in[fin]):
                fin += 1
            salida_pre.extend(lineas_in[i:fin + 1])
            i = fin + 1
            continue
        mt = re.match(r"^:{3,}\s*\{#(viz\d+)\s+\.tableauPlaceholder", l)
        if mt:  # incrustación de Tableau Public (div + script de la página) → iframe directo a la vista
            fin = i + 1
            while fin < len(lineas_in) and not CIERRA.match(lineas_in[fin]):
                fin += 1
            trozo = "\n".join(lineas_in[i:fin]).replace("&#47;", "/")
            nm = re.search(r"<param name='name' value='([^']+)'", trozo)
            pa = re.search(r"<param name='path' value='([^']+)'", trozo)
            url = (f"https://public.tableau.com/views/{nm.group(1)}" if nm else
                   f"https://public.tableau.com/{pa.group(1)}" if pa else None)
            if url:
                salida_pre += ["", f"```{{iframe}} {url}?:embed=y&:showVizHome=no", ":width: 100%", "```", ""]
            else:
                marcas.append("Tableau sin vista reconocible")
            i = fin + 1
            # el script de la página que dimensiona la incrustación ya no hace falta
            k = i
            while k < len(lineas_in) and not lineas_in[k].strip():
                k += 1
            if k < len(lineas_in) and re.match(r"^`{3,}\s*\{=html\}", lineas_in[k]):
                f2 = k + 1
                while f2 < len(lineas_in) and not lineas_in[f2].startswith("```"):
                    f2 += 1
                if mt.group(1) in "\n".join(lineas_in[k:f2]):
                    i = f2 + 1
            continue
        mi = re.match(r"^\s*\{\{<\s*include\s+(\S+?)\s*>\}\}\s*$", l)
        # include solo dentro de un bloque ```{=html}: es el mismo include
        if not mi and re.match(r"^`{3,}\s*\{=html\}\s*$", l) and i + 2 < len(lineas_in) and re.match(r"^`{3,}\s*$", lineas_in[i + 2]):
            mi = re.match(r"^\s*\{\{<\s*include\s+(\S+?)\s*>\}\}\s*$", lineas_in[i + 1])
            if mi:
                i += 2
        if mi:
            inc = (origen.parent / mi.group(1)).resolve()
            if inc.suffix == ".html" and inc.exists():
                nb += 1
                resumen_visual.slug = re.sub(r"^_|-resumen-visual$", "", inc.stem)
                salida_pre.extend(bloque_html(inc.read_text(encoding="utf-8"), inc, destino, mig, css, cabecera, nb))
            else:
                marcas.append(f"include {mi.group(1)}")
                salida_pre.append(f"<!-- MIGRAR: include {mi.group(1)} -->")
            i += 1
            continue
        m = re.match(r"^(`{3,})\s*\{(=html|r|python|ojs|julia|bash)[^}]*\}", l)
        if m:
            fin = i + 1
            while fin < len(lineas_in) and not lineas_in[fin].startswith(m.group(1)):
                fin += 1
            tipo = m.group(2)
            if tipo == "=html":
                nb += 1
                resumen_visual.slug = Path(dst_rel).stem + (f"-{nb}" if nb > 1 else "")
                salida_pre.extend(bloque_html("\n".join(lineas_in[i + 1:fin]), origen, destino, mig, css, cabecera, nb))
                i = fin + 1
                continue
            else:
                marcas.append(f"código ejecutable {tipo}")
                salida_pre.append(f"<!-- MIGRAR: bloque {tipo} ejecutable (el portal no ejecuta código) -->")
            salida_pre.extend(lineas_in[i:fin + 1])
            i = fin + 1
            continue
        if re.search(r"<script|<style|<svg", l):
            marcas.append("HTML con <script>, <style> o <svg>")
            salida_pre.append("<!-- MIGRAR: MyST borra <script>, <style> y <svg> -->")
        salida_pre.append(l)
        i += 1

    # líneas fuera de bloques de código
    proc: list[str] = []
    en_codigo = None
    for l in salida_pre:
        mc = re.match(r"^(`{3,}|~{3,})", l)
        if en_codigo:
            proc.append(l)
            if mc and l.strip().startswith(en_codigo):
                en_codigo = None
            continue
        if mc:
            en_codigo = mc.group(1)
            proc.append(l)
            continue
        if ABRE.match(l) or CIERRA.match(l):
            proc.append(l)
            continue
        proc.extend(linea(l, origen, destino, mig, copias, marcas))
    final: list[str] = []
    emitir(arbol(proc)["hijos"], final)

    final = desplegables(final)
    final = restos_quarto("\n".join(final)).split("\n")

    # La etiqueta (ancla)= no puede repetirse: numerar las repetidas como hace Pandoc (-1, -2…)
    vistos: dict[str, int] = {}
    for k, l in enumerate(final):
        m = re.match(r"^\(([\w-]+)\)=$", l)
        if m:
            a = m.group(1)
            if a in vistos:
                vistos[a] += 1
                final[k] = f"({a}-{vistos[a]})="
            else:
                vistos[a] = 0
    cuerpo_out = "\n".join(final)
    cuerpo_out = re.sub(r"\n{3,}", "\n\n", cuerpo_out).strip() + "\n"
    cab = yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, width=1000).strip()
    nota = f"<!-- Migrado de MR-Web: {src_rel} → {dst_rel} (scripts/qmd_a_myst.py) -->"
    return f"---\n{cab}\n---\n\n{nota}\n\n{cuerpo_out}", marcas, copias


PIE_TABLA = re.compile(r"^: (\S.*?)\s*(?:\{([^{}]*)\})?\s*$")
ATRIB_ENLACE = re.compile(r"(\]\([^)\s]*\))\{[.#][^}]*\}")


def restos_quarto(texto: str) -> str:
    """Sintaxis de Quarto que MyST mostraría como texto:
    - pie de tabla «: Título {#tbl-x .clase tbl-colwidths=…}» junto a una tabla → directiva {table} con :label:;
    - atributos tras un enlace «[t](u){.btn …}» → se quitan (queda el enlace).
    Fuera de los bloques de código. Lo usan este conversor y, una vez, las páginas ya migradas."""
    lineas = texto.split("\n")
    valla, en_cod = None, [False] * len(lineas)
    for k, l in enumerate(lineas):
        m = re.match(r"^\s*(`{3,}|~{3,})", l)
        if valla:
            en_cod[k] = True
            if m and m.group(1)[0] == valla[0] and len(m.group(1)) >= len(valla) and not l.strip()[len(m.group(1)):].strip():
                valla = None
        elif m:
            valla, en_cod[k] = m.group(1), True
    es_tabla = lambda k: 0 <= k < len(lineas) and not en_cod[k] and lineas[k].lstrip().startswith("|")
    quitar, envolver = set(), []
    for k, l in enumerate(lineas):
        m = PIE_TABLA.match(l)
        if en_cod[k] or not m:
            continue
        j = k - 1
        while j >= 0 and not lineas[j].strip():
            j -= 1
        if es_tabla(j):
            fin, ini = j, j
            while es_tabla(ini - 1):
                ini -= 1
        else:
            j = k + 1
            while j < len(lineas) and not lineas[j].strip():
                j += 1
            if not es_tabla(j):
                continue                      # no es pie de tabla (p. ej., lista de definiciones)
            ini = fin = j
            while es_tabla(fin + 1):
                fin += 1
        etiqueta = re.search(r"#([\w-]+)", m.group(2) or "")
        quitar.add(k)
        envolver.append((ini, fin, m.group(1), etiqueta.group(1) if etiqueta else None))
    abre, cierra = {}, set()
    for ini, fin, titulo, etiqueta in envolver:
        sangria = re.match(r"^\s*", lineas[ini]).group(0)
        abre[ini] = [f"{sangria}```{{table}} {titulo}"] + ([f"{sangria}:label: {etiqueta}"] if etiqueta else []) + [""]
        cierra.add(fin)
    out = []
    for k, l in enumerate(lineas):
        if k in quitar:
            continue
        out.extend(abre.get(k, []))
        out.append(l if en_cod[k] else ATRIB_ENLACE.sub(r"\1", l))
        if k in cierra:
            out.append(re.match(r"^\s*", l).group(0) + "```")
    return "\n".join(out)


def desplegables(lineas: list[str]) -> list[str]:
    """<details><summary>T</summary> … </details> → {dropdown} de MyST: dentro de HTML, MyST no lee el Markdown
    (Pandoc sí). Vallas de 8 dos puntos (7, 6… si se anidan) para no chocar con las directivas de dentro."""
    out, pila, cod, i = [], [], None, 0
    while i < len(lineas):
        l = lineas[i]
        mc = re.match(r"^\s*(`{3,}|~{3,})", l)
        if cod:
            out.append(l)
            if mc and l.strip().startswith(cod) and not l.strip()[len(cod):].strip():
                cod = None
            i += 1
            continue
        if mc:
            cod = mc.group(1); out.append(l); i += 1
            continue
        md = re.match(r"^\s*<details(\s+open)?[^>]*>\s*(.*)$", l)
        if md:
            resto = md.group(2).strip()
            j = i + 1
            if not resto:  # el <summary> puede venir en las líneas siguientes
                while j < len(lineas) and not lineas[j].strip():
                    j += 1
                resto = lineas[j].strip() if j < len(lineas) else ""
                j += 1
            ms = re.match(r"^<summary>(.*?)</summary>\s*(.*)$", resto, re.S)
            if ms:
                c = ":" * (8 - min(len(pila), 4))
                pila.append(c)
                out += ["", f"{c}{{dropdown}} {ms.group(1).strip()}"] + ([":open:"] if md.group(1) else []) + [""]
                if ms.group(2).strip():
                    out.append(ms.group(2))
                i = j
                continue
        if pila and re.match(r"^\s*</details>\s*$", l):
            out += ["", pila.pop(), ""]
            i += 1
            continue
        out.append(l)
        i += 1
    return out


def registrar(src_rel: str, dst_rel: str):
    mig = migradas()
    mig[src_rel] = dst_rel
    cab = ("# Páginas de MR-Web migradas al portal (las escribe scripts/qmd_a_myst.py).\n"
           "# construir.py enlaza sus tarjetas a la página del portal; inyectar_js.py hará las redirecciones desde /web/.\n")
    MIGRADAS_YML.write_text(cab + yaml.safe_dump(dict(sorted(mig.items())), allow_unicode=True, sort_keys=False), encoding="utf-8")


def agregar_toc(dst_rel: str, padre: str | None = None):
    """Añade - file: <dst> como hija de - file: <padre> (por defecto <sección>.md) en myst.yml, al final de sus hijas."""
    p = RAIZ / "myst.yml"
    t = p.read_text(encoding="utf-8")
    if re.search(rf"^\s*- file:\s*{re.escape(dst_rel)}\s*$", t, re.M):
        return
    sec = padre or dst_rel.split("/")[0] + ".md"
    lineas = t.splitlines()
    idx = next((i for i, l in enumerate(lineas) if re.match(rf"^(\s*)- file:\s*{re.escape(sec)}\s*$", l)), None)
    if idx is None:
        raise SystemExit(f"No encuentro «- file: {sec}» en myst.yml")
    sang = re.match(r"^(\s*)", lineas[idx]).group(1)
    if idx + 1 < len(lineas) and lineas[idx + 1].strip() == "children:":
        j = idx + 2
        while j < len(lineas) and (lineas[j].startswith(sang + "    - file:") or lineas[j].startswith(sang + "      ")):
            j += 1  # salta también las hijas de las hijas
        lineas.insert(j, f"{sang}    - file: {dst_rel}")
    else:
        lineas[idx + 1:idx + 1] = [f"{sang}  children:", f"{sang}    - file: {dst_rel}"]
    p.write_text("\n".join(lineas) + "\n", encoding="utf-8")


def main():
    args = [a for i, a in enumerate(sys.argv[1:], 1) if not a.startswith("--") and sys.argv[i - 1] != "--padre"]
    if len(args) != 2:
        sys.exit(__doc__)
    src_rel, dst_rel = args
    if not (MRWEB / src_rel).exists():
        sys.exit(f"No existe en MR-Web: {src_rel}")
    if "--indice" in sys.argv:  # índice de MR-Web que reemplaza una página del portal: solo se registra (enlaces y redirecciones)
        registrar(src_rel, dst_rel)
        print(f"{src_rel} → {dst_rel} (solo registrado)")
        return
    destino = RAIZ / dst_rel
    if destino.exists() and "--forzar" not in sys.argv:
        sys.exit(f"Ya existe {dst_rel} (usa --forzar para reescribirlo)")
    texto, marcas, copias = convertir(src_rel, dst_rel)
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(texto, encoding="utf-8")
    for dst, contenido in GENERADOS.items():
        dst.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(contenido, Path):
            shutil.copy2(contenido, dst)
        else:
            dst.write_text(contenido, encoding="utf-8")
    for rel, dst in sorted(copias.items()):
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(MRWEB / rel, dst)
    registrar(src_rel, dst_rel)
    if "--toc" in sys.argv:
        padre = sys.argv[sys.argv.index("--padre") + 1] if "--padre" in sys.argv else None
        agregar_toc(dst_rel, padre)
    print(f"{src_rel} → {dst_rel}" + (f" · {len(copias)} archivos copiados" if copias else "")
          + (f" · {len(GENERADOS)} bloques/recursos generados" if GENERADOS else ""))
    for a in avisos:
        print("  AVISO ", a)
    for m in dict.fromkeys(marcas):
        print("  MIGRAR", m)
    sys.exit(2 if marcas else 0)


if __name__ == "__main__":
    main()
