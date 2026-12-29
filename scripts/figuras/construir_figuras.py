#!/usr/bin/env python3
"""Figuras en HTML puro (HTML, CSS y SVG; sin librerías) de los artículos que no tenían gráficos.

Uso (lo corre scripts/generar_html.py desde datos/generadores.yml):  construir_figuras.py <raíz> <carpeta de salida>

- Las figuras de datos leen las tablas del .md: si cambia la tabla, cambia la figura (y verificar.py avisa).
- Los fenómenos físicos están en escenas.py y siguen la guía del portal (ciencia-datos/ilustraciones.md).
- Cada figura dice su fuente y su estatus: datos del artículo, esquema sin escala o lectura del autor.
"""
import html
import re
import sys
from pathlib import Path

import escenas

RAIZ, SALIDA = Path(sys.argv[1]), Path(sys.argv[2])
e = lambda s: html.escape(str(s), quote=True)
FIG = {}

CSS = """
:root{--tinta:#191919;--tenue:#5f6368;--linea:#dfe3e8;--caja:#f6f8fa;--fondo:#fff;--a:#257de0;--a2:#b6d5f8;--b:#f47230;--c:#00b894;
--agua:#9dc8f7;--agua2:#519ced;--tierra:#cdb79a;--tierra2:#a78b66;--calor:#f47230}
body.oscuro{--tinta:#efefef;--tenue:#a9b0b4;--linea:#3a4245;--caja:#272d30;--fondo:#1d2224;--a:#338ced;--a2:#1c4a80;--b:#e76624;--c:#00a888;
--agua:#1b4f86;--agua2:#338ced;--tierra:#6d5b44;--tierra2:#8f7857;--calor:#e76624}
.f{margin:0;color:var(--tinta);font-size:15px;line-height:1.4;padding:2px}
.f h3{font-size:1.1rem;font-weight:650;margin:0 0 2px}.f .s{color:var(--tenue);margin:0 0 12px;font-size:.92rem}
.f figcaption{color:var(--tenue);font-size:.8rem;margin-top:12px;border-top:1px solid var(--linea);padding-top:7px}
.f figcaption a{color:inherit}.f svg{display:block;width:100%;height:auto}
.ley{display:flex;flex-wrap:wrap;gap:4px 16px;font-size:.84rem;color:var(--tenue);margin:0 0 10px}
.ley i{display:inline-block;width:11px;height:11px;border-radius:50%;margin-right:5px;vertical-align:-1px}
.esc{max-width:660px;margin:0 auto}
ol.n{list-style:none;margin:12px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:8px 18px}
ol.n li{display:grid;grid-template-columns:24px 1fr;gap:8px;font-size:.9rem}
.num{width:23px;height:23px;border-radius:50%;background:var(--tinta);color:var(--fondo);font-size:.8rem;font-weight:700;display:grid;place-items:center}
.t text{font-family:inherit;fill:var(--tinta)}.t .m circle{fill:var(--tinta)}.t .m text{fill:var(--fondo);font-size:14px;font-weight:700;text-anchor:middle}
.pan{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:12px}
.p{background:var(--caja);border:1px solid var(--linea);border-radius:10px;padding:10px 12px;font-size:.88rem}
.p b{display:block;font-size:.96rem}.p p{margin:4px 0 0;color:var(--tenue)}
.bar{display:grid;grid-template-columns:minmax(125px,34%) 1fr;gap:3px 10px;align-items:center;font-size:.87rem}
.bar>span{line-height:1.2;hyphens:auto}.pista{display:flex;gap:2px;align-items:center;height:18px}.pista u{display:block;height:13px;text-decoration:none}
.pista u:last-of-type{border-radius:0 4px 4px 0}.pista em{font-style:normal;margin-left:5px;font-size:.8rem;color:var(--tenue);white-space:nowrap}
.rec{position:relative;height:18px}.rec::before{content:"";position:absolute;left:0;right:0;top:8.5px;height:1px;background:var(--linea)}
.rec s{position:absolute;top:8px;height:2px;background:var(--a2)}.rec i{position:absolute;top:4px;width:10px;height:10px;border-radius:50%;margin-left:-5px;background:var(--a);box-shadow:0 0 0 2px var(--fondo)}
.rec i.v{background:var(--fondo);border:2px solid var(--tenue)}
.grp{grid-column:1/-1;font-weight:650;margin-top:8px}
[data-t]{cursor:default}#tt{position:fixed;z-index:9;pointer-events:none;background:var(--tinta);color:var(--fondo);font-size:.8rem;padding:4px 8px;border-radius:6px;max-width:240px;display:none}
"""
JS = """<div id="tt" role="status"></div><script>(function(){var t=document.getElementById('tt');
function v(e){var x=e.target.closest&&e.target.closest('[data-t]');if(!x){t.style.display='none';return}
t.textContent=x.getAttribute('data-t');t.style.display='block';var a=e.clientX||0,b=e.clientY||0;
t.style.left=Math.max(4,Math.min(a+12,innerWidth-t.offsetWidth-6))+'px';t.style.top=(b>50?b-t.offsetHeight-10:b+16)+'px'}
document.addEventListener('pointermove',v);document.addEventListener('pointerdown',v)})();</script>"""


def fig(slug, titulo, sub, cuerpo, pie, css=""):
    h = (f'<style>{CSS}{css}</style><figure class="f"><h3>{titulo}</h3><p class="s">{sub}</p>{cuerpo}'
         f'<figcaption>{pie}</figcaption></figure>' + (JS if "data-t=" in cuerpo else ""))
    FIG[slug] = h


def limpio(s):
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)
    return re.sub(r"[*_`]", "", s).strip()


def leer(ruta):
    return (RAIZ / ruta).read_text(encoding="utf-8")


def tabla(texto, cabecera, n=0):
    """Filas de la tabla Markdown número n cuya primera fila empieza con `cabecera`."""
    lin = texto.splitlines()
    k = [i for i, l in enumerate(lin) if l.startswith(cabecera)][n]
    out = []
    for l in lin[k + 2:]:
        if not l.startswith("|"):
            break
        out.append([limpio(c) for c in l.strip().strip("|").split("|")])
    assert out, cabecera
    return out


def num(s):
    s = s.replace(",", ".")
    return float(s) if re.fullmatch(r"[\d.]+", s) else 0.0


es = lambda x, d=2: f"{x:.{d}f}".replace(".", ",")
lista = lambda xs: '<ol class="n">' + "".join(f'<li><span class="num">{k}</span><span>{x}</span></li>' for k, x in enumerate(xs, 1)) + "</ol>"
m = lambda k, x, y: f'<g class="m"><circle cx="{x}" cy="{y}" r="12"/><text x="{x}" y="{y + 5}">{k}</text></g>'
FLECHA = ('<defs><marker id="fl" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
          '<path d="M0 0L10 5L0 10z" fill="context-stroke"/></marker></defs>')
svg = lambda w, h, alt, c: f'<svg class="t" viewBox="0 0 {w} {h}" role="img" aria-label="{e(alt)}">{FLECHA}{c}</svg>'
fl = lambda d, col="var(--tinta)", g=3: f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{g}" marker-end="url(#fl)"/>'

# ------------------------------------------------------------------ figuras de datos
# 1. Estado de la ciencia en Asia-Pacífico: 2020 → 2024
t = leer("desastres/cienciaytecnologia/estado-ciencia.md")
a20, a24 = tabla(t, "| Resultado | PA1", 0), tabla(t, "| Resultado | PA1", 2)
pas = ["Comprender el riesgo", "Gobernanza", "Inversión", "Preparación"]
pos = lambda v: (v - 2.4) / (3.4 - 2.4) * 100
cambios = {(r, k): num(a24[r][k + 1]) - num(a20[r][k + 1]) for r in range(4) for k in range(4)}
mayor = max(cambios, key=cambios.get)
assert mayor == (2, 3), mayor   # el título lo afirma
c = '<div class="ley"><span><i style="border:2px solid var(--tenue)"></i>2020</span><span><i style="background:var(--a)"></i>2024 (con su valor)</span></div><div class="ma">'
c += '<div class="h"></div>' + "".join(f'<div class="h">PA{k + 1}<small>{p}</small></div>' for k, p in enumerate(pas))
for r in range(4):
    c += f'<div class="r">{e(re.sub(r"^[0-9. ]+", "", a24[r][0]))}</div>'
    for k in range(4):
        x, y = num(a20[r][k + 1]), num(a24[r][k + 1])
        c += (f'<div class="ce" data-t="PA{k + 1}: {es(x)} en 2020, {es(y)} en 2024 (+{es(y - x)})"><div class="rec"><s style="left:{pos(x):.1f}%;width:{pos(y) - pos(x):.1f}%"></s>'
              f'<i class="v" style="left:{pos(x):.1f}%"></i><i style="left:{pos(y):.1f}%"></i></div><small>{es(y)}</small></div>')
fig("estado-ciencia-avance", "El seguimiento de la preparación es lo que más avanzó, y aun así sigue entre lo más bajo",
    "Implementación de la hoja de ruta de ciencia y tecnología en Asia-Pacífico, por resultado y Prioridad de Acción (PA) de Sendai",
    c + "</div>", "Escala de la encuesta: 1 (deficiente) a 5 (excelente); cada línea muestra solo el tramo de 2,4 a 3,4. Datos: tablas de 2020 y 2024 de este artículo, tomadas de la Tabla 6 del informe.",
    ".ma{display:grid;grid-template-columns:minmax(120px,1.2fr) repeat(4,1fr);gap:8px 16px;align-items:center;font-size:.88rem}.h{font-weight:650;text-align:center}.h small{display:block;font-weight:400;color:var(--tenue)}.ce{text-align:center}.ce small{color:var(--tenue)}"
    "@media(max-width:560px){.ma{grid-template-columns:repeat(4,1fr);gap:4px 12px}.ma>.h:first-child{display:none}.r{grid-column:1/-1;font-weight:600;margin-top:8px}.h small{display:none}}")

# 2. Prioridades: en cuántas listas aparece cada tema
t = leer("desastres/cienciaytecnologia/prioridades-enfoques-principios.md")
f2 = tabla(t, "| Tema | ISC")
c = '<div class="ley"><span><i style="background:var(--a)"></i>Aparece de forma directa (●)</span><span><i style="background:var(--a2)"></i>Aparece en parte (○)</span></div><div class="bar">'
for r in f2:
    d, p = r[1:10].count("●"), r[1:10].count("○")
    c += (f'<span>{e(r[0])}</span><div class="pista" data-t="{e(r[0])}: {d} de 9 listas de forma directa y {p} en parte"><u style="width:{d * 10}%;background:var(--a)"></u>'
          + (f'<u style="width:{p * 10}%;background:var(--a2)"></u>' if p else "") + f'<em>{d}</em></div>')
_o = sorted(f2, key=lambda r: -r[1:10].count("●"))
assert "Tecnología" in _o[0][0] and "Desigualdad" in _o[1][0] and "Salud" in _o[-1][0]   # el título lo afirma
fig("prioridades-consenso", "Tecnología y desigualdad reúnen el mayor consenso; salud y movilidad, el menor",
    "Número de listas, entre las nueve comparadas, que incluyen cada tema", c + "</div>",
    "Conteo de la matriz de coincidencias de este artículo (clasificación del autor). El número cuenta solo las apariciones directas.")

# 3. Tecnologías: qué tanto se mencionan, antes y ahora
t = leer("desastres/cienciaytecnologia/tecnologias-innovaciones.md")
f3 = tabla(t, "| Tecnología o innovación | Documentos")
c = '<div class="ley"><span><i style="border:2px solid var(--tenue)"></i>2019–2022</span><span><i style="background:var(--a)"></i>2023–2026</span></div><div class="bar tec">'
for g, nom in (("Emergente", "Emergentes"), ("Señal débil", "Señales débiles"), ("Consolidada", "Consolidadas")):
    c += f'<span class="grp">{nom}</span>'
    for r in sorted((r for r in f3 if r[5].startswith(g)), key=lambda r: -num(r[3])):
        x, y = num(r[2]), num(r[3])
        c += (f'<span>{e(r[0])}</span><div class="rec" data-t="{e(r[0])}: {r[2]} % → {r[3]} % de los documentos ({r[1]} en total)"><s style="left:{min(x, y) * 5}%;width:{abs(y - x) * 5}%"></s>'
              f'<i class="v" style="left:{x * 5}%"></i><i style="left:{y * 5}%"></i></div>')
c += '<span></span><div class="eje">' + "".join(f'<span style="left:{v * 5}%">{v}{" %" if v in (0, 20) else ""}</span>' for v in (0, 5, 10, 15, 20)) + '</div></div>'
_o = sorted(f3, key=lambda r: num(r[3]) - num(r[2]))
assert "Inteligencia" in _o[-1][0] and "Comunicaciones" in _o[0][0]   # el título lo afirma
fig("tecnologias-cambio", "La inteligencia artificial es la que más creció; las comunicaciones, las que más cayeron",
    "Porcentaje de documentos del corpus que mencionan cada tecnología", c,
    "Datos: tabla «Cuáles son emergentes» de este artículo (338 documentos). Pasa el cursor o toca una fila para ver sus cifras.",
    ".eje{position:relative;height:16px;font-size:.75rem;color:var(--tenue)}.eje span{position:absolute;white-space:nowrap;transform:translateX(-50%)}.eje span:first-child{transform:none}.tec{padding-right:16px}")

# 4. Innovaciones: publicaciones, patentes y repositorios
t = leer("desastres/cienciaytecnologia/innovaciones-rrd.md")
f4 = [r for r in tabla(t, "| Cód. | Innovación") if max(num(r[2]), num(r[5]), num(r[6])) >= 5]
f4.sort(key=lambda r: -num(r[2]))
c = '<div class="tri"><b></b><b>Publicaciones</b><b>Patentes</b><b>Repositorios</b>'
for r in f4:
    c += f'<span>{e(r[1])}</span>'
    for k in (2, 5, 6):
        v = num(r[k])
        c += f'<div class="pista"><u style="width:{v / 67 * 72:.1f}%;background:var(--a)"></u><em>{"no aplica" if r[k] == "–" else r[k]}</em></div>'
fig("innovaciones-huella", "Casi todas dejan publicaciones; pocas dejan patentes o código",
    "Registros hallados en las tres hojas de vigilancia, para las innovaciones con cinco o más en alguna de ellas", c + "</div>",
    "Datos: tabla de la pregunta 3 de este artículo (conteo del 1 de diciembre de 2026). Las tres columnas usan la misma escala. «No aplica»: no se buscó en patentes porque no es un objeto patentable.",
    ".tri{display:grid;grid-template-columns:minmax(105px,1.3fr) 1.5fr 1fr 1fr;gap:4px 10px;align-items:center;font-size:.86rem}.tri span{line-height:1.2}.tri b{font-size:.82rem}@media(max-width:480px){.tri{font-size:.76rem;gap:5px 6px}.tri b{font-size:.7rem}.pista em{font-size:.68rem;margin-left:3px}}")

# 5. Hoja de ruta: dónde están las acciones
t = leer("desastres/cienciaytecnologia/hoja-de-ruta-ct.md")
ac = [[int(x) for x in re.findall(r"\d+", g)] for g in re.findall(r"^\*Número total de acciones: [^\n]*\*$", t, re.M)]
assert len(ac) == 4 and all(len(r) == 5 and r[0] == sum(r[1:]) for r in ac), ac
total = sum(r[0] for r in ac)
assert total == 58, total
res = ["Datos y conocimiento", "Difusión", "Seguimiento", "Capacidades"]
mx = max(max(r[1:]) for r in ac)
c = '<div class="mz"><b></b>' + "".join(f"<b>{x}</b>" for x in res) + "<b>Total</b>"
for k, r in enumerate(ac):
    c += f'<span>PA{k + 1}. {pas[k]}</span>' + "".join(
        f'<div class="q" style="--k:{round(12 + 78 * v / mx)}%"><i></i><em>{v}</em></div>' for v in r[1:]) + f"<strong>{r[0]}</strong>"
fig("hoja-ruta-acciones", "La hoja de ruta concentra sus acciones en comprender el riesgo",
    f"Las {total} acciones, por Prioridad de Acción (PA) de Sendai y resultado esperado", c + "</div>",
    "Conteo de las acciones que enumera este artículo. Más intenso: más acciones.",
    ".mz{display:grid;grid-template-columns:1.5fr repeat(4,1fr) .7fr;gap:4px;align-items:center;font-size:.87rem;text-align:center}.mz>span{text-align:left}.mz b{font-size:.78rem;font-weight:600;color:var(--tenue)}.q{position:relative;height:42px;border-radius:5px;overflow:hidden;display:grid;place-items:center}.q i{position:absolute;inset:0;background:var(--a);opacity:var(--k)}.q em{position:relative;font-style:normal;font-weight:650;background:var(--fondo);color:var(--tinta);border-radius:9px;padding:0 8px}@media(max-width:480px){.mz{font-size:.76rem}.mz b{font-size:.62rem;hyphens:auto}}")

# 6. Bases de datos con IA: qué ofrece cada una
t = leer("ciencia-tecnologia/bases-datos-ia.md")


def nivel(s):
    s = s.lower()
    if s.startswith(("sí", "oficial")):
        return 2
    if s.startswith(("parcial", "limitada", "solo", "recolección", "no oficial")):
        return 1
    return 0


filas, k = [], 0
while True:
    try:
        filas += tabla(t, "| Base | Búsqueda con IA propia", k)
        k += 1
    except IndexError:
        break
assert len(filas) > 20
filas.sort(key=lambda r: -sum(nivel(x) for x in r[1:5]))
cab = ["Búsqueda con IA", "API", "MCP", "Modelo propio"]
sim = {2: ("●", "Sí"), 1: ("◐", "Parcial o limitado"), 0: ("–", "No, o no identificado")}
c = '<div class="ley"><span>● Sí</span><span>◐ Parcial, limitado o no oficial</span><span>– No, o no identificado</span></div><div class="ia"><b></b>' + "".join(f"<b>{x}</b>" for x in cab)
for r in filas:
    c += f"<span>{e(re.sub(r' *[(].*?[)]', '', r[0]))}</span>" + "".join(
        f'<i class="n{nivel(x)}" title="{cab[j]}: {sim[nivel(x)][1]}">{sim[nivel(x)][0]}</i>' for j, x in enumerate(r[1:5]))
fig("bases-ia-matriz", "Pocas bases reúnen búsqueda con IA, API y conexión con asistentes",
    "Ordenadas de más a menos funciones disponibles", c + "</div>",
    "Resumen de las tablas de este artículo, según cómo empieza cada celda. Los costos y condiciones están en las tablas.",
    ".ia{display:grid;grid-template-columns:minmax(110px,1.6fr) repeat(4,1fr);gap:3px;align-items:center;text-align:center;font-size:.87rem}.ia span{text-align:left}.ia b{font-size:.78rem;color:var(--tenue)}.ia i{font-style:normal;height:25px;border-radius:4px;display:grid;place-items:center;background:var(--caja);color:var(--tenue)}.ia .n2{background:var(--a);color:#fff}.ia .n1{background:var(--a2);color:var(--tinta)}@media(max-width:480px){.ia b{font-size:.68rem}}")

# ------------------------------------------------------------------ procesos y conceptos
# 7. Bases de datos: filas frente a columnas
cols = ["fecha", "estación", "lluvia", "viento", "sensor", "nota"]


def rejilla(lee):
    h = '<div class="rj">' + "".join(f"<b>{x}</b>" for x in cols)
    for f in range(5):
        h += "".join(f'<i class="{"si" if j in (0, 2) else ("de" if lee == "filas" else "")}"></i>' for j in range(6))
    return h + "</div>"


c = ('<div class="ley"><span><i style="background:var(--a);border-radius:2px"></i>Dato que la consulta necesita</span><span><i style="background:var(--b);border-radius:2px"></i>Se lee sin necesitarse</span><span><i style="border:1px solid var(--tenue);border-radius:2px"></i>No se lee</span></div>'
     f'<div class="pan dos"><div class="p"><b>Orientado a filas</b>{rejilla("filas")}<p>Cada registro se guarda junto: para leer dos columnas pasa por todas. Conviene para registrar operaciones (OLTP).</p></div>'
     f'<div class="p"><b>Orientado a columnas</b>{rejilla("columnas")}<p>Cada columna se guarda junta: lee solo las dos que necesita. Conviene para analizar (OLAP); es la idea detrás de Parquet.</p></div></div>')
fig("filas-columnas", "Una consulta de dos columnas: qué lee cada formato", "Ejemplo: fecha y lluvia de una tabla de seis columnas", c,
    "Esquema del autor a partir de la sección «OLAP frente a OLTP». Los índices y la compresión cambian los detalles en cada sistema.",
    ".dos{grid-template-columns:repeat(auto-fit,minmax(260px,1fr))}.rj{display:grid;grid-template-columns:repeat(6,1fr);gap:3px;margin:8px 0}.rj b{font-size:.68rem;font-weight:500;text-align:center;color:var(--tenue)}.rj i{height:17px;border-radius:3px;border:1px solid var(--linea)}.rj .si{background:var(--a);border-color:var(--a)}.rj .de{background:var(--b);border-color:var(--b)}")

# 8. Innovación: de la idea al uso, y el ciclo que lo sostiene
c = ('<div class="esca"><div class="p"><b>Idea</b><p>La creatividad la produce.</p></div><div class="p"><b>Invención</b><p>Algo nuevo que funciona.</p></div><div class="p k"><b>Innovación</b><p>Llega al uso y genera valor.</p></div></div>'
     '<p class="s" style="margin:18px 0 8px">Para llegar ahí, la organización repite un ciclo de cuatro fases:</p><div class="cic">'
     + "".join(f'<div><span class="num">{k}</span><b>{a}</b><small>{b}</small></div>' for k, (a, b) in enumerate(
         [("Buscar", "señales de amenazas y oportunidades"), ("Seleccionar", "según estrategia y recursos"), ("Implementar", "desarrollar, probar y lanzar"), ("Capturar valor y aprender", "para el siguiente ciclo")], 1))
     + '</div><div class="vuelve">↺ lo aprendido alimenta la nueva búsqueda</div>')
fig("innovacion-camino", "Una idea solo es innovación cuando llega al uso", "Tres pasos que se confunden y el ciclo que los conecta", c,
    "Síntesis de este artículo; el ciclo de cuatro fases es de Tidd y Bessant.",
    ".esca{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;align-items:end}.esca .p:nth-child(1){min-height:74px}.esca .p:nth-child(2){min-height:102px}.esca .p:nth-child(3){min-height:130px}.k{border-color:var(--a);border-width:2px}.cic{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.cic>div{border-top:3px solid var(--a);padding-top:8px;font-size:.9rem}.cic b,.cic small{display:block}.cic small{color:var(--tenue)}.cic .num{margin-bottom:4px}.vuelve{margin-top:10px;text-align:center;font-size:.86rem;color:var(--tenue);border:1px solid var(--linea);border-top:0;border-radius:0 0 12px 12px;padding:4px}@media(max-width:520px){.cic{grid-template-columns:1fr 1fr}.esca .p{padding:8px}}")

# 9. Fondo Verde para el Clima: la ruta y quién actúa
act = ["Proponente", "DNP (NDA)", "Entidad acreditada", "GCF"]
pasos = [("Alinear la idea con las prioridades del país", (0, 1)), ("Presentar la idea al DNP", (0, 1)), ("Conseguir una entidad acreditada", (0, 2)),
         ("Nota conceptual (opcional, recomendada)", (1, 2, 3)), ("Apoyo PPF para los estudios, si hace falta", (0, 1, 2, 3)), ("Formular la propuesta de financiación", (0, 2)),
         ("Carta de no objeción", (1,)), ("Presentación y revisión técnica", (2, 3)), ("Aprobación de la Junta", (3,)), ("Acuerdo legal y desembolsos", (0, 2, 3))]
c = '<div class="car"><b></b>' + "".join(f"<b>{x}</b>" for x in act)
for k, (n, q) in enumerate(pasos, 1):
    c += f'<span><span class="num">{k}</span>{n}</span>' + "".join(f'<i class="{"on" if j in q else ""}" title="{act[j]}{": participa" if j in q else ""}"></i>' for j in range(4))
fig("fondo-verde-ruta", "Del proyecto al desembolso: diez pasos y cuatro actores", "El proponente no llega solo al Fondo: necesita la entidad acreditada y la no objeción del DNP", c + "</div>",
    "Pasos: instructivo de este artículo. Actores: lectura del autor, contrastada con el <a href='https://greenclimate.fund/sites/default/files/decision/b17/decision-b17-09-b17-a4.pdf'>ciclo de proyectos del GCF (decisión B.17/09)</a>. El apoyo PPF también necesita la no objeción del DNP. En el paso 10 el proponente aparece si es el ejecutor local.",
    ".car{display:grid;grid-template-columns:minmax(150px,2.2fr) repeat(4,1fr);align-items:stretch;font-size:.88rem}.car>*{border-bottom:1px solid var(--linea);padding:6px 2px}.car b{font-size:.76rem;color:var(--tenue);text-align:center;align-self:end}.car>span{display:flex;gap:8px;align-items:center;line-height:1.25}.car .num{flex:none}.car i{display:grid;place-items:center}.car i.on::after{content:'';width:15px;height:15px;border-radius:50%;background:var(--a)}@media(max-width:480px){.car{font-size:.8rem;grid-template-columns:2fr repeat(4,1fr)}.car b{font-size:.6rem;hyphens:auto}}")

# 10. Ciencia transdisciplinar
c = '<div class="esc">' + svg(480, 150, "Dos corrientes, la academia y los actores no académicos, se entrelazan en tres fases", (
    '<path d="M10 35C90 35 90 110 170 110S260 35 330 35S410 75 470 75" fill="none" stroke="var(--a)" stroke-width="13" stroke-linecap="round"/>'
    '<path d="M10 110C90 110 90 35 170 35S260 110 330 110S410 75 470 75" fill="none" stroke="var(--b)" stroke-width="13" stroke-linecap="round" opacity=".88"/>'
    + m(1, 90, 73) + m(2, 249, 73) + m(3, 452, 75))) + ('</div><div class="ley" style="justify-content:center;margin-top:8px"><span><i style="background:var(--a)"></i>Academia</span><span><i style="background:var(--b)"></i>Comunidades, decisores y sector privado</span></div>') + lista([
    "<b>Codiseño.</b> La pregunta de investigación se define en conjunto, antes de empezar.",
    "<b>Coproducción.</b> El conocimiento se genera en conjunto, con datos, métodos y saberes de distintas fuentes.",
    "<b>Codifusión.</b> Los resultados y su comunicación se construyen en conjunto; no son un paso final de los investigadores."])
fig("transdisciplina-trenza", "La ciencia transdisciplinar se cruza desde la pregunta, no solo al final", "Tres momentos en que academia y actores no académicos trabajan juntos", c,
    "Esquema del autor a partir de los «Conceptos clave» de este artículo.")

# 11. Párrafos: dónde va la oración temática
pp = [("Al inicio", [0], "La más frecuente en escritura académica."), ("Al final", [5], "Los detalles primero; la idea cierra."), ("Al inicio y al final", [0, 5], "Se plantea y se retoma con otras palabras."),
      ("En el medio", [2], "Contexto, giro y desarrollo."), ("Implícita", [], "El lector la infiere: úsala con cautela.")]
an = [100, 92, 97, 88, 95, 70]
c = '<div class="pan">' + "".join(f'<div class="p"><div class="pr">' + "".join(f'<i class="{"o" if j in s else ""}" style="width:{an[j]}%"></i>' for j in range(6)) + f"</div><b>{n}</b><p>{d}</p></div>" for n, s, d in pp) + "</div>"
fig("parrafo-posiciones", "Cinco lugares para la oración temática", '<span class="mu"></span> Oración temática &nbsp; <span class="mu g"></span> Oraciones de apoyo', c,
    "Esquema del autor a partir de la sección «Dónde ubicar la oración temática».",
    ".pan{grid-template-columns:repeat(auto-fit,minmax(135px,1fr))}.pr{display:grid;gap:5px;margin-bottom:10px}.pr i{height:7px;border-radius:4px;background:var(--linea)}.pr .o{background:var(--a);height:11px}.mu{display:inline-block;width:26px;height:10px;border-radius:4px;background:var(--a);vertical-align:-1px}.mu.g{background:var(--linea);height:7px;vertical-align:1px}")

# 12. Delphi: de muchas ideas a unas pocas prioridades
def nube(n, f):
    return '<div class="nb">' + "".join(f'<i style="{f(j)}"></i>' for j in range(n)) + "</div>"


c = ('<div class="pan de"><div class="p"><span class="num">1</span>' + nube(40, lambda j: "background:var(--a2)") + "<b>Proponer</b><p>Cada experto da unas diez ideas. Se listan y se agrupan las parecidas.</p></div>"
     '<div class="p"><span class="num">2</span>' + nube(40, lambda j: "background:var(--a)" if j < 16 else "background:var(--linea)") + "<b>Escoger</b><p>Cada uno elige los diez temas más importantes. Pasa cerca del 40 %.</p></div>"
     '<div class="p"><span class="num">3</span>' + nube(16, lambda j: f"background:var(--a);width:{max(6, 17 - j * .7):.0f}px;height:{max(6, 17 - j * .7):.0f}px") + "<b>Calificar</b><p>Cada tema recibe de 1 a 10 por importancia y, si se quiere, por urgencia.</p></div></div>"
     '<p class="s" style="margin:12px 0 0">Entre rondas, el panel ve los resultados del grupo, pero nunca quién dijo qué.</p>')
fig("delphi-rondas", "Delphi: tres rondas anónimas para pasar de muchas ideas a unas pocas prioridades", "Cada punto es un tema; el tamaño en la ronda 3 es su calificación", c,
    "Esquema ilustrativo (los puntos no son datos) del paso 3 de esta herramienta, para un panel de 12 a 16 personas.",
    ".nb{display:flex;flex-wrap:wrap;gap:5px;align-items:center;align-content:center;height:96px;margin:8px 0}.nb i{width:10px;height:10px;border-radius:50%}")

# 13. Riesgo: amenaza, exposición y vulnerabilidad
c = '<div class="esc" style="max-width:430px">' + svg(400, 300, "Tres círculos, amenaza, exposición y vulnerabilidad, que se cruzan en el riesgo", (
    '<circle cx="150" cy="110" r="95" fill="var(--b)" opacity=".38"/><circle cx="250" cy="110" r="95" fill="var(--a)" opacity=".38"/><circle cx="200" cy="195" r="95" fill="var(--c)" opacity=".38"/>'
    '<g font-size="17" font-weight="600" text-anchor="middle"><text x="112" y="82">Amenaza</text><text x="290" y="82">Exposición</text><text x="200" y="256">Vulnerabilidad</text><text x="200" y="146" font-size="21" font-weight="750">Riesgo</text></g>')) + "</div>"
c += ('<div class="pan" style="margin-top:12px"><div class="p"><b>Amenaza</b><p>El evento físico que puede causar daño. A veces se reduce (un talud, una cuenca); otras solo se vigila (un sismo).</p></div>'
      '<div class="p"><b>Exposición</b><p>Personas, bienes y servicios situados donde el evento puede ocurrir. Se reduce con ordenamiento territorial.</p></div>'
      '<div class="p"><b>Vulnerabilidad</b><p>La propensión a sufrir daño: física, social, económica. Se reduce con refuerzo, ingresos, educación y organización.</p></div></div>')
fig("riesgo-componentes", "Hay riesgo donde se cruzan la amenaza, la exposición y la vulnerabilidad", "Si falta una de las tres, no hay riesgo de desastre; reducir cualquiera lo disminuye", c,
    'Esquema conceptual del autor, sin escala. Las definiciones legales están en el artículo 4 de la <a href="https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=47141">Ley 1523 de 2012</a>.')

# 14. Alerta temprana: cuatro pilares
pil = [("Conocimiento del riesgo", "Datos y evaluaciones de amenazas y vulnerabilidad.", "UNDRR"), ("Observación y pronóstico", "Detección, monitoreo, análisis y pronóstico.", "OMM"),
       ("Difusión y comunicación", "Que el aviso llegue y se entienda.", "UIT"), ("Preparación y respuesta", "Que la gente sepa qué hacer y pueda hacerlo.", "IFRC")]
c = '<div class="cad">' + "".join(f'<div class="p"><span class="num">{k}</span><b>{a}</b><p>{b}</p><small>Lidera: {q}</small></div>' for k, (a, b, q) in enumerate(pil, 1)) + "</div>"
fig("sat-pilares", "Una alerta temprana solo sirve si funcionan sus cuatro partes", "Pilares de la iniciativa Alertas Tempranas para Todos y la organización que lidera cada uno", c + '<p class="s" style="margin:12px 0 0">Si un eslabón falla, el aviso no protege: un buen pronóstico que no llega, o que nadie sabe usar, no evita daños.</p>',
    'Fuente: <a href="https://earlywarningsforall.org/site/early-warnings-all">Early Warnings for All</a> (Naciones Unidas). La lectura como cadena es del autor.',
    ".cad{display:grid;grid-template-columns:repeat(4,1fr);gap:22px}.cad .p{position:relative}.cad .p:not(:last-child)::after{content:'→';position:absolute;right:-19px;top:42%;font-size:1.05rem;color:var(--tenue)}.cad small{display:block;margin-top:6px;font-weight:600}.cad .num{margin-bottom:6px}@media(max-width:640px){.cad{grid-template-columns:1fr}.cad .p:not(:last-child)::after{content:'↓';right:50%;top:auto;bottom:-22px}}")

# ------------------------------------------------------------------ fenómenos (esquemas sin escala; dibujo y pasos en escenas.py)
enl = lambda u, x: f'<a href="{u}">{x}</a>'
fig("tsunami-formacion", "Un tsunami crece justo cuando frena", "Del sismo submarino a la costa, paso a paso", escenas.tsunami,
    f'Esquema sin escala; altura exagerada. La velocidad se calcula con la profundidad del dibujo (√(g·h)). Fuentes: {enl("https://oceanservice.noaa.gov/facts/tsunami.html", "NOAA Ocean Service")}, {enl("https://noaa.gov/node/10981", "NOAA, datos sobre tsunamis")} (velocidad) y {enl("https://pubs.usgs.gov/circ/c1187/", "USGS, Circular 1187")}.', escenas.CSS)
fig("volcan-amenazas", "Un volcán no es una sola amenaza, y no todas llegan igual de lejos", "Seis procesos de un estratovolcán", escenas.volcan,
    f'Esquema sin escala. Los pasos pueden ocurrir por separado. Fuente: {enl("https://pubs.usgs.gov/fs/2018/3075/fs2018-3075.pdf", "USGS, Fact Sheet 2018-3075")}. Para cada volcán de Colombia, consulta los mapas de amenaza del SGC.', escenas.CSS)
fig("enso-fases", "El Niño y La Niña: el viento decide dónde queda el agua cálida", "Corte del Pacífico ecuatorial", escenas.enso,
    f'Esquema sin escala. El umbral es la anomalía de temperatura en la región Niño-3.4; debe persistir, o esperarse que persista, cinco trimestres móviles, con respuesta de la atmósfera. Fuentes: {enl("https://www.climate.gov/enso", "Climate.gov")}, {enl("https://www.climate.gov/news-features/blogs/enso/walker-circulation-ensos-atmospheric-buddy", "circulación de Walker")} y {enl("https://oceanservice.noaa.gov/facts/ninonina.html", "NOAA Ocean Service")}.', escenas.CSS)
cat = [("1", 119, 153), ("2", 154, 177), ("3", 178, 208), ("4", 209, 251), ("5", 252, None)]
px = lambda v: (v - 100) / 2
c = '<p class="s" style="margin:18px 0 6px"><b style="color:var(--tinta)">Escala Saffir-Simpson:</b> viento máximo sostenido (km/h)</p><div class="bar ss">'
for n, a, b in cat:
    c += f'<span>Categoría {n}{" (mayor)" if int(n) > 2 else ""}</span><div class="rg"><u style="left:{px(a):.1f}%;width:{(px(b) if b else 100) - px(a):.1f}%"></u><em style="{f"left:{px(b) + 1.5:.1f}%" if b and b < 230 else f"right:{101.5 - px(a):.1f}%"}">{f"{a}–{b}" if b else f"{a} o más"}</em></div>'
fig("huracan-partes", "La categoría mide el viento, no el agua", "Cómo funciona un ciclón tropical y cómo se clasifica", escenas.huracan + c + "</div>",
    f'Corte sin escala. La escala no considera la marea de tormenta, la lluvia ni los tornados. Fuentes: {enl("https://oceanservice.noaa.gov/facts/how-hurricanes-form.html", "NOAA Ocean Service")}, {enl("https://www.aoml.noaa.gov/hrd/tcfaq/A11.html", "NOAA AOML, el ojo")}, {enl("https://www.nhc.noaa.gov/aboutsshws.php", "NHC, escala Saffir-Simpson")} y {enl("https://www.nhc.noaa.gov/aboutgloss.shtml", "glosario del NHC")}.',
    escenas.CSS + ".rg{position:relative;height:22px;background:linear-gradient(var(--linea),var(--linea)) 0 50%/100% 1px no-repeat}.rg u{position:absolute;top:4px;height:14px;border-radius:4px;background:var(--a)}.rg em{position:absolute;top:1px;font-style:normal;font-size:.82rem;color:var(--tenue);background:var(--fondo);padding:0 3px;white-space:nowrap}")
fig("movimientos-masa-tipos", "«Deslizamiento» no es todo: seis formas en que falla una ladera", "En color, el material que se mueve", escenas.masas,
    f'Esquemas sin escala. Tipos según {enl("https://pubs.usgs.gov/fs/2004/3072/fs-2004-3072.html", "USGS, Fact Sheet 2004-3072")}; la reptación, un movimiento muy lento, es allí una clase de flujo.', escenas.CSS)
fig("erosion-balance", "La playa es un balance de arena: lo que se retiene en un lado falta en el otro", "Costa vista desde arriba", escenas.erosion,
    f'Esquema sin escala. Fuente: {enl("https://www.coastalwiki.org/wiki/Human_causes_of_coastal_erosion", "Coastal Wiki, causas humanas de la erosión costera")}. También influyen el nivel del mar y las tormentas.', escenas.CSS)

# ------------------------------------------------------------------ segunda tanda (2026-12-28)
# 21-23. Inundaciones, incendios y calor (escenas.py)
fig("inundaciones-tipos", "No todas las inundaciones llegan igual ni dan el mismo tiempo para reaccionar", "De la montaña al mar", escenas.inundacion,
    f'Esquema sin escala. Fuente: {enl("https://www.nssl.noaa.gov/education/svrwx101/floods/types/", "NOAA NSSL, tipos de inundación")}. La inundación urbana puede sumarse a cualquiera de las otras.', escenas.CSS)
fig("incendio-comportamiento", "Combustible, viento y pendiente deciden qué tan rápido avanza el fuego", "El mismo incendio en cinco condiciones", escenas.incendio,
    f'Esquema sin escala: la velocidad es ilustrativa, no una predicción. Fuente: {enl("https://www.nps.gov/articles/wildland-fire-behavior.htm", "National Park Service, comportamiento del fuego")}, que agrupa los factores en combustible, tiempo atmosférico y topografía.', escenas.CSS)
fig("calor-ciudad", "En una ola de calor, la ciudad sigue caliente cuando se va el sol", "Campo y ciudad, de día y de noche", escenas.calor,
    f'Esquema sin escala. Las diferencias de temperatura son de estudios en Estados Unidos, no de Colombia. Fuentes: {enl("https://www.epa.gov/heatislands/what-are-heat-islands", "EPA, islas de calor")} y {enl("https://www.who.int/news-room/fact-sheets/detail/climate-change-heat-and-health", "OMS, calor y salud")}.', escenas.CSS)

# 24. Manejo de desastres (Ley 1523)
c = ('<div class="mj"><div class="an"><div class="p"><span class="num">1</span><b>Preparación</b><p>Capacidades listas antes de necesitarlas: alerta, planes, entrenamiento, equipos. Incluye preparar también la recuperación.</p></div></div>'
     '<div class="ev"><span>Desastre</span></div><div class="de"><div class="p"><span class="num">2</span><b>Respuesta</b><p>Atender la emergencia: búsqueda y rescate, salud, albergue, alimentos, evaluación de daños, servicios.</p></div>'
     '<div class="p"><span class="num">3</span><b>Recuperación</b><p>Rehabilitar, reparar y reconstruir, sin volver a crear las condiciones de riesgo que había.</p></div></div></div><div class="vuelve">↺ lo aprendido y lo reconstruido cambian la preparación siguiente</div>')
fig("manejo-desastres-ciclo", "El manejo de desastres empieza antes del desastre", "Tres momentos; «la efectividad de la respuesta depende de la calidad de preparación» (Ley 1523 de 2012)", c,
    f'Síntesis del autor a partir del artículo 4 de la {enl("https://www.minambiente.gov.co/wp-content/uploads/2021/06/ley-1523-2012.pdf", "Ley 1523 de 2012")}. La flecha de retorno es una lectura del autor. Los momentos se traslapan en la práctica.',
    ".mj{display:grid;grid-template-columns:1fr 44px 2fr;gap:8px}.an,.de{display:grid;gap:8px}.de{grid-template-columns:1fr 1fr}.mj .num{margin-bottom:6px}.ev{background:var(--b);border-radius:8px;display:grid;place-items:center}.ev span{writing-mode:vertical-rl;transform:rotate(180deg);font-weight:700;color:#0b0b0b}"
    ".vuelve{margin-top:8px;text-align:center;font-size:.86rem;color:var(--tenue);border:1px solid var(--linea);border-top:0;border-radius:0 0 12px 12px;padding:5px}@media(max-width:560px){.mj{grid-template-columns:1fr}.ev{min-height:32px}.ev span{writing-mode:horizontal-tb;transform:none}.de{grid-template-columns:1fr}}")

# 25. Siete preguntas: a qué parte del tiempo mira cada una
t = leer("ciencia-tecnologia/prospectiva/futures-toolkit/siete-preguntas.md")
pre = re.findall(r"^\*\*(El viajero[^*]*|Un desenlace[^*]*|La situación[^*]*|Mirar[^*]*|El epitafio[^*]*)\*\*", t, re.M)
assert len(pre) == 7, pre
que = ["Qué querría saber de quien ya conoce el final.", "Cuáles serían las señales del éxito.", "Qué podría salir mal, afuera y adentro.", "Qué tendría que cambiar en la organización.",
       "Qué nos trajo hasta aquí y qué aprendimos.", "Qué hay que decidir ahora.", "Qué haría si no tuviera restricciones."]
c = '<div class="esc">' + svg(480, 200, "Línea de tiempo: el pasado a la izquierda, el presente en el centro y dos futuros que se abren a la derecha", (
    '<path d="M20 100H190" stroke="var(--tenue)" stroke-width="3" stroke-dasharray="6 5"/>' + fl("M190 100C270 100 320 38 440 34", "var(--a)", 4) + fl("M190 100C270 100 320 162 440 166", "var(--b)", 4)
    + '<circle cx="190" cy="100" r="30" fill="var(--fondo)" stroke="var(--tinta)" stroke-width="2"/><path d="M236 100H462" stroke="var(--linea)" stroke-width="2"/>'
    + m(5, 88, 100) + m(4, 190, 100) + m(6, 246, 100) + m(2, 352, 48) + m(3, 352, 152) + m(1, 446, 100) + m(7, 402, 100)
    + '<g font-size="15" font-weight="600" text-anchor="middle"><text x="70" y="136">Pasado</text><text x="190" y="152">Presente</text><text x="400" y="22">Si sale bien</text><text x="400" y="192">Si sale mal</text></g>')) + "</div>"
c += '<ol class="n">' + "".join(f'<li><span class="num">{k}</span><span><b>{e(p.strip(". "))}.</b> {q}</span></li>' for k, (p, q) in enumerate(zip(pre, que), 1)) + "</ol>"
fig("siete-preguntas-tiempo", "Siete preguntas para recorrer el futuro, el pasado y el presente", "Se empieza por el final y se termina sin restricciones", c,
    "Esquema del autor a partir de las preguntas de esta herramienta. Los números siguen el orden de la entrevista; el lugar de cada uno en la línea es una lectura del autor.")

# 26. Visión: primero el destino, después la ruta
t = leer("ciencia-tecnologia/prospectiva/futures-toolkit/vision.md")
mi = [int(x) for x in re.findall(r"^\(Tiempo estimado para completar este ejercicio: (\d+) minutos\)", t, re.M)]
assert len(mi) == 4, mi
nom = ["Introducción", "Describir el éxito", "Acordar el presente y los pasos", "Presentar la visión"]
c = '<div class="esc">' + svg(480, 190, "La visión se fija primero en el futuro; después se vuelve al presente y se trazan los pasos", (
    '<g fill="var(--n)"><path d="M20 150h84v24h-84z"/><path d="M112 130h84v44h-84z"/><path d="M204 110h84v64h-84z"/><path d="M296 90h84v84h-84z"/></g><path d="M388 62h80v112h-80z" fill="var(--a)"/>'
    + fl("M70 136C130 20 300 0 404 46", "var(--a)", 3) + fl("M62 144L108 124L200 104L292 84L380 66", "var(--b)", 3)
    + '<g font-size="15" font-weight="600" text-anchor="middle"><text x="62" y="167">Hoy</text><text x="428" y="124" style="fill:#fff">Visión</text></g>' + m(2, 214, 26) + m(3, 246, 94))) + "</div>"
c += '<div class="mt">' + "".join(f'<div style="flex:{x}"><i>{x} min</i></div>' for x in mi) + '</div><ol class="n">' + "".join(f'<li><span class="num">{k}</span><span><b>{n}.</b> {x} minutos.</span></li>' for k, (n, x) in enumerate(zip(nom, mi), 1)) + "</ol>"
fig("vision-ruta", "Primero se acuerda el destino; después, los pasos para llegar", f"Un taller de visión en cuatro pasos: {sum(mi)} minutos en total", c,
    "Esquema del autor a partir de los pasos de esta herramienta. La barra muestra la duración que sugiere para cada uno.",
    ":root{--n:#d9dde1}body.oscuro{--n:#465056}.mt{display:flex;gap:2px;margin-top:12px}.mt div{background:var(--a2);border-radius:4px;padding:4px 8px;font-size:.82rem}.mt i{font-style:normal;color:var(--tinta);white-space:nowrap}")

# 27. Competencias de proyectos: en qué momento pesa más cada una
t = leer("gestion-proyectos/skills-proyectos.md")
com = {k: v for k, v in re.findall(r"^## (.+?) \((.+?)\)$", t, re.M)}
fas = ["Formular", "Financiar", "Ejecutar", "Rendir cuentas"]
uso = {"Marco lógico": "1000", "Desarrollo de propuestas": "1100", "Inteligencia de alianzas públicas": "1100", "Movilización de recursos": "0100", "Gestión de relaciones": "0110",
       "Gestión de cronogramas": "1010", "Trabajo colaborativo": "0010", "Fortalecimiento de capacidades": "0010", "Colaboración en incidencia": "0010", "Aseguramiento de calidad": "0011",
       "Cumplimiento normativo": "0011", "Gestión basada en resultados": "1011", "Contenido estratégico": "0011", "Intercambio de conocimiento": "0011", "Reporte a donantes": "0001"}
assert set(uso) == set(com), set(uso) ^ set(com)
c = '<div class="car"><b></b>' + "".join(f"<b>{x}</b>" for x in fas)
for n, q in uso.items():
    c += f"<span>{e(n)}</span>" + "".join(f'<i class="{"on" if x == "1" else ""}" title="{fas[j]}{": pesa más" if x == "1" else ""}"></i>' for j, x in enumerate(q))
fig("skills-proyecto-fases", "Quince competencias, cuatro momentos del proyecto", "En qué fase pesa más cada una", c + "</div>",
    "Propuesta del autor, a partir de las definiciones de este artículo; no es una clasificación del PMI ni de otro organismo. Casi todas se usan algo en todas las fases.",
    ".car{display:grid;grid-template-columns:minmax(140px,2fr) repeat(4,1fr);align-items:stretch;font-size:.88rem}.car>*{border-bottom:1px solid var(--linea);padding:6px 2px}.car b{font-size:.76rem;color:var(--tenue);text-align:center;align-self:end;hyphens:auto}.car>span{line-height:1.25;align-self:stretch}.car i{display:grid;place-items:center}.car i.on::after{content:'';width:15px;height:15px;border-radius:50%;background:var(--a)}@media(max-width:480px){.car{font-size:.82rem}.car b{font-size:.68rem}}")

if __name__ == "__main__":
    assert len(FIG) == 27, len(FIG)
    for s, h in FIG.items():
        (SALIDA / f"{s}.html").write_text(h, encoding="utf-8")
    # Visor externo muy lento: como bloque se monta después de cargar la página y no frena las demás figuras.
    (SALIDA / "huracanes-visor-satelital.html").write_text(
        '<iframe loading="lazy" src="https://re.ssec.wisc.edu/s/t3kpJ5" title="Visor satelital RealEarth (SSEC, Universidad de Wisconsin)" '
        'style="width:100%;height:700px;border:2px solid #333;border-radius:8px;box-sizing:border-box;display:block" allowfullscreen></iframe>', encoding="utf-8")
    print(len(FIG), "figuras")
