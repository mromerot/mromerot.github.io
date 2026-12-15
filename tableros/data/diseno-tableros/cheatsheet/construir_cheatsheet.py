"""Hoja de referencia rápida (cheat sheet) del artículo «Diseño de tableros» del Sistema de conocimiento.

Una sola fuente para el HTML y el PDF. Uso, desde la raíz del portal:
    python3 tableros/data/diseno-tableros/cheatsheet/construir_cheatsheet.py [salida.html]
Produce el fragmento HTML (lo registra datos/generadores.yml como bloques-html/tableros-diseno-tableros-1.html),
la fuente Typst junto a este archivo y tableros/diseno-tableros-cheatsheet.pdf.
El código de los bloques sale del laboratorio tableros/_diseno-tableros-ova.html, probado el 14 de diciembre de 2026.
No edites a mano los archivos generados: cambia BLOQUES y vuelve a construir.
"""
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[4]                     # raíz del portal
sys.path.insert(0, str(RAIZ / 'scripts/resumen_visual'))
import kn_cs

FECHA = '14 de diciembre de 2026'
URL_ART = 'mromerot.github.io/tableros/diseno-tableros'

BLOQUES = [
 ('Los siete pasos (proceso de Bach et al.)', '#0279b0', [
  ('check', '0. Contexto: quién lo usa, dónde, qué tareas y qué decisiones (3 a 5 preguntas)\n1. Datos e información: indicadores con fuente, frecuencia y umbral\n2. Estructura: una página o varias (jerárquica, paralela, semántica)\n3. Representación visual: una función clara por widget\n4. Diseño de página: lo más importante primero\n5. Espacio en pantalla: probar en las pantallas reales\n6. Interactividad: solo la necesaria; probar con usuarios e iterar',
   'Nombres y orden: dashboarddesignpatterns.github.io; criterios: adaptación del artículo.')]),
 ('Ocho grupos de patrones', '#0a2f5c', [
  ('tabla', 'Grupo | Patrones\nInformación | individuales · derivados · filtrados · umbrales · agregados · detallados\nMetainformación | fuente · advertencia · descripción · actualización · anotaciones\nRepresentación | números · flechas · pictogramas · medidores · gráficos firma · detallados · tablas · listas\nInteracción | exploración · navegación · personalización · filtro y foco\nEspacio | ajuste a pantalla · desborde · detalle a pedido · parametrizado · varias páginas\nEstructura | una página · jerárquica · paralela · abierta · semántica\nDiseño de página | abierto · en tabla · estratificado · agrupado · esquemático\nColor | distinto · compartido · codifica datos · semántico · emotivo',
   'Los cuatro primeros son de componentes; los cuatro últimos, de composición. Bach et al. (2023), a partir de 144 tableros.')]),
 ('Seis tipos de tablero', '#0a2f5c', [
  ('tabla', 'Clase | Tipo | Rasgo\nCurado | Estático | Sin interacción\nCurado | Revista | Con texto, de medios\nCurado | Infográfico | Decorado y anotado\nCurado | Incrustado | Mini tablero en otra aplicación\nColección | Analítico | Vistas coordinadas; evitar el desborde\nColección | Repositorio | Mucha metainformación y descargas', None)]),
 ('Equilibrios', '#d8572a', [
  ('li', 'Cuatro parámetros: *espacio en pantalla*, *páginas*, *abstracción* e *interactividad*.\nReducir uno obliga a aumentar al menos otro.\nMenos pantalla (celular) → más páginas, más interacción o más abstracción.', None)]),
 ('Qué herramienta (propuesta)', '#6b3fa0', [
  ('tabla', 'Situación | Herramienta\nOrganización en Microsoft 365 | Power BI\nExplorar rápido sin programar | Tableau, Looker Studio\nAnálisis en R o Python con parámetros | Shiny, Streamlit, Dash\nReproducible y estático desde código | Quarto, Observable Framework, Evidence\nSensores o servicios en tiempo real | Grafana\nVisualización a medida | D3\nCurado, liviano y duradero | HTML puro',
   'Licencias verificadas: Grafana AGPL-3.0; Superset y Streamlit Apache-2.0; Dash, Shiny y Evidence MIT; D3 y Observable Framework ISC.')]),
 ('Cuadrícula con áreas (CSS Grid)', '#0279b0', [
  ('cod', '.tablero{display:grid;gap:10px}\n.tablero.estratificado{grid-template-columns:repeat(3,1fr);\n  grid-template-areas:"k1 k2 k3" "graf graf umbral" "tabla tabla meta"}\n.w[data-area=k1]{grid-area:k1}  /* uno por widget */', 'Cambiar el diseño de página es cambiar grid-template-areas.')]),
 ('Tema y color con variables', '#0279b0', [
  ('cod', ':root{--tinta:#14213d;--fondo:#fff;--bien:#1f6f43;--mal:#b42318}\nbody.oscuro{--tinta:#e8ecf4;--fondo:#121826;--bien:#5fc28c;--mal:#ef6b5f}\n/* en el SVG: stroke="var(--mal)" */', 'Nunca colores fijos en el SVG: así cambia solo con el tema.')]),
 ('Número con flecha de tendencia', '#0279b0', [
  ('cod', "var v=serie[serie.length-1], a=serie[serie.length-2];\nvar p=Math.round(100*(v-a)/a);\nflecha.textContent=(v>a?'▲ +':v<a?'▼ ':'● ')+p+' %';", None)]),
 ('Gráfico firma en SVG', '#0279b0', [
  ('cod', "var mx=Math.max(...serie);\nvar pts=serie.map((y,i)=>(i*120/(serie.length-1))+','+(32-30*y/mx)).join(' ');\nsvg.innerHTML='<polyline fill=\"none\" stroke=\"var(--mal)\" points=\"'+pts+'\"/>';", 'SVG con viewBox="0 0 120 34".')]),
 ('Adaptación y movimiento', '#0279b0', [
  ('cod', '#lab{container-type:inline-size}  /* envoltorio */\n@container (max-width:620px){\n  .tablero{grid-template-columns:1fr 1fr}}\n@media (prefers-reduced-motion:reduce){\n  *{transition:none!important}}\ntd.n{font-variant-numeric:tabular-nums}', '@container mide a un ancestro con container-type, nunca al propio elemento.')]),
 ('Alto en un iframe', '#0279b0', [
  ('cod', "parent.postMessage({rvAlto:\n  Math.ceil(document.documentElement.scrollHeight)},'*');", 'La página que lo contiene ajusta el alto del iframe al recibir el mensaje.')]),
 ('Errores frecuentes', '#9e1f1a', [
  ('li', '*Demasiados indicadores*: si no responde una pregunta del paso 0, sobra.\n*Sin metainformación*: fuente, actualización y advertencias siempre.\n*Color sin significado*: semántico solo con un umbral real.\n*Desborde en un tablero analítico*: compara sin desplazarse.\n*Publicar en la web (Power BI)*: lo ve cualquiera, sin autenticación.\n*SVG que no cambia con el tema*: colores fijos en lugar de variables.\n*toLocaleString(\'es-CO\')*: no agrupa cuatro cifras; formatea a mano.', None)]),
]

H = dict(
    titulo='Diseño de tableros',
    intro_html='Primero el <strong>público y la decisión</strong>, después los <strong>patrones</strong> y al final la <strong>herramienta</strong>. Siete pasos, ocho grupos de patrones, seis tipos de tablero y cuatro parámetros en tensión.',
    pie=f'Patrones, tipos y proceso: Bach et al. (2023) y dashboarddesignpatterns.github.io. Código del laboratorio del artículo, probado en Chrome el {FECHA}. Pasa el cursor por un código para copiarlo.',
    bloques=BLOQUES,
    render=None)

if __name__ == '__main__':
    kn_cs.escribir_html(H, Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name('_diseno-tableros-cheatsheet.html'))
    kn_cs.escribir_pdf(H, Path(__file__).with_name('diseno-tableros-cheatsheet.typ'), RAIZ / 'tableros/diseno-tableros-cheatsheet.pdf', RAIZ,
                       cortes={5, 9}, ej_typst=False,
                       pie_pdf=f'Hoja de referencia del artículo «Diseño de tableros» del Sistema de conocimiento · {URL_ART} #h(1fr) {FECHA} · Mauricio Romero Torres')
