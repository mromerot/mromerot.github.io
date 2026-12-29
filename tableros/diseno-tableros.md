---
title: "Diseño de tableros: patrones, herramientas y HTML puro"
subtitle: "Cómo diseñar un tablero de datos con los patrones de Bach et al., qué herramienta elegir para construirlo y cuándo basta un solo archivo HTML"
author: "Mauricio Romero Torres"
date: 2026-12-14
date-modified: 2026-12-14
lang: es
icono: layout-dashboard
keywords: [tableros, dashboards, patrones de diseño, visualización de datos, Power BI, Shiny, D3, Observable, Quarto, HTML puro, CSS Grid, SVG]
resources:
- diseno-tableros-cheatsheet.pdf
kn:
  tipo: MTH
  pregunta: "¿Cómo se diseña un tablero de datos que sirva a su público, con qué herramienta conviene construirlo y cuándo basta HTML puro?"
  proposito: "Que quien necesite un tablero pueda diseñarlo con un proceso y un vocabulario de patrones, elegir la herramienta con criterios explícitos y, si conviene, construirlo en HTML puro"
  audiencia: "Analistas, investigadores y técnicos del sector público, de la gestión del riesgo y de la academia que comunican datos"
  nivel: intermedio
  alcance: "Diseño de tableros (patrones de Bach et al., 2023), trece herramientas de construcción y tableros web en HTML, CSS y JavaScript sin librerías; ejemplo probado el 2026-12-14"
  estado: borrador
  fuentes-verificadas: 2026-12-14
  metodo-busqueda: "Guía metodológica a partir del sitio Dashboard Design Patterns (fuente principal, elegida por el autor), el resumen del artículo en arXiv, la documentación oficial de las herramientas y dos tableros propios en HTML"
  hermanos: [educacion/metacognicion.md, ciencia-datos/d3.md]
  ova: true
---

<div class="pod-lugar pod-src-diseno-tableros"></div>

:::{note} Ficha del artículo
**Tipo:** KN-MTH · Metodología y herramientas · **Nivel:** intermedio · **Estado:** borrador

**Pregunta central:** ¿Cómo se diseña un tablero de datos que sirva a su público, con qué herramienta conviene construirlo y cuándo basta HTML puro?

**Resumen:** Un buen tablero empieza por saber quién lo va a usar y qué decisión debe tomar, no por la herramienta. Este artículo propone un método de siete pasos, del contexto a la interactividad, tomado del proceso de *Dashboard Design Patterns* (Bach et al., 2023). Ese trabajo analizó 144 tableros y ordenó sus soluciones en ocho grupos de patrones, seis tipos de tablero y cuatro parámetros en tensión: espacio en pantalla, número de páginas, abstracción e interactividad. Luego compara trece herramientas para construirlos, de Power BI y Tableau a Shiny, Observable, D3 y Quarto, con los mismos criterios. Por último muestra cómo construir un tablero en un solo archivo HTML, sin librerías, con un laboratorio interactivo para probar los patrones, y analiza dos diseños actuales hechos así. Al final hay una hoja de referencia rápida.

**Fuentes verificadas el:** 2026-12-14 · **Palabras clave:** tableros, patrones de diseño, Power BI, Shiny, D3, Observable, Quarto, HTML puro
:::

<div class="rv-lugar rv-src-diseno-tableros"></div>

(introduccion)=
## Introducción

Los tableros de datos se volvieron la forma más común de comunicar cifras a quien decide: seguimiento de metas de un plan, avance de una emergencia, indicadores de un proyecto. Hacer uno es fácil; hacer uno que sirva no lo es. El error más común es empezar por la herramienta («hagámoslo en Power BI») y llenar la pantalla de gráficos antes de saber quién lo va a leer, qué pregunta responde y qué decisión apoya.

[Bach et al. (2023)](https://doi.org/10.48550/arXiv.2205.00757) atacan ese problema con un vocabulario. Su punto de partida, según el resumen del artículo, es que abundan los ejemplos públicos de tableros, pero escasea la guía para diseñarlos. A partir de una revisión sistemática de **144 tableros**, describen **ocho grupos de patrones de diseño**: soluciones que se repiten y que se pueden nombrar, combinar y discutir. El trabajo se presentó en la conferencia IEEE VIS 2022, donde recibió una mención de honor al mejor artículo, y se publicó en *IEEE Transactions on Visualization and Computer Graphics* en 2023. Los patrones, las guías, los tipos de tablero y el material de un taller están en el sitio [Dashboard Design Patterns](https://dashboarddesignpatterns.github.io/).

> ¿Cómo se diseña un tablero de datos que sirva a su público, con qué herramienta conviene construirlo y cuándo basta HTML puro?

**Qué es este artículo.** Una guía metodológica (KN-MTH), no una revisión. Su núcleo es el proceso y los patrones de Bach et al., que se presentan como *procedimiento documentado*. Las tablas de pasos, la comparación de herramientas y la guía de elección son *adaptación* o *propuesta propia*, y se marcan así. El tutorial en HTML puro es un *ejemplo ilustrativo* con datos ficticios, probado por el autor.

**Fuentes.** El sitio *Dashboard Design Patterns* (todas sus páginas, leídas el 2026-12-14), el resumen del artículo en arXiv (el texto completo no se leyó), la documentación oficial y los repositorios de las herramientas, y el código de dos tableros propios en HTML. No se consultaron bases de datos bibliográficas.

(fundamentos)=
## Fundamentos conceptuales

### Tablero, widget y patrón

En este artículo, un **tablero** es una presentación visual de datos, casi siempre en una pantalla, que reúne varios elementos para que alguien siga una situación o tome una decisión sin tener que analizar los datos crudos (definición de trabajo, propuesta propia). El **widget** es la unidad más pequeña del tablero: un número, un gráfico, una tabla, un filtro ([Dashboard Design Patterns](https://dashboarddesignpatterns.github.io/patterns.html)). Un **patrón de diseño** es una solución recurrente a un problema de diseño, con nombre propio, que se puede combinar con otras.

### Dos familias de patrones: componentes y composición

Bach et al. separan los patrones en dos familias. Los de **componentes** dicen qué va en cada widget: qué información, qué metainformación, qué representación visual y qué interacción. Los de **composición** dicen cómo se arma el conjunto: cómo se usa el espacio de la pantalla, cómo se relacionan las páginas, cómo se distribuyen los widgets y cómo se usa el color. La decoración (imágenes, separadores, bordes) queda fuera.

| Familia | Grupo | Pregunta que responde | Patrones (nombres en el sitio) |
|---|---|---|---|
| Componentes | Información de los datos | ¿Qué se muestra, del dato crudo a la abstracción? | valores individuales, valores derivados, filtrados, umbrales, agregados, conjuntos detallados |
| Componentes | Metainformación | ¿Qué contexto explica los datos? | fuente, advertencia, descripción, actualización, anotaciones |
| Componentes | Representación visual | ¿Cómo se ven? | números, flechas de tendencia, pictogramas, medidores y barras de progreso, gráficos firma (*sparklines*), gráficos detallados, tablas, listas de texto |
| Componentes | Interacción | ¿Qué puede hacer el lector? | exploración, navegación, personalización, filtro y foco |
| Composición | Espacio en pantalla | ¿Cómo se usa la pantalla? | ajuste a pantalla, desborde (desplazamiento), detalle a pedido, parametrizado, varias páginas |
| Composición | Estructura | ¿Cómo se relacionan las páginas? | una página, jerárquica, paralela, abierta, semántica |
| Composición | Diseño de página | ¿Cómo se acomodan los widgets? | abierto, en tabla, estratificado, agrupado, esquemático |
| Composición | Color | ¿Qué papel cumple el color? | distinto, compartido, codifica datos, semántico, emotivo |

Contando los nombres del sitio, son **38 patrones** (conteo del autor; ni el sitio ni el resumen del artículo dan esa cifra).

### Seis tipos de tablero

El sitio distingue dos grandes clases, a partir de la diferencia entre narración guiada por el autor y narración guiada por el lector que proponen Segel y Heer ([tipos de tablero](https://dashboarddesignpatterns.github.io/types.html)):

- **Tableros curados**, selectivos y con un propósito definido: *estáticos* (sin interacción, que el sitio considera hoy menos comunes), *de revista* (de medios de comunicación, mezclados con texto, como los seguidores de la covid-19), *infográficos* (decorados y anotados) y *mini tableros incrustados* en otras aplicaciones.
- **Tableros de colección de datos**, que transmiten mucha información: *analíticos* (vistas coordinadas para explorar, que deben evitar el desborde) y *de repositorio* (páginas de entrada a grandes colecciones de datos, con mucha metainformación y enlaces para filtrar y descargar).

### Cuatro parámetros en tensión

La idea más útil del sitio para decidir es la de los [equilibrios](https://dashboarddesignpatterns.github.io/tradeoffs.html). Hay cuatro parámetros: **espacio en pantalla, número de páginas, abstracción e interactividad**. Lo ideal sería minimizarlos todos, pero no se puede: reducir uno obliga a aumentar al menos otro. Si el tablero debe caber en una pantalla de celular, habrá que añadir páginas, interacción (filtros, detalle a pedido) o abstracción (un indicador en lugar de una serie).

:::{important} El tablero se diseña para un público y una decisión
Los patrones son un vocabulario, no una receta. Una misma combinación puede ser excelente en un tablero analítico y pésima en uno para la ciudadanía. Por eso el método empieza por el contexto y deja la interactividad para el final.
:::

(metodo)=
## El método paso a paso

El sitio propone un proceso de siete pasos, numerados del 0 al 6 y presentados como guía, no como instrucción estricta; también aclara que es iterativo ([proceso y guías](https://dashboarddesignpatterns.github.io/processguidelines.html)). Los nombres y el orden son documentados; las entradas, salidas y criterios de la tabla son una adaptación del autor.

```{mermaid}
flowchart LR
  P0["0 Contexto<br/>público, tareas, decisiones"] --> P1["1 Datos e información"]
  P1 --> P2["2 Estructura<br/>una o varias páginas"]
  P2 --> P3["3 Representación visual"]
  P3 --> P4["4 Diseño de página"]
  P4 --> P5["5 Espacio en pantalla"]
  P5 --> P6["6 Interactividad"]
  P6 -. "probar con usuarios e iterar" .-> P0
```

| # | Objetivo | Entradas | Actividades | Salidas | Criterio para seguir |
|---|---|---|---|---|---|
| 0 | Aclarar el contexto | Encargo, público, entorno de uso | Definir quién lo usa, dónde (pantalla de oficina, celular, sala de crisis), qué tareas hace y qué decisiones toma; el sitio sugiere usar personas (perfiles de usuario) | Ficha de contexto y 3 a 5 preguntas que el tablero debe responder | Cada pregunta tiene un usuario y una decisión asociada |
| 1 | Elegir datos e información | Fuentes de datos, preguntas | Escoger los indicadores y su nivel: valor individual, derivado, agregado, umbral, detalle; decidir la metainformación | Lista de indicadores con fuente, frecuencia de actualización y umbral si aplica | Cada indicador responde al menos una pregunta del paso 0 |
| 2 | Definir la estructura | Indicadores | Decidir una página, o varias en jerarquía, en paralelo o por significado | Mapa de páginas | El lector puede decir en qué página está cada respuesta |
| 3 | Elegir la representación visual | Indicadores y estructura | Asignar número, flecha, gráfico firma, gráfico detallado, tabla o medidor a cada indicador | Boceto de widgets | Cada widget tiene una sola función clara |
| 4 | Acomodar la página | Widgets | Escoger diseño estratificado (lo importante arriba), agrupado, en tabla, abierto o esquemático (por ejemplo, un mapa) | Boceto de página | Lo más importante se ve primero |
| 5 | Ajustar el espacio en pantalla | Boceto, pantallas de destino | Decidir ajuste a pantalla, desborde, detalle a pedido o parámetros | Prototipo en las pantallas reales | Nada esencial queda escondido sin aviso |
| 6 | Añadir interactividad | Prototipo | Agregar solo la interacción necesaria: filtros, navegación, exploración; el sitio recomienda minimizarla | Tablero funcional | Una prueba con usuarios reales responde las preguntas del paso 0 |

Entre las 20 guías generales del sitio están «no abrumar al lector», «evitar el desorden visual», «elegir con cuidado los indicadores clave», «declarar los metadatos» y «usar el color con cuidado». Entre las 8 guías ligadas a patrones están evitar el desborde en tableros analíticos, no repetir datos, mantener el color consistente y ajustar el tipo de tablero al público.

(tutorial)=
## Tutorial aplicado

### Un tablero en un solo archivo HTML

Este tutorial construye un tablero sin librerías ni servidor: un solo archivo `.html` con HTML para la estructura, CSS para la página y el color, SVG dibujado con JavaScript para los gráficos. Se abre con doble clic y se publica en cualquier hosting estático, como GitHub Pages. El ejemplo es un tablero de **lluvias y emergencias en un municipio ficticio**, con **datos ficticios**.

**Probado:** el archivo se revisó con `node --check` (Node 24) y se mostró en Chrome, en tema claro y oscuro, a 1280 y 390 píxeles de ancho, el 2026-12-14. No usa ninguna dependencia externa.

### Laboratorio de patrones

Cambia el diseño de página, el esquema de color, los metadatos y el tema, y activa «Ver nombres de patrones» para ver qué patrón de Bach et al. cumple cada widget. Pasa el cursor sobre las barras para ver el detalle a pedido.

<div class="ova-lugar ova-src-diseno-tableros"></div>

### Paso a paso del código

**1. La página es una cuadrícula con áreas con nombre.** Cada widget ocupa un área. Cambiar el diseño de página (estratificado, agrupado, abierto) es cambiar una sola regla, `grid-template-areas`, sin tocar el HTML:

```css
.tablero{display:grid;gap:10px}
.tablero.estratificado{grid-template-columns:repeat(3,1fr);
  grid-template-areas:"k1 k2 k3" "graf graf umbral" "tabla tabla meta"}
.w[data-area=k1]{grid-area:k1}   /* en el ejemplo, cada widget declara su área */
```

**2. Los colores y el tema son variables CSS.** El tema oscuro solo redefine las variables; los gráficos SVG usan `var(--…)` y cambian solos:

```css
:root{--tinta:#14213d;--fondo:#fff;--bien:#1f6f43;--alerta:#b7791f;--mal:#b42318}
body.oscuro{--tinta:#e8ecf4;--fondo:#121826;--bien:#5fc28c;--alerta:#e0a84a;--mal:#ef6b5f}
```

**3. Un número con flecha de tendencia** (patrones: valor individual, número, flecha de tendencia):

```js
var v = serie[serie.length-1], a = serie[serie.length-2], p = Math.round(100*(v-a)/a);
flecha.textContent = (v>a ? '▲ +' : v<a ? '▼ ' : '● ') + p + ' % frente al mes anterior';
```

**4. Un gráfico firma (*sparkline*) en SVG** (patrón: gráfico firma, sin ejes):

```js
var mx = Math.max(...serie);
var pts = serie.map((y,i) => (i*120/(serie.length-1)) + ',' + (32 - 30*y/mx)).join(' ');
svg.innerHTML = '<polyline fill="none" stroke="var(--mal)" stroke-width="2" points="'+pts+'"/>';
```

**5. Detalle a pedido.** Cada barra del gráfico detallado muestra su dato al pasar el cursor, con un `div` flotante en lugar de una librería de *tooltips*.

**6. Umbral.** Una barra de progreso con una marca vertical: el color es semántico (verde por debajo, rojo por encima) solo si el umbral tiene un significado; en el ejemplo es ilustrativo y así se declara en la metainformación.

**7. Adaptación al ancho del contenedor.** Con `container-type:inline-size` en el envoltorio y `@container`, el tablero se reacomoda según el ancho de ese envoltorio, no el de la ventana; así funciona igual a pantalla completa o incrustado en otra página. La consulta mide a un ancestro: si el `container-type` se pone en el mismo `.tablero`, la regla no se aplica (error que se cometió y se corrigió al probar este ejemplo):

```css
#lab{container-type:inline-size}   /* el envoltorio del tablero */
@container (max-width:620px){
  .tablero{grid-template-columns:1fr 1fr;
    grid-template-areas:"k1 k2" "k3 umbral" "graf graf" "tabla tabla" "meta meta"}
}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
```

**8. Publicar.** Sube el archivo como `index.html` a un repositorio de GitHub y activa GitHub Pages; o ábrelo localmente. Si los datos cambian, se regeneran con un script (Python o R) que reescribe el bloque de datos del HTML: así lo hace el tablero del Plan Nacional de Desarrollo descrito en «Aplicaciones».

El código completo está en el repositorio del portal: [`tableros/_diseno-tableros-ova.html`](https://github.com/mromerot/mromerot.github.io/blob/main/tableros/_diseno-tableros-ova.html).

### Errores frecuentes al construirlo

- **El SVG no cambia con el tema:** los colores se escribieron fijos (`#b42318`) en lugar de `var(--mal)`.
- **El gráfico se deforma en el celular:** falta `viewBox` en el SVG, o se usó `preserveAspectRatio="none"` en un gráfico con texto.
- **Las cifras bailan al actualizarse:** usa `font-variant-numeric: tabular-nums` en tablas e indicadores.
- **Separadores de miles inconsistentes:** `toLocaleString('es-CO')` no agrupa las cifras de cuatro dígitos; formatea a mano.
- **La consulta `@container` no hace nada:** el `container-type` está en el mismo elemento que se quiere reacomodar; debe ir en un ancestro.
- **Incrustado en un iframe queda cortado:** el iframe no conoce el alto del contenido; envía el alto con `postMessage` a la página que lo contiene.

(variantes)=
## Variantes y alternativas

### Trece maneras de construir un tablero

Las herramientas se comparan con los mismos criterios: **lenguaje** con que se construye, **dónde corre** (escritorio, servidor, navegador), **cómo se publica**, **licencia** y **para qué es más fuerte**. Las licencias se verificaron en los repositorios oficiales el 2026-12-14; lo que no se pudo verificar dice «por verificar». No se comparan precios, porque cambian con frecuencia.

| Herramienta | Lenguaje | Dónde corre | Cómo se publica | Licencia | Fuerte para |
|---|---|---|---|---|---|
| [Power BI](https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-get-the-desktop) | Interfaz gráfica, Power Query y DAX | Escritorio (Windows) y servicio en la nube | Servicio de Power BI; «Publicar en la web» lo hace público | Propietaria | Tableros corporativos conectados a fuentes de la organización |
| [Tableau](https://www.tableau.com/products/public) | Interfaz gráfica | Escritorio y nube | Tableau Server, Cloud o Public | Propietaria; costo de Tableau Public por verificar | Exploración visual rápida |
| [Looker Studio](https://lookerstudio.google.com/) | Interfaz gráfica | Navegador | Enlace compartido | Propietaria; costo por verificar | Tableros sencillos sobre Google Sheets y otras fuentes de Google |
| [Grafana](https://grafana.com/oss/grafana/) | Interfaz y consultas a la fuente | Servidor | Servidor propio o nube | AGPL-3.0 | Monitoreo y series de tiempo (observabilidad) |
| [Apache Superset](https://github.com/apache/superset) | SQL e interfaz | Servidor | Servidor propio | Apache-2.0 | Inteligencia de negocios de código abierto sobre bases SQL |
| [Shiny para R](https://github.com/rstudio/shiny) y Python | R o Python | Servidor; o navegador con Shinylive | Servidor Shiny, Posit Connect; Shinylive en hosting estático | MIT (paquete de R) | Aplicaciones analíticas con estadística en R o Python |
| [Streamlit](https://github.com/streamlit/streamlit) | Python | Servidor | Servidor o nube | Apache-2.0 | Prototipos rápidos de aplicaciones de datos |
| [Dash](https://github.com/plotly/dash) | Python (también R y Julia) | Servidor | Servidor | MIT | Aplicaciones analíticas con gráficos Plotly |
| [Quarto dashboards](https://quarto.org/docs/dashboards/) | Markdown con Python, R, Julia u Observable | Estático; o servidor si usa Shiny | Cualquier hosting estático | Por verificar | Tableros reproducibles a partir de un cuaderno |
| [Observable Framework](https://github.com/observablehq/framework) | JavaScript y Markdown; cargadores de datos en cualquier lenguaje | Estático | Cualquier hosting estático | ISC | Tableros y aplicaciones de datos rápidos, sin servidor |
| [D3](https://d3js.org/what-is-d3) | JavaScript | Navegador | Dentro de cualquier página | ISC | Visualizaciones a medida; es una caja de herramientas de bajo nivel, no una librería de gráficos listos |
| [Evidence](https://docs.evidence.dev/) | SQL y Markdown | Estático | Sitio estático propio o servicio en la nube | MIT (núcleo) | Informes y tableros a partir de consultas SQL |
| HTML puro | HTML, CSS y JavaScript | Navegador | Cualquier hosting estático, o un archivo | La que elija el autor | Tableros curados, livianos y duraderos, sin dependencias |

Lo que dice la documentación sobre algunos puntos clave: Quarto incorporó el formato `format: dashboard` en su versión 1.4; Shinylive permite correr aplicaciones Shiny «enteramente en el navegador», sin servidor, con WebAssembly; Observable Framework se describe como un generador de sitios estáticos «libre y de código abierto» para aplicaciones de datos y tableros; y D3 se describe como «no es una librería de gráficos en el sentido tradicional», sino una caja de herramientas de bajo nivel.

### Cuándo usar cuál (propuesta propia)

| Si tu situación es… | Considera… | Porque… |
|---|---|---|
| La organización ya usa Microsoft 365 y los datos están en sus sistemas | Power BI | Se conecta a esas fuentes y se comparte dentro de la organización |
| Necesitas explorar datos tú mismo, rápido, sin programar | Tableau o Looker Studio | La interfaz gráfica acelera la exploración |
| El análisis está en R o Python y el usuario debe cambiar parámetros | Shiny, Streamlit o Dash | La lógica estadística queda en el mismo lenguaje |
| Quieres un tablero reproducible desde un cuaderno, sin servidor | Quarto dashboards u Observable Framework | Se generan como sitio estático desde código |
| Monitoreas sensores o servicios en tiempo real | Grafana | Está hecho para series de tiempo y alertas |
| La visualización no existe en ninguna librería | D3 | Da control total sobre cada elemento |
| El tablero es curado, con pocas vistas, y debe durar años sin mantenimiento | HTML puro | No depende de versiones, licencias ni servidores |

### Variantes del método

El proceso de siete pasos no es el único. Los mismos autores ofrecen un [taller de diseño](https://dashboarddesignpatterns.github.io/workshop.html) con bocetos en Figma y Miro, que deliberadamente no enseña Tableau, Power BI ni D3: separa el diseño de la construcción. En la práctica, muchos equipos hacen lo contrario y diseñan directamente en la herramienta; es más rápido, pero tiende a heredar las convenciones de la herramienta en lugar de las necesidades del público (inferencia del autor).

(limitaciones)=
## Limitaciones y errores frecuentes

**Errores de diseño** (a partir de las guías del sitio):

- **Demasiados indicadores.** Un tablero que muestra todo no ayuda a decidir nada. Si un indicador no responde una pregunta del paso 0, sobra.
- **Desborde en un tablero analítico.** Si el lector debe desplazarse para comparar vistas coordinadas, pierde el hilo; en un tablero de revista o de repositorio, el desborde sí es aceptable.
- **Color inconsistente o sin significado.** El rojo debe significar lo mismo en todo el tablero; el color semántico solo se usa si hay un umbral real.
- **Sin metainformación.** Sin fuente, fecha de actualización y advertencias, el lector no puede juzgar si confiar en las cifras.
- **Interactividad por defecto.** Filtros y pestañas esconden información; el sitio recomienda minimizarlos.

**Riesgos de las herramientas:**

- **Publicar sin querer.** En Power BI, «Publicar en la web» permite que cualquier persona en internet vea el informe, sin autenticación ([Microsoft Learn](https://learn.microsoft.com/en-us/power-bi/collaborate-share/service-publish-to-web)). No sirve para datos sensibles.
- **Dependencia de un proveedor.** Un tablero en una herramienta propietaria vive mientras se pague la licencia y el formato siga existiendo.
- **Servidores que hay que mantener.** Shiny, Streamlit, Dash, Grafana y Superset necesitan un servidor encendido, actualizado y seguro, salvo las variantes estáticas.

**Límites del HTML puro:**

- No se actualiza solo: hay que regenerar el archivo cuando cambian los datos.
- Cada gráfico se programa: para análisis exploratorio con muchas vistas, una herramienta analítica rinde más.
- La accesibilidad depende del autor: hay que poner `aria-label`, texto alternativo y contraste a mano.

**Lo que no se verificó:** el texto completo del artículo de Bach et al. (solo su resumen y el sitio); los costos de Tableau Public y Looker Studio; la licencia de Quarto; y las capacidades de cada herramienta más allá de lo citado. La comparación de herramientas es una adaptación del autor, no una evaluación sistemática.

(aplicaciones)=
## Aplicaciones

### Dos diseños actuales en HTML puro, analizados con los patrones

El análisis que sigue aplica los patrones de Bach et al. a dos productos del autor hechos en HTML, CSS y JavaScript sin librerías. La descripción técnica es documentada (código y README); la clasificación por patrones es inferencia del autor.

**1. Tablero «PND 2026-2030 y ciencia».** Según su [README](https://github.com/mromerot/pnd-ciencia-2027), es un tablero en HTML puro sobre las Bases del Plan Nacional de Desarrollo y el lugar de la ciencia, la tecnología y la innovación en ellas. Se genera con un script de Python que arma un solo `index.html` desde una plantilla; los gráficos son SVG con JavaScript, sin librerías, y los datos son conteos extraídos del PDF oficial.

| Grupo de patrones | Cómo aparece |
|---|---|
| Tipo de tablero | Curado, entre revista e infográfico: texto, resúmenes visuales y gráficos para quienes deciden y para la academia |
| Estructura | Paralela: ocho tableros, uno por pregunta, y ocho resúmenes por eje que se cambian con una barra |
| Espacio en pantalla | Desborde (desplazamiento vertical) con navegación entre ejes |
| Metainformación | Fuente con versión y número de páginas del PDF, fecha del análisis y etiquetas *documentado*, *inferido* y *propuesta* |
| Color | Semántico para el estatus de la evidencia |

**2. Resúmenes visuales de este portal.** Cada artículo del portal lleva un resumen visual en un archivo HTML aparte (como el que está al inicio de esta página), servido en un iframe.

| Grupo de patrones | Cómo aparece |
|---|---|
| Tipo de tablero | Mini tablero incrustado en un artículo |
| Diseño de página | Estratificado: título, panel principal y mapa del artículo, cajas numeradas, fila de acción |
| Representación visual | Números grandes, gráficos firma y diagramas pequeños por caja |
| Interacción | Navegación (cada caja lleva a su sección del artículo) y un recorrido animado que se puede pausar |
| Color | Semántico: verde documentado, azul reportado, ocre inferido, morado propuesta propia |
| Técnica | Alto y tema sincronizados con la página por `postMessage`; colores en variables CSS; respeta `prefers-reduced-motion` |

**Lección de los dos casos (inferencia del autor):** el HTML puro funciona bien para tableros **curados**, donde el autor decide qué mostrar y el contenido cambia poco. Para tableros **analíticos** con muchos datos que se actualizan a diario, una herramienta con servidor o un generador estático con cargadores de datos (Observable Framework, Quarto, Evidence) ahorra trabajo.

### En gestión del riesgo

Los tableros de gestión del riesgo combinan casi siempre un diseño **esquemático** (un mapa), **umbrales** (niveles de alerta) y **color semántico** (verde, amarillo, naranja, rojo). El método de este artículo ayuda a no olvidar lo que suele faltar: la metainformación (de dónde salen los datos de la emergencia y cuándo se actualizaron) y la advertencia sobre su incertidumbre. El laboratorio de este artículo usa ese caso con datos ficticios; un caso real desarrollado a fondo iría en un artículo KN-CS hermano.

(recursos)=
## Recursos y ruta de aprendizaje

| Recurso | Autor o productor | Tipo | Nivel (A/B/C) | Para qué sirve | Acceso | Verificado |
|---|---|---|---|---|---|---|
| [Dashboard Design Patterns](https://dashboarddesignpatterns.github.io/) | Bach et al. | Sitio con patrones, tipos, equilibrios, guías y taller | A | El vocabulario y el proceso de este artículo | Abierto | 2026-12-14 |
| [Dashboard Design Patterns (arXiv)](https://doi.org/10.48550/arXiv.2205.00757) | Bach et al. (2023) | Artículo, IEEE VIS 2022 y TVCG 2023 | A | El método de la revisión de 144 tableros | Abierto | Resumen 2026-12-14 |
| [Quarto dashboards](https://quarto.org/docs/dashboards/) | Posit | Documentación | B | Tableros desde un cuaderno | Abierto | 2026-12-14 |
| [Shinylive para R](https://posit-dev.github.io/r-shinylive/) | Posit | Documentación | B | Shiny sin servidor | Abierto | 2026-12-14 |
| [Observable Framework](https://github.com/observablehq/framework) | Observable | Repositorio y documentación | B | Tableros estáticos con cargadores de datos | Abierto | 2026-12-14 |
| [Qué es D3](https://d3js.org/what-is-d3) | Observable y comunidad D3 | Documentación | B | Entender cuándo vale la pena D3 | Abierto | 2026-12-14 |
| [Laboratorio de patrones](https://github.com/mromerot/mromerot.github.io/blob/main/tableros/_diseno-tableros-ova.html) | Mauricio Romero Torres | Código HTML del ejemplo | C | Plantilla para un tablero en HTML puro | Abierto | 2026-12-14 |

**Ruta de aprendizaje** (tiempos estimados por el autor)

1. **Empieza aquí** (30 min): lee la página de [patrones](https://dashboarddesignpatterns.github.io/patterns.html) del sitio y juega con el laboratorio de este artículo.
2. **Fundamentos** (1 h): los tipos de tablero y los equilibrios; clasifica con ellos tres tableros que uses a menudo.
3. **Método** (medio día): aplica los pasos 0 a 2 a un tablero que necesites: ficha de contexto, indicadores y mapa de páginas.
4. **Construye** (1 o 2 días): elige la herramienta con la guía «Cuándo usar cuál» o parte del código del laboratorio.
5. **Prueba e itera**: muéstralo a dos usuarios reales y vuelve al paso 0.
6. **Ten a mano** la [hoja de referencia rápida](#tab-cheat-sheet) del final del artículo mientras diseñas.

**Ver también:** [Gráficas con D3](/ciencia-datos/d3), los tableros de esta sección («Tableros y cuadernos») y [«Metacognición»](/educacion/metacognicion), cuyo resumen visual es un mini tablero de este tipo.

(conclusiones)=
## Conclusiones

Un tablero útil se diseña desde su público y sus decisiones, no desde la herramienta. El proceso de siete pasos y los ocho grupos de patrones de Bach et al. dan un vocabulario común para discutir un diseño, y los cuatro parámetros en tensión explican por qué no existe el tablero perfecto: ahorrar espacio cuesta páginas, interacción o abstracción. La herramienta se elige después: Power BI, Tableau o Looker Studio cuando la organización ya los usa y se diseña con interfaz gráfica; Shiny, Streamlit o Dash cuando el análisis vive en R o Python; Quarto, Observable Framework o Evidence cuando se quiere un sitio estático y reproducible; y HTML puro cuando el tablero es curado, liviano y debe durar. Queda pendiente leer el artículo completo de Bach et al. y probar la guía de elección con casos reales de gestión del riesgo.

(referencias)=
## Referencias

- Bach, B., Freeman, E., Abdul-Rahman, A., Turkay, C., Khan, S., Fan, Y. y Chen, M. (2023). Dashboard design patterns. *IEEE Transactions on Visualization and Computer Graphics* (IEEE VIS 2022). arXiv:2205.00757. <https://doi.org/10.48550/arXiv.2205.00757>
- Bach, B. et al. (s. f.). *Dashboard Design Patterns* [sitio web: patrones, tipos, equilibrios, proceso y guías, taller]. <https://dashboarddesignpatterns.github.io/>
- Grafana Labs. (s. f.). *Grafana OSS*. <https://grafana.com/oss/grafana/>
- Microsoft. (s. f.). *Get Power BI Desktop*. Microsoft Learn. <https://learn.microsoft.com/en-us/power-bi/fundamentals/desktop-get-the-desktop>
- Microsoft. (s. f.). *Publish to web from Power BI*. Microsoft Learn. <https://learn.microsoft.com/en-us/power-bi/collaborate-share/service-publish-to-web>
- Observable. (s. f.). *Observable Framework* [repositorio]. GitHub. <https://github.com/observablehq/framework>
- Observable. (s. f.). *What is D3?* <https://d3js.org/what-is-d3>
- Posit. (s. f.). *Dashboards*. Quarto. <https://quarto.org/docs/dashboards/>
- Posit. (s. f.). *Shinylive for R*. <https://posit-dev.github.io/r-shinylive/>
- Romero Torres, M. (2026). *PND 2026-2030 y ciencia y tecnología* [tablero en HTML]. <https://mromerot.github.io/pnd-ciencia-2027/>
- Evidence. (s. f.). *Evidence documentation*. <https://docs.evidence.dev/>
- Repositorios consultados para las licencias: [Streamlit](https://github.com/streamlit/streamlit), [Dash](https://github.com/plotly/dash), [Apache Superset](https://github.com/apache/superset), [Grafana](https://github.com/grafana/grafana), [Shiny](https://github.com/rstudio/shiny), [D3](https://github.com/d3/d3), [Evidence](https://github.com/evidence-dev/evidence).

(tab-cheat-sheet)=
:::{tip} Hoja de referencia rápida (cheat sheet)

Lo esencial para diseñar y construir un tablero mientras se trabaja: la lista de verificación de los siete pasos, los ocho grupos de patrones, los seis tipos de tablero, los equilibrios, la guía de herramientas, el código base en HTML puro y los errores frecuentes. Todo sale del artículo; el código es el del laboratorio, probado el 2026-12-14.

<div class="bloque-html bloque-src-tableros-diseno-tableros-1"></div>

[Descargar la versión imprimible (PDF, A4 apaisado)](diseno-tableros-cheatsheet.pdf)  [Ver el generador](https://github.com/mromerot/mromerot.github.io/blob/main/tableros/data/diseno-tableros/cheatsheet/construir_cheatsheet.py).
:::

:::{note} Registro de actualización
:class: dropdown

| Fecha | Cambio | Alcance |
|---|---|---|
| 2026-12-14 | Primera versión, con resumen visual, laboratorio de patrones en HTML puro y hoja de referencia rápida (`tableros/data/diseno-tableros/cheatsheet/construir_cheatsheet.py`) | Completo |

**Uso de IA:** Claude (Opus 5.5, 2026-12-14) leyó el sitio *Dashboard Design Patterns* y el resumen del artículo en arXiv, verificó en las páginas oficiales los datos de las herramientas, redactó el artículo a partir del encargo del autor, y programó el laboratorio, el resumen visual y la hoja de referencia. Por decisión del autor no lleva pódcast.

**Requiere verificación humana:** el texto completo de Bach et al. (no leído); el conteo de 38 patrones, hecho por el autor sobre el sitio; los costos de Tableau Public y Looker Studio y la licencia de Quarto; la guía «Cuándo usar cuál» y la tabla de pasos con entradas y salidas, que son adaptación propia; y la clasificación por patrones de los dos tableros propios, que es inferencia.
:::
