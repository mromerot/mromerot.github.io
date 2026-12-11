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
- marca con <!-- MIGRAR: … --> lo que no sabe convertir (HTML crudo, include, código ejecutable, OJS, revealjs).
Con --toc añade la página como hija de su sección en myst.yml (o de --padre <archivo.md>). Registra el par en
datos/migradas.yml. Con --indice solo registra el par (un índice de MR-Web que reemplaza una página del portal).
Sale con código 2 si quedó algo marcado MIGRAR (la página necesita trabajo a mano).
"""
from __future__ import annotations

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

ABRE = re.compile(r"^(?P<c>:{3,})\s*(?:\{(?P<attr>[^}]*)\}|(?P<cls>[\w-]+))\s*$")
CIERRA = re.compile(r"^:{3,}\s*$")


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
    if re.match(r"^[a-z]+:|^#|^//|^mailto:", dest):
        return dest
    ruta, _, frag = dest.partition("#")
    if not ruta:
        return dest
    ruta = unquote(ruta)
    abs_ = (MRWEB / ruta.lstrip("/")).resolve() if ruta.startswith("/") else (origen.parent / ruta).resolve()
    try:
        rel = abs_.relative_to(MRWEB).as_posix()
    except ValueError:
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
    l = re.sub(r"(?<![\w/\\.])@(?!(?:fig|tbl|sec|eq)-)(?=\w)", r"\\@", l)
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
    elif fm.get("bibliography"):
        marcas.append("citas con bibliography (revisar la bibliografía en MyST)")
    if "categories" in fm:
        fm["tags"] = fm.pop("categories")
    if not fm.get("lang"):
        fm["lang"] = "es"

    copias: dict[str, Path] = {}
    lineas_in = cuerpo.splitlines()
    # bloques de código especiales primero (para no tocarlos línea a línea)
    salida_pre: list[str] = []
    i = 0
    while i < len(lineas_in):
        l = lineas_in[i]
        m = re.match(r"^(`{3,})\s*\{(=html|r|python|ojs|julia|bash)[^}]*\}", l)
        if m:
            fin = i + 1
            while fin < len(lineas_in) and not lineas_in[fin].startswith(m.group(1)):
                fin += 1
            tipo = m.group(2)
            if tipo == "=html":
                marcas.append("HTML crudo ```{=html}")
                salida_pre.append("<!-- MIGRAR: HTML crudo (MyST lo rechaza): pasarlo a un HTML aparte servido por iframe -->")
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
    for rel, dst in sorted(copias.items()):
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(MRWEB / rel, dst)
    registrar(src_rel, dst_rel)
    if "--toc" in sys.argv:
        padre = sys.argv[sys.argv.index("--padre") + 1] if "--padre" in sys.argv else None
        agregar_toc(dst_rel, padre)
    print(f"{src_rel} → {dst_rel}" + (f" · {len(copias)} archivos copiados" if copias else ""))
    for a in avisos:
        print("  AVISO ", a)
    for m in dict.fromkeys(marcas):
        print("  MIGRAR", m)
    sys.exit(2 if marcas else 0)


if __name__ == "__main__":
    main()
