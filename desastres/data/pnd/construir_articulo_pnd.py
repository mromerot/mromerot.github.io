"""Actualiza las partes generadas de desastres/politica-publica/plan-nacional-desarrollo.md (portal).

Uso: python3 desastres/data/pnd/construir_articulo_pnd.py [--comprobar]
El artículo se edita a mano en el portal; este script solo reescribe, desde pnd_estructura.json, lo que está
entre las marcas <!-- auto:pnd-ejes -->, <!-- auto:pnd-tabla-desastres --> y <!-- auto:pnd-tabla-ctei -->
(cada una cerrada con <!-- /auto:… -->): la sección de los siete ejes y las dos tablas de menciones. Comprueba que
las cifras escritas a mano coincidan con las calculadas. Con --comprobar no escribe y sale con 1 si algo cambiaría.
(Hasta el 2026-12-11 armaba el .qmd de MR-Web a partir de cuerpo_pnd.qmd.txt, que queda como referencia.)
"""
import json, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
sys.path.insert(0, str(AQUI))
from textos_pnd import EJES, TEMAS

N = json.load(open(AQUI / 'pnd_estructura.json', encoding='utf-8'))
ULTIMA = 496
def nodo(i): return next(n for n in N if n['id'] == i)
def hijos(i, nivel): return [n for n in N if n['nivel'] == nivel and n['id'] and n['id'].rsplit('.', 1)[0] == i]
def desc(e): return [n for n in N if n['id'] and n['id'].split('.')[0] == e]
def pags(e):
    return nodo(e)['pagina'], (nodo(str(int(e) + 1))['pagina'] - 1 if e != '7' else ULTIMA)

INTRO = {
 '1': 'El eje sitúa a los territorios como protagonistas del desarrollo. Agrupa el país en 13 Regiones Milagro, alrededor de las cuales se estructuran megaproyectos y proyectos de alto impacto, y fortalece las capacidades, la información y la coordinación de los gobiernos territoriales.',
 '2': 'Conecta la educación, la formación para el trabajo y el talento científico con el desarrollo social y productivo. Aquí la ciencia, la tecnología y la innovación aparecen como formación de talento (tema 2.3).',
 '3': 'Agrupa seguridad y defensa, justicia, democracia, víctimas y política exterior, bajo la idea de que la seguridad es la base para proteger los derechos y hacer efectivo el orden constitucional.',
 '4': 'Es el eje con más estrategias. Reúne salud y alimentación, pobreza y protección social, cuidado, cultura y deporte, vivienda y servicios públicos, y pueblos étnicos.',
 '5': '«No hay Patria Milagro sin una economía milagro. Y para eso, la misión es crecer». Busca el crecimiento con inversión privada, transformación productiva (donde está la estrategia central de I+D+i, la 5.2.1), comercio exterior y gestión del agua y la biodiversidad.',
 '6': 'Reorganiza el Estado alrededor de cuatro relaciones: con el ciudadano, con el sector productivo, consigo mismo y con las finanzas públicas.',
 '7': 'Responde al sismo del 10 de agosto de 2026 y a los riesgos de desastres del país. Los temas 7.1 a 7.3 atienden la reconstrucción de los municipios afectados y el 7.4, la prevención y la adaptación en todo el territorio. Su análisis a fondo está en la [última sección](#el-eje-7-frente-a-la-gestion-del-riesgo-y-la-ctei).',
}

ejes = [n for n in N if n['nivel'] == 'eje']
out = []
for e in ejes:
    i = e['id']; ini, fin = pags(i); temas = hijos(i, 'tema')
    est = [n for n in desc(i) if n['nivel'] == 'estrategia']
    out += [f"(eje-{i})=", f"### {i}. {EJES[i][0]}", "", INTRO[i], "",
            f"*Páginas {ini} a {fin} · {len(temas)} temas · {len(est)} estrategias.*", "",
            f'<div class="rv-lugar rv-src-pnd-rv-eje-{i}">Resumen visual del eje {i}: {EJES[i][0]}</div>', ""]
    for t in temas:
        es = hijos(t['id'], 'estrategia')
        out += [f"(tema-{t['id'].replace('.', '-')})=", f"#### {t['id']} {t['titulo']}", "",
                f"**Objetivo.** {TEMAS[t['id']]} *(p. {t['pagina']})*", "",
                "| Estrategia | Páginas | Iniciativas con nombre propio (detección automática) |", "|---|---|---|"]
        for x in es:
            ini_ = '; '.join(x['iniciativas']) if x['iniciativas'] else '—'
            out.append(f"| {x['id']} {x['titulo']} | {x['pagina']}-{x['pagina_fin']} | {ini_} |")
        out.append("")
EJES_MD = "\n".join(out)

def tabla(campo, titulo):
    filas = ["| Eje | Menciones | % del total | Estrategias con al menos una |", "|---|---|---|---|"]
    tot = sum(n[campo] for n in N)
    for e in ejes:
        d = desc(e['id']); m = sum(n[campo] for n in d); es = [n for n in d if n['nivel'] == 'estrategia']
        filas.append(f"| {e['id']}. {EJES[e['id']][0]} | {m} | {100 * m / tot:.0f} % | {sum(1 for n in es if n[campo])} de {len(es)} |")
    intro = sum(n[campo] for n in N if n['nivel'] == 'introduccion')
    filas.append(f"| Capítulos de visión | {intro} | {100 * intro / tot:.0f} % | — |")
    filas.append(f"| **Total** | **{tot}** | 100 % | **{sum(1 for n in N if n['nivel'] == 'estrategia' and n[campo])} de {sum(1 for n in N if n['nivel'] == 'estrategia')}** |")
    return f"```{{table}} {titulo}\n\n" + "\n".join(filas) + "\n```"

# Cifras escritas a mano en el cuerpo
G = sum(n['menciones_desastres'] for n in N); G7 = sum(n['menciones_desastres'] for n in desc('7'))
fuera = [n for n in N if n['nivel'] == 'estrategia' and not n['id'].startswith('7')]
assert (G, G7, round(100 * G7 / G), sum(1 for n in fuera if n['menciones_desastres']), len(fuera)) == (280, 227, 81, 10, 112), (G, G7)
CT = sum(n['menciones_ctei'] for n in N)
assert (CT, sum(1 for n in N if n['nivel'] == 'estrategia' and n['menciones_ctei'])) == (540, 65), CT
assert sum(len(n['iniciativas']) for n in N) == 367
assert len([n for n in desc('4') if n['nivel'] == 'estrategia']) == max(len([n for n in desc(e['id']) if n['nivel'] == 'estrategia']) for e in ejes)

ARTICULO = RAIZ / 'desastres/politica-publica/plan-nacional-desarrollo.md'
PARTES = {'pnd-ejes': EJES_MD.rstrip('\n'),
          'pnd-tabla-desastres': tabla('menciones_desastres', 'Menciones de términos de desastres por eje (criterio estricto). La bibliografía de cada eje no se cuenta.'),
          'pnd-tabla-ctei': tabla('menciones_ctei', 'Menciones de ciencia, CTeI, I+D, Minciencias, investigación e innovación por eje. La bibliografía no se cuenta.')}
md = viejo = ARTICULO.read_text(encoding='utf-8')
for k, v in PARTES.items():
    a, b = f'<!-- auto:{k} -->\n', f'\n<!-- /auto:{k} -->'
    assert md.count(a) == 1 and md.count(b) == 1, k
    i, j = md.index(a) + len(a), md.index(b)
    md = md[:i] + v + md[j:]
if '--comprobar' in sys.argv:
    print('sin cambios' if md == viejo else 'el artículo cambiaría'); sys.exit(0 if md == viejo else 1)
ARTICULO.write_text(md, encoding='utf-8')
print('ok' if md == viejo else 'actualizado', ARTICULO.relative_to(RAIZ))
