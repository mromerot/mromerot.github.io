#!/usr/bin/env python3
"""Figuras de «Pensamiento sistémico aplicado» (ia/pensamiento-sistemico-aplicado.md).

Redibuja en SVG, con rótulos en español, los 17 diagramas del documento «How to Use Systems Thinking to
Win at Life» (BookNote, 2026). Los SVG llevan fondo propio para leerse igual en el tema claro y en el oscuro.

Uso:  python3 ia/data/pensamiento-sistemico-aplicado/figuras.py
Escribe ia/imagenes/psa-*.svg. No edites los SVG a mano: cambia este archivo y vuelve a correrlo.
"""
from math import cos, exp, pi, radians, sin
from pathlib import Path
from xml.sax.saxutils import escape

RAIZ = Path(__file__).resolve().parents[3]
SALIDA = RAIZ / "ia" / "imagenes"

FONDO, TINTA, ROJO, TENUE = "#FBFAF7", "#272926", "#B0392B", "#61625D"
SERIF = "Georgia, 'Times New Roman', serif"

DEFS = f"""<defs>
<marker id="f" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{TINTA}"/></marker>
<marker id="fr" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{ROJO}"/></marker>
<pattern id="rayas" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="4" y1="0" x2="4" y2="8" stroke="{ROJO}" stroke-width="1"/></pattern>
<pattern id="rayas-t" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="4" y1="0" x2="4" y2="8" stroke="{TINTA}" stroke-width=".9"/></pattern>
<pattern id="cuadros" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M3.5,0 V7 M0,3.5 H7" stroke="{ROJO}" stroke-width=".9"/></pattern>
</defs>"""


def t(x, y, s, tam=18, anc="middle", cursiva=True, color=TINTA, fondo=False):
    """Texto; con fondo=True pone detrás un recuadro del color del fondo (rótulos sobre tramas)."""
    est = ' font-style="italic"' if cursiva else ""
    caja = ""
    if fondo:
        w = len(s) * tam * 0.5 + 14
        x0 = {"middle": x - w / 2, "start": x - 7, "end": x - w + 7}[anc]
        caja = f'<rect x="{x0:.1f}" y="{y - tam * 0.95:.1f}" width="{w:.1f}" height="{tam * 1.35:.1f}" fill="{FONDO}"/>'
    return f'{caja}<text x="{x:.1f}" y="{y:.1f}" font-size="{tam}" text-anchor="{anc}" fill="{color}"{est}>{escape(s)}</text>'


def linea(x1, y1, x2, y2, color=TINTA, ancho=2.5, guiones=None, flecha=None, extra=""):
    g = f' stroke-dasharray="{guiones}"' if guiones else ""
    m = f' marker-end="url(#{flecha})"' if flecha else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{ancho}"{g}{m}{extra}/>'


def trazo(d, color=TINTA, ancho=2.5, relleno="none", guiones=None, flecha=None, extra=""):
    g = f' stroke-dasharray="{guiones}"' if guiones else ""
    m = f' marker-end="url(#{flecha})"' if flecha else ""
    return f'<path d="{d}" fill="{relleno}" stroke="{color}" stroke-width="{ancho}" stroke-linejoin="round"{g}{m}{extra}/>'


def poligono(puntos, relleno="none", color=TINTA, ancho=2.5, guiones=None):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in puntos)
    g = f' stroke-dasharray="{guiones}"' if guiones else ""
    return f'<polygon points="{p}" fill="{relleno}" stroke="{color}" stroke-width="{ancho}" stroke-linejoin="round"{g}/>'


def curva(f, x0, x1, n=120):
    """Polilínea «M x,y L …» de y = f(x)."""
    pts = [(x0 + (x1 - x0) * i / n, f(x0 + (x1 - x0) * i / n)) for i in range(n + 1)]
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)


def ejes(x0, y0, x1, y1, rotulo_x=None):
    """Eje vertical de (x0, y1) a (x0, y0) y horizontal de (x0, y0) a (x1, y0)."""
    s = trazo(f"M{x0},{y1} L{x0},{y0} L{x1},{y0}", ancho=2.5)
    if rotulo_x:
        s += t(x1, y0 + 26, rotulo_x, tam=17, anc="end")
    return s


def svg(ancho, alto, titulo, cuerpo):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ancho} {alto}" width="{ancho}" height="{alto}" '
            f'role="img" aria-labelledby="titulo" font-family="{SERIF}">\n<title id="titulo">{escape(titulo)}</title>\n'
            f'{DEFS}\n<rect width="{ancho}" height="{alto}" rx="14" fill="{FONDO}"/>\n' + "\n".join(cuerpo) + "\n</svg>\n")


# ---------------------------------------------------------------- figuras

def iceberg():
    c = [linea(60, 140, 252, 140, ancho=2), linea(348, 140, 540, 140, ancho=2),
         linea(95, 156, 145, 156, ancho=1.5), linea(118, 170, 150, 170, ancho=1.5),
         linea(455, 156, 505, 156, ancho=1.5), linea(450, 170, 482, 170, ancho=1.5),
         poligono([(300, 30), (281, 70), (252, 140), (348, 140), (322, 84)], relleno=FONDO),
         linea(316, 74, 382, 60, ancho=1.5), t(390, 66, "Evento", tam=20, anc="start"),
         poligono([(252, 140), (348, 140), (432, 190), (448, 245), (150, 245), (168, 190)], relleno="url(#rayas)"),
         poligono([(150, 245), (448, 245), (462, 300), (395, 352), (300, 366), (205, 345), (162, 300)], relleno="url(#cuadros)"),
         t(300, 201, "Patrón", tam=20, fondo=True), t(300, 306, "Estructura", tam=20, fondo=True)]
    return svg(600, 385, "Iceberg: el evento asoma sobre el agua; debajo están el patrón y, más abajo, la estructura", c)


def sistema():
    c = [linea(95, 250, 245, 250, ancho=2)]
    for i in range(5):                       # montón: filas de 1 a 5 granos
        y = 237 - (4 - i) * 22.5
        for j in range(i + 1):
            c.append(f'<circle cx="{170 + (j - i / 2) * 26:.1f}" cy="{y:.1f}" r="13" fill="{FONDO}" stroke="{TINTA}" stroke-width="2"/>')
    cx, cy, r = 420, 195, 70
    nodos = [(cx + r * cos(radians(-90 + 72 * k)), cy + r * sin(radians(-90 + 72 * k))) for k in range(5)]
    for k in range(5):
        c.append(linea(*nodos[k], *nodos[(k + 1) % 5], color=ROJO, ancho=2))
        c.append(linea(cx, cy, *nodos[k], color=ROJO, ancho=2))
    for x, y in nodos + [(cx, cy)]:
        c.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="{FONDO}" stroke="{TINTA}" stroke-width="2"/>')
    c += [linea(cx, cy - r - 15, cx, 72, ancho=2, flecha="f"), t(cx, 58, "Propósito", tam=18),
          t(170, 288, "Un montón"), t(cx, 300, "Un sistema")]
    return svg(600, 330, "Un montón de granos sin relaciones frente a un sistema de partes conectadas que apuntan a un propósito", c)


def banera():
    cuerpo = "M145,168 C145,252 165,292 222,296 L378,296 C435,292 455,252 455,168"
    c = [f'<clipPath id="tina"><path d="{cuerpo} Z"/></clipPath>',
         '<g clip-path="url(#tina)">' + "".join(linea(130, y, 470, y, color=ROJO, ancho=1) for y in range(214, 300, 9)) + "</g>",
         trazo(curva(lambda x: 206 + 4 * sin((x - 148) / 12), 148, 452), ancho=2),
         t(300, 263, "Stock", tam=21, fondo=True),
         trazo(cuerpo, ancho=3),
         f'<rect x="130" y="150" width="340" height="18" rx="9" fill="{FONDO}" stroke="{TINTA}" stroke-width="3"/>',
         trazo("M187,150 L187,82 Q187,56 211,56 Q235,56 235,82 L235,96", ancho=6),
         linea(162, 112, 187, 112, ancho=4), f'<circle cx="158" cy="112" r="7" fill="{TINTA}"/>',
         linea(235, 104, 235, 196, color=ROJO, guiones="7 6", flecha="fr"), t(250, 138, "Flujo de entrada", anc="start"),
         trazo("M205,294 Q200,316 182,318", ancho=3), f'<circle cx="176" cy="318" r="6" fill="{FONDO}" stroke="{TINTA}" stroke-width="2.5"/>',
         trazo("M395,294 Q400,316 418,318", ancho=3), f'<circle cx="424" cy="318" r="6" fill="{FONDO}" stroke="{TINTA}" stroke-width="2.5"/>',
         linea(289, 296, 289, 314, ancho=3), linea(311, 296, 311, 314, ancho=3),
         linea(300, 304, 300, 352, color=ROJO, guiones="6 5", flecha="fr"), t(316, 346, "Flujo de salida", anc="start")]
    return svg(600, 370, "Bañera: el grifo es el flujo de entrada, el agua acumulada es el stock y el desagüe es el flujo de salida", c)


def refuerzo():
    cx, cy, r, ro = 300, 165, 100, 132

    def p(a, rad=r):
        return cx + rad * cos(radians(a)), cy + rad * sin(radians(a))

    c = []
    for a1, a2 in ((-62, 4), (58, 122), (176, 242)):
        (x1, y1), (x2, y2) = p(a1), p(a2)
        c.append(trazo(f"M{x1:.1f},{y1:.1f} A{r},{r} 0 0 1 {x2:.1f},{y2:.1f}", color=ROJO, flecha="fr"))
    for a, s in ((-90, "Ahorro"), (30, "Intereses"), (150, "Suma mayor")):
        x, y = p(a, ro)
        c.append(t(x, y + 7, s, tam=20))
    c.append(t(cx, cy + 6, "se repite", tam=16, color=TENUE))
    return svg(600, 320, "Bucle de refuerzo: el ahorro genera intereses, que forman una suma mayor, que genera más intereses", c)


def equilibrio():
    c = [ejes(110, 275, 540, 40, "Tiempo"),
         linea(110, 165, 540, 165, color=ROJO, ancho=2, guiones="8 6"), t(100, 171, "20 °C", tam=16, anc="end", cursiva=False),
         trazo(curva(lambda x: 165 + 58 * sin(2 * pi * (x - 110) / 170), 110, 528), ancho=3),
         t(238, 92, "Calefacción apagada"), t(322, 258, "Calefacción encendida")]
    return svg(600, 320, "Termostato: la temperatura oscila alrededor de 20 °C porque la calefacción se apaga arriba y se enciende abajo", c)


def retardo():
    c = [ejes(110, 262, 520, 40, "Tiempo"),
         trazo("M110,218 L192,218 L192,92 L512,92", ancho=3), t(270, 78, "Llave girada", anc="middle"),
         trazo("M110,236 L322,236 C364,236 352,104 414,104 L512,104", ancho=2.5, guiones="8 6"),
         linea(322, 236, 322, 186, ancho=1.2, guiones="2 4"),
         f'<line x1="198" y1="192" x2="316" y2="192" stroke="{ROJO}" stroke-width="2" marker-start="url(#fr)" marker-end="url(#fr)"/>',
         t(257, 180, "Retardo"), t(424, 140, "El agua se calienta", tam=17, anc="start")]
    return svg(600, 310, "Retardo: la llave se gira de inmediato, pero el agua tarda en calentarse", c)


def limites():
    c = [ejes(110, 272, 530, 40, "Tiempo"),
         linea(110, 92, 530, 92, color=ROJO, ancho=2, guiones="8 6"), t(120, 80, "Límite", anc="start"),
         trazo(curva(lambda x: 268 - 168 / (1 + exp(-(x - 300) / 34)), 112, 520), ancho=3),
         t(395, 226, "Crecimiento"), t(470, 138, "Se detiene")]
    return svg(600, 320, "Límites del crecimiento: la curva sube y se aplana al acercarse a un límite", c)


def cuello():
    c = [linea(110, 272, 490, 272, ancho=2.5), t(110, 44, "Platos por hora", tam=16, anc="start", color=TENUE)]
    for k, v in enumerate((40, 40, 15, 40, 40)):
        x, h = 130 + 70 * k, v * 4
        relleno = "url(#rayas)" if v == 15 else FONDO
        c.append(f'<rect x="{x}" y="{272 - h}" width="50" height="{h}" fill="{relleno}" stroke="{TINTA}" stroke-width="2.5"/>')
        c.append(t(x + 25, 272 - h - 10, str(v), tam=17, cursiva=False))
    c += [linea(110, 212, 490, 212, ancho=1.3, guiones="6 5"), t(295, 298, "Parrilla")]
    return svg(600, 320, "Cuello de botella: cuatro pasos procesan 40 platos por hora y la parrilla solo 15", c)


def palanca():
    c = [linea(120, 252, 500, 252, ancho=2),
         poligono([(400, 207), (378, 252), (422, 252)], relleno=FONDO),
         linea(150, 228, 470, 203, ancho=8),
         f'<g transform="rotate(-4.5 457 176)"><rect x="436" y="155" width="42" height="42" fill="url(#rayas)" stroke="{TINTA}" stroke-width="2.5"/></g>',
         linea(162, 138, 162, 214, ancho=2, flecha="f"), t(176, 160, "Empujón pequeño", anc="start"),
         t(457, 136, "Resultado grande")]
    return svg(600, 290, "Palanca: un empujón pequeño en un extremo levanta un resultado grande en el otro", c)


def metas():
    c = [ejes(110, 276, 530, 40),
         linea(110, 82, 530, 82, color=ROJO, ancho=2, guiones="8 6"), t(120, 70, "La misma meta", anc="start"),
         linea(110, 232, 505, 90, ancho=3), t(122, 150, "Rutina cambiada", anc="start"),
         linea(110, 232, 505, 222, ancho=2.5, guiones="9 7"), t(515, 256, "Rutina sin cambios", anc="end")]
    return svg(600, 300, "Metas y sistemas: con la misma meta, solo la rutina cambiada se acerca a ella", c)


def pasos():
    c = [f'<circle cx="120" cy="80" r="9" fill="{TINTA}"/>', linea(134, 80, 204, 80, ancho=2.5, flecha="f"),
         f'<rect x="212" y="58" width="44" height="44" fill="url(#rayas)" stroke="{TINTA}" stroke-width="2.5"/>',
         t(274, 87, "Un paso: hecho", anc="start"),
         f'<circle cx="120" cy="172" r="9" fill="{TINTA}"/>']
    for k in range(6):
        x = 134 + 47 * k
        c.append(linea(x, 172, x + 36, 172, ancho=2.5, flecha="f"))
    c += [f'<rect x="420" y="150" width="44" height="44" fill="none" stroke="{TINTA}" stroke-width="2.5" stroke-dasharray="6 5"/>',
          t(292, 232, "Seis pasos: omitido")]
    return svg(600, 260, "Lo que exige un paso se hace; lo que exige seis pasos se omite", c)


def soluciones():
    c = [ejes(110, 272, 530, 40, "Meses")]
    for k in range(5):
        x0, h = 116 + 80 * k, 45 + 35 * k
        c.append(trazo(f"M{x0},272 L{x0 + 70},{272 - h} L{x0 + 70},272 Z", relleno="url(#rayas)"))
    c += [linea(150, 242, 526, 74, ancho=1.5, guiones="6 5"), t(124, 66, "El faltante crece", anc="start")]
    return svg(600, 320, "Soluciones que fallan: cada mes el faltante es mayor y la solución rápida se usa en cantidades mayores", c)


def holgura():
    c = [f'<rect x="170" y="110" width="90" height="180" fill="url(#rayas-t)" stroke="{TINTA}" stroke-width="2.5"/>',
         f'<rect x="170" y="66" width="90" height="44" fill="url(#cuadros)" stroke="{ROJO}" stroke-width="2" stroke-dasharray="5 4"/>',
         t(215, 94, "Sorpresa", tam=16, fondo=True),
         f'<rect x="340" y="150" width="90" height="140" fill="url(#rayas-t)" stroke="{TINTA}" stroke-width="2.5"/>',
         f'<rect x="340" y="110" width="90" height="40" fill="url(#cuadros)" stroke="{TINTA}" stroke-width="2.5"/>',
         t(215, 320, "Sin holgura"), t(385, 320, "Con holgura")]
    return svg(600, 345, "Holgura: sin capacidad de reserva la sorpresa desborda; con holgura cabe dentro", c)


def caso_tom():
    c = [ejes(140, 280, 530, 40),
         t(130, 240, "US$ 3000", tam=16, anc="end", cursiva=False), t(130, 100, "US$ 3600", tam=16, anc="end", cursiva=False),
         trazo("M140,235 L255,235 L255,95 L522,95", ancho=3), t(272, 80, "Ingreso", anc="start"),
         trazo("M140,240 L255,240 C322,240 342,100 424,100 L522,100", color=ROJO, ancho=2.5, guiones="8 6"),
         t(470, 170, "Gasto"),
         linea(255, 280, 255, 289, ancho=2), linea(522, 280, 522, 289, ancho=2),
         t(255, 310, "Aumento", tam=17), t(522, 310, "Un año después", tam=17, anc="end")]
    return svg(600, 330, "Caso de Tom: el ingreso sube de 3000 a 3600 dólares y, en un año, el gasto sube hasta igualarlo", c)


def caso_anna():
    c = [linea(240, 40, 240, 262, ancho=2.5)]
    for k, (paso, dur) in enumerate((("Encargo", "un día"), ("Diseño", "un día"), ("Aprobación", "una semana"),
                                     ("Archivos finales", "un día"))):
        y = 52 + 52 * k
        c.append(t(226, y + 23, paso, anc="end"))
        if dur == "una semana":
            c.append(f'<rect x="240" y="{y}" width="250" height="34" fill="url(#rayas)" stroke="{TINTA}" stroke-width="2.5"/>')
            c.append(t(365, y + 23, dur, tam=17, fondo=True))
        else:
            c.append(f'<rect x="240" y="{y}" width="34" height="34" fill="{FONDO}" stroke="{TINTA}" stroke-width="2.5"/>')
            c.append(t(288, y + 23, dur, tam=17, anc="start"))
    return svg(600, 300, "Caso de Anna: encargo, diseño y archivos finales toman un día cada uno; la aprobación, una semana", c)


def mapa():
    cx, cy, r = 265, 185, 62

    def borde(a):
        return cx + r * cos(radians(a)), cy + r * sin(radians(a))

    c = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{FONDO}" stroke="{TINTA}" stroke-width="3"/>', t(cx, cy + 7, "Ahorro", tam=21)]
    for x0, y0, a in ((128, 108, 214), (140, 262, 146)):
        c.append(linea(x0, y0, *borde(a), ancho=2, flecha="f"))
    for a, (x1, y1) in ((-40, (405, 86)), (0, (405, 185)), (40, (405, 282))):
        c.append(linea(*borde(a), x1, y1, ancho=2, flecha="f"))
    c += [t(98, 98, "Salario", tam=19), t(98, 290, "Trabajo extra", tam=19),
          t(415, 86, "Arriendo", tam=19, anc="start"), t(415, 191, "Comer fuera", tam=19, anc="start"),
          t(415, 292, "Deuda de tarjeta", tam=19, anc="start"),
          trazo("M410,312 Q340,372 271,256", color=ROJO, ancho=2.2, guiones="7 6", flecha="fr"),
          t(392, 362, "un bucle", tam=18)]
    return svg(600, 385, "Mapa de una página: salario y trabajo extra alimentan el ahorro; arriendo, comer fuera y la deuda de tarjeta lo reducen, y la deuda vuelve sobre el ahorro en un bucle", c)


def escalera():
    p = [(116, 272), (116, 236), (212, 236), (212, 192), (308, 192), (308, 148), (404, 148), (404, 100), (500, 100), (500, 272)]
    c = [poligono(p, relleno="url(#rayas)"),
         t(164, 226, "Cantidades", tam=17), t(260, 182, "Hábitos", tam=17),
         t(356, 138, "Reglas", tam=17), t(452, 90, "El propósito", tam=17)]
    return svg(600, 300, "Escalera de cuatro niveles de cambio, del más débil al más fuerte: cantidades, hábitos, reglas y el propósito", c)


FIGURAS = {
    "psa-01-iceberg": iceberg, "psa-02-sistema": sistema, "psa-03-banera": banera, "psa-04-refuerzo": refuerzo,
    "psa-05-equilibrio": equilibrio, "psa-06-retardo": retardo, "psa-07-limites": limites, "psa-08-cuello": cuello,
    "psa-09-palanca": palanca, "psa-10-metas": metas, "psa-11-pasos": pasos, "psa-12-soluciones": soluciones,
    "psa-13-holgura": holgura, "psa-14-tom": caso_tom, "psa-15-anna": caso_anna, "psa-16-mapa": mapa,
    "psa-17-escalera": escalera,
}

if __name__ == "__main__":
    SALIDA.mkdir(parents=True, exist_ok=True)
    for nombre, f in FIGURAS.items():
        (SALIDA / f"{nombre}.svg").write_text(f(), encoding="utf-8")
    print(f"{len(FIGURAS)} figuras en {SALIDA.relative_to(RAIZ)}/")
