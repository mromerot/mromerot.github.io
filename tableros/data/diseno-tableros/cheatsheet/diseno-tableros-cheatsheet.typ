// Generado con kn_cs.py; no editar a mano.
#let panel = rgb("#f4f6fa")
#let linea = rgb("#dde2ec")
#set document(title: "Diseño de tableros: hoja de referencia rápida", author: "Mauricio Romero Torres")
#set page(paper: "a4", flipped: true, margin: (x: 1.1cm, top: 1.0cm, bottom: 1.0cm),
  footer: context [#set text(7pt, fill: luma(110)); Hoja de referencia del artículo «Diseño de tableros» del Sistema de conocimiento · mromerot.github.io/tableros/diseno-tableros #h(1fr) 14 de diciembre de 2026 · Mauricio Romero Torres])
#set text(lang: "es", size: 7.6pt)
#set par(leading: 0.5em, spacing: 0.6em)
#show raw: set text(size: 6.9pt)
#let bloque(titulo, color, cuerpo) = block(width: 100%, breakable: false, below: 0.55em)[
  #block(width: 100%, fill: color, inset: (x: 5pt, y: 3pt), radius: (top: 3pt), below: 0pt)[#text(fill: white, weight: "bold", size: 8.2pt, titulo)]
  #block(width: 100%, stroke: (paint: linea, thickness: 0.6pt), inset: 5pt, radius: (bottom: 3pt), above: 0pt, cuerpo)]
#let ej(src) = grid(columns: (1.15fr, 1fr), column-gutter: 6pt, row-gutter: 0pt,
  block(width: 100%, fill: panel, inset: 3pt, radius: 2pt, raw(src, lang: "typst")),
  block(width: 100%, inset: (x: 2pt, y: 3pt), eval(src, mode: "markup")))
#let cod(src) = block(width: 100%, fill: panel, inset: 3pt, radius: 2pt, raw(src))
#let sh(src) = block(width: 100%, fill: rgb("#0f1b33"), inset: 4pt, radius: 2pt, text(fill: rgb("#e9eef8"), raw(src, lang: "bash")))
#let nota(t) = text(size: 6.8pt, fill: luma(90), t)

#grid(columns: (auto, 1fr), column-gutter: 10pt, align: horizon,
  text(size: 20pt, weight: "bold", fill: rgb("#0a2f5c"), "Diseño de tableros"),
  [#text(size: 11pt, weight: "bold", fill: rgb("#0a2f5c"))[Hoja de referencia rápida] \
   #text(size: 7.8pt, "Primero el público y la decisión, después los patrones y al final la herramienta. Siete pasos, ocho grupos de patrones, seis tipos de tablero y cuatro parámetros en tensión.")])
#v(2pt)
#columns(3, gutter: 9pt)[
#bloque("1 · Los siete pasos (proceso de Bach et al.)", rgb("#0279b0"))[
  #list(marker: [☐], [0\. Contexto: quién lo usa, dónde, qué tareas y qué decisiones (3 a 5 preguntas)], [1\. Datos e información: indicadores con fuente, frecuencia y umbral], [2\. Estructura: una página o varias (jerárquica, paralela, semántica)], [3\. Representación visual: una función clara por widget], [4\. Diseño de página: lo más importante primero], [5\. Espacio en pantalla: probar en las pantallas reales], [6\. Interactividad: solo la necesaria; probar con usuarios e iterar])
  #nota("Nombres y orden: dashboarddesignpatterns.github.io; criterios: adaptación del artículo.")
]
#bloque("2 · Ocho grupos de patrones", rgb("#0a2f5c"))[
  #table(columns: 2, stroke: 0.4pt + linea, inset: 3pt, [*Grupo*], [*Patrones*], [Información], [individuales · derivados · filtrados · umbrales · agregados · detallados], [Metainformación], [fuente · advertencia · descripción · actualización · anotaciones], [Representación], [números · flechas · pictogramas · medidores · gráficos firma · detallados · tablas · listas], [Interacción], [exploración · navegación · personalización · filtro y foco], [Espacio], [ajuste a pantalla · desborde · detalle a pedido · parametrizado · varias páginas], [Estructura], [una página · jerárquica · paralela · abierta · semántica], [Diseño de página], [abierto · en tabla · estratificado · agrupado · esquemático], [Color], [distinto · compartido · codifica datos · semántico · emotivo])
  #nota("Los cuatro primeros son de componentes; los cuatro últimos, de composición. Bach et al. (2023), a partir de 144 tableros.")
]
#bloque("3 · Seis tipos de tablero", rgb("#0a2f5c"))[
  #table(columns: 3, stroke: 0.4pt + linea, inset: 3pt, [*Clase*], [*Tipo*], [*Rasgo*], [Curado], [Estático], [Sin interacción], [Curado], [Revista], [Con texto, de medios], [Curado], [Infográfico], [Decorado y anotado], [Curado], [Incrustado], [Mini tablero en otra aplicación], [Colección], [Analítico], [Vistas coordinadas; evitar el desborde], [Colección], [Repositorio], [Mucha metainformación y descargas])
]
#bloque("4 · Equilibrios", rgb("#d8572a"))[
  #list([Cuatro parámetros: *espacio en pantalla*, *páginas*, *abstracción* e *interactividad*.], [Reducir uno obliga a aumentar al menos otro.], [Menos pantalla (celular) → más páginas, más interacción o más abstracción.])
]
#colbreak()
#bloque("5 · Qué herramienta (propuesta)", rgb("#6b3fa0"))[
  #table(columns: 2, stroke: 0.4pt + linea, inset: 3pt, [*Situación*], [*Herramienta*], [Organización en Microsoft 365], [Power BI], [Explorar rápido sin programar], [Tableau, Looker Studio], [Análisis en R o Python con parámetros], [Shiny, Streamlit, Dash], [Reproducible y estático desde código], [Quarto, Observable Framework, Evidence], [Sensores o servicios en tiempo real], [Grafana], [Visualización a medida], [D3], [Curado, liviano y duradero], [HTML puro])
  #nota("Licencias verificadas: Grafana AGPL-3.0; Superset y Streamlit Apache-2.0; Dash, Shiny y Evidence MIT; D3 y Observable Framework ISC.")
]
#bloque("6 · Cuadrícula con áreas (CSS Grid)", rgb("#0279b0"))[
  #cod(".tablero{display:grid;gap:10px}\n.tablero.estratificado{grid-template-columns:repeat(3,1fr);\n  grid-template-areas:\"k1 k2 k3\" \"graf graf umbral\" \"tabla tabla meta\"}\n.w[data-area=k1]{grid-area:k1}  /* uno por widget */")
  #nota("Cambiar el diseño de página es cambiar grid-template-areas.")
]
#bloque("7 · Tema y color con variables", rgb("#0279b0"))[
  #cod(":root{--tinta:#14213d;--fondo:#fff;--bien:#1f6f43;--mal:#b42318}\nbody.oscuro{--tinta:#e8ecf4;--fondo:#121826;--bien:#5fc28c;--mal:#ef6b5f}\n/* en el SVG: stroke=\"var(--mal)\" */")
  #nota("Nunca colores fijos en el SVG: así cambia solo con el tema.")
]
#bloque("8 · Número con flecha de tendencia", rgb("#0279b0"))[
  #cod("var v=serie[serie.length-1], a=serie[serie.length-2];\nvar p=Math.round(100*(v-a)/a);\nflecha.textContent=(v>a?'▲ +':v<a?'▼ ':'● ')+p+' %';")
]
#colbreak()
#bloque("9 · Gráfico firma en SVG", rgb("#0279b0"))[
  #cod("var mx=Math.max(...serie);\nvar pts=serie.map((y,i)=>(i*120/(serie.length-1))+','+(32-30*y/mx)).join(' ');\nsvg.innerHTML='<polyline fill=\"none\" stroke=\"var(--mal)\" points=\"'+pts+'\"/>';")
  #nota("SVG con viewBox=\"0 0 120 34\".")
]
#bloque("10 · Adaptación y movimiento", rgb("#0279b0"))[
  #cod("#lab{container-type:inline-size}  /* envoltorio */\n@container (max-width:620px){\n  .tablero{grid-template-columns:1fr 1fr}}\n@media (prefers-reduced-motion:reduce){\n  *{transition:none!important}}\ntd.n{font-variant-numeric:tabular-nums}")
  #nota("@container mide a un ancestro con container-type, nunca al propio elemento.")
]
#bloque("11 · Alto en un iframe", rgb("#0279b0"))[
  #cod("parent.postMessage({rvAlto:\n  Math.ceil(document.documentElement.scrollHeight)},'*');")
  #nota("La página que lo contiene ajusta el alto del iframe al recibir el mensaje.")
]
#bloque("12 · Errores frecuentes", rgb("#9e1f1a"))[
  #list([*Demasiados indicadores*: si no responde una pregunta del paso 0, sobra.], [*Sin metainformación*: fuente, actualización y advertencias siempre.], [*Color sin significado*: semántico solo con un umbral real.], [*Desborde en un tablero analítico*: compara sin desplazarse.], [*Publicar en la web (Power BI)*: lo ve cualquiera, sin autenticación.], [*SVG que no cambia con el tema*: colores fijos en lugar de variables.], [*toLocaleString('es-CO')*: no agrupa cuatro cifras; formatea a mano.])
]
]
