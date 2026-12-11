---
title: "Objetos virtuales de aprendizaje (OVA)"
subtitle: "Qué es un OVA, si el concepto sigue vigente frente a los recursos educativos abiertos, el microaprendizaje, las simulaciones y los contenidos hechos con IA, y cuándo una ilustración interactiva llega a serlo"
author: "Mauricio Romero Torres"
date: 2026-12-11
date-modified: 2026-12-11
lang: es
icono: layers
keywords: [objeto virtual de aprendizaje, objeto de aprendizaje, learning object, recursos educativos abiertos, IEEE LOM, microaprendizaje, animación, simulación interactiva, IA generativa]
kn:
  tipo: REV
  pregunta: "¿Qué es un objeto virtual de aprendizaje y sigue vigente el concepto frente a los recursos educativos abiertos, el microaprendizaje, las simulaciones interactivas y los contenidos generados con IA?"
  proposito: "Precisar qué es un OVA, contrastar el concepto con sus vecinos actuales y decidir cuándo una animación o ilustración interactiva cuenta como OVA y qué le falta para serlo."
  audiencia: "Docentes y profesionales, en especial de gestión del riesgo, que producen material didáctico digital"
  nivel: intermedio
  alcance: "Mundo, con énfasis en Iberoamérica y Colombia; definiciones desde 2000 y evidencia de 2023 a 2026"
  estado: borrador
  fuentes-verificadas: 2026-12-11
  metodo-busqueda: "Revisión narrativa con búsqueda documentada en OpenAlex, Vigilancia-CTeI, RAG-GRD y fuentes normativas, a partir de la página anterior sobre OVA"
  hermanos: [educacion/entrenador-socratico.md, ciencia-datos/ilustraciones.md]
---

<div class="pod-lugar pod-src-ova"></div>

:::{note} Ficha del artículo
**Tipo:** KN-REV · Revisión de conocimiento · **Nivel:** intermedio · **Estado:** borrador

**Pregunta central:** ¿Qué es un objeto virtual de aprendizaje y sigue vigente el concepto frente a los recursos educativos abiertos, el microaprendizaje, las simulaciones interactivas y los contenidos generados con IA?

**Resumen:** Un OVA no es un recurso digital cualquiera, sino uno con un propósito educativo declarado, que reúne contenido, actividad y contexto, y que se describe con metadatos para poder reutilizarlo. Esa es la definición que adoptó Colombia, más exigente que la anglosajona, para la cual basta con que un recurso digital se pueda reutilizar para aprender. El concepto sigue vivo, sobre todo en Iberoamérica, pero sus funciones se repartieron. La apertura pasó a los recursos educativos abiertos, la brevedad al microaprendizaje, la interacción a las simulaciones y la producción a la IA. La evidencia de 2023 a 2026 muestra que animar o hacer interactivo un contenido ayuda poco por sí solo; lo que enseña es la actividad que lo rodea. Por eso las ilustraciones interactivas de este portal son buenos recursos, pero aún no son OVA: les faltan el objetivo, la actividad, la evaluación, los metadatos y la licencia. Esta revisión de 34 fuentes termina con una guía para completarlas.

**Fuentes verificadas el:** 2026-12-11 · **Palabras clave:** objeto de aprendizaje, IEEE LOM, recursos educativos abiertos, microaprendizaje, animación, simulación, IA generativa
:::

<div class="rv-lugar rv-src-ova"></div>

(introduccion)=
## Introducción

Hacer una animación explicativa ya no cuesta semanas de trabajo. Las ilustraciones interactivas de la página [Ilustraciones](../ciencia-datos/ilustraciones.md) (un cosechador de agua del aire y un robot cuadrúpedo que camina) se hicieron con un asistente de IA en una tarde cada una. Muestran un mecanismo por pasos, con datos en pantalla, en un solo archivo HTML. La pregunta obvia es si eso es un objeto virtual de aprendizaje, y la pregunta de fondo es si la categoría «OVA» todavía ordena algo cuando cualquiera puede producir recursos así.

La página anterior de este portal sobre OVA era una ficha de referencia: una definición, los estándares de metadatos y una lista de repositorios. Este artículo la usa como semilla y la convierte en una revisión.

> ¿Qué es un objeto virtual de aprendizaje y sigue vigente el concepto frente a los recursos educativos abiertos, el microaprendizaje, las simulaciones interactivas y los contenidos generados con IA?

**Alcance.** Definiciones y estándares de objetos de aprendizaje desde 2000; evidencia de 2023 a 2026 sobre animaciones, visualizaciones dinámicas, simulaciones, contenido interactivo, microaprendizaje y materiales hechos con IA; aplicación a la educación para el riesgo de desastres. No se revisan las plataformas de gestión del aprendizaje ni la evaluación de cursos completos.

**Método.** Revisión narrativa con búsqueda documentada, hecha por un solo autor con apoyo de IA y sin doble tamizaje. El protocolo, las cadenas y el embudo están en «Estado del conocimiento» y en `educacion/data/protocolo-ova.md`.

(fundamentos)=
## Fundamentos conceptuales

### Dos familias de definiciones

Lo que se llama objeto de aprendizaje (*learning object*) depende de quién lo defina, y hay dos familias.

**La definición amplia, anglosajona.** El comité de estándares de tecnologías del aprendizaje del IEEE llama objeto de aprendizaje a cualquier entidad, digital o no, que se pueda usar para aprender, educar o entrenar, y le da un esquema para describirla: el estándar de metadatos LOM, cuya versión vigente es la [IEEE 1484.12.1-2020](https://standards.ieee.org/ieee/1484.12.1/7699/), que reemplazó a la de 2002. [Wiley (2000)](https://reusability.org/read/chapters/wiley.doc) lo acotó a «cualquier recurso digital que se pueda reutilizar para apoyar el aprendizaje». Con esta vara, una imagen, un video o una animación suelta ya son objetos de aprendizaje.

**La definición pedagógica, iberoamericana.** En Colombia, el Ministerio de Educación Nacional tomó como base la propuesta del grupo de Andrés Chiappe en la Universidad de La Sabana. [Chiappe (2009, p. 263)](https://doi.org/10.4067/s0718-07052009000100016) la enuncia así: un objeto de aprendizaje es «una entidad digital, autocontenible y reutilizable, con un claro propósito educativo, constituido por al menos tres componentes internos editables: contenidos, actividades de aprendizaje y elementos de contextualización», y que además debe tener una estructura externa de información, los **metadatos**, para identificarlo, almacenarlo y recuperarlo. Con esta vara, una animación suelta **no** es un OVA: es, como mucho, uno de sus contenidos.

:::{important} Definición de trabajo de este artículo
Un **objeto virtual de aprendizaje (OVA)** es un recurso digital autocontenido y reutilizable que declara qué se debe aprender con él, reúne contenido, una actividad del aprendiz y elementos de contexto (a quién va, qué requiere, cómo se usa, cómo se sabe si funcionó), y lleva metadatos para que otros lo encuentren. Es la definición de Chiappe y del MEN, que es la que se usa en Colombia.
:::

### Las cuatro propiedades clásicas

La literatura repite cuatro propiedades desde los años noventa, y la revisión conceptual reciente de [Veytia Bucheli et al. (2026)](https://doi.org/10.57027/eikasia.79.2536) las conserva:

- **Autonomía:** se usa sin depender de otros materiales.
- **Reutilización:** sirve en distintos cursos y propuestas pedagógicas.
- **Interoperabilidad:** funciona en distintas plataformas gracias a estándares de empaquetado (SCORM, y hoy también xAPI, cmi5 y LTI) y de metadatos (LOM).
- **Granularidad:** va de un recurso simple a un curso compuesto por varios objetos.

### Vecinos del concepto

| Término | Qué lo define | Fuente |
|---|---|---|
| **Recurso educativo abierto (REA)** | La licencia: materiales de aprendizaje, enseñanza o investigación «en cualquier formato y medio» de dominio público o con licencia abierta que permite usarlos, adaptarlos y redistribuirlos | [UNESCO (2019)](https://www.unesco.org/en/legal-affairs/recommendation-open-educational-resources-oer) |
| **Recurso educativo digital (RED)** | Cualquier material digital con intención educativa; categoría más amplia que el OVA | [Gutiérrez González et al. (2023)](https://doi.org/10.6018/rie.518741) |
| **Microaprendizaje** | Contenido breve, orientado a la acción, para un objetivo específico, que se completa en segundos o minutos | [Monib et al. (2024)](https://doi.org/10.1016/j.heliyon.2024.e41413) |
| **Simulación interactiva** | Un modelo del fenómeno que el aprendiz manipula cambiando variables | [Flegr et al. (2023)](https://doi.org/10.1016/j.compedu.2023.104745) |
| **Animación o visualización dinámica** | Imágenes que cambian en el tiempo para mostrar un proceso; el aprendiz puede controlar el ritmo, pero no el modelo | [ten Voorde et al. (2024)](https://doi.org/10.1093/teamat/hrae007) |
| **Artículo interactivo** | Texto con figuras que el lector explora y manipula | [Hohman et al. (2020)](https://doi.org/10.23915/distill.00028) |

### Tipos de OVA por función pedagógica

La clasificación de la página semilla se mantiene. Cada tipo exige una actividad distinta del aprendiz:

- **Informativos:** presentan contenido sin actividades de evaluación explícitas.
- **Instructivos:** guían una actividad con retroalimentación hacia un objetivo.
- **Experimentales o de simulación:** permiten manipular variables de un fenómeno.
- **Evaluativos:** cuestionarios y ejercicios para medir lo aprendido.
- **Colaborativos:** espacios de construcción conjunta (foros, wikis, proyectos).

Una propuesta de clasificación de OVA interactivos está en la [Revista Virtual Universidad Católica del Norte](https://revistavirtual.ucn.edu.co/index.php/RevistaUCN/article/view/1389). Con la definición pedagógica, un objeto «informativo» puro queda en el límite: tiene contenido y contexto, pero su actividad es solo leer o mirar.

(estado)=
## Estado del conocimiento

### Cómo se hizo la búsqueda

Se buscó con 24 cadenas en OpenAlex, en español e inglés, casi todas desde 2023. Las cadenas, los criterios y los atajos están en `educacion/data/protocolo-ova.md`. También se consultaron la hoja Vigilancia-CTeI y la base RAG-GRD, pero ninguna tenía documentos sobre recursos educativos digitales. Las definiciones y los estándares se verificaron en la web.

> Identificados 535 424 (coincidencias en 24 cadenas de OpenAlex) → revisados por título 570 (522 únicos) → incluidos 28 de OpenAlex, leídos por su resumen, más 6 fuentes normativas o de referencia → **34 incluidos**, de ellos 26 publicados entre 2023 y 2026. La tabla completa está en `educacion/data/ova-fuentes.csv`.

### El concepto sobrevive, sobre todo en español

La etiqueta «objeto virtual de aprendizaje» es iberoamericana, y Colombia es su centro. En un análisis de 649 publicaciones sobre recursos educativos digitales y OVA indexadas entre 2000 y 2021, Colombia fue el país con mayor producción; la mayoría de los recursos se dirigían a estudiantes universitarios y pocos tenían rasgos de inclusión ([Gutiérrez González et al., 2023](https://doi.org/10.6018/rie.518741)). La búsqueda de este artículo confirma el patrón. La cadena en español devolvió cientos de trabajos de 2023 a 2026, casi todos del mismo tipo: el diseño de un OVA para una asignatura (sistema binario, microbiología, lectura, lengua de señas colombiana), con una evaluación de satisfacción y sin grupo de control. En inglés, *learning object* aparece sobre todo en estudios de repositorios, recomendadores, metadatos y generación automática.

La infraestructura técnica también sigue viva. El IEEE revisó el estándar LOM en 2020 y lo mantiene activo. El instrumento LORI, que mide la calidad de un objeto de aprendizaje, se tradujo y adaptó para Brasil ([Marcos et al., 2024](https://doi.org/10.24109/2176-6681.rbep.105.5651)). En un programa de posgrado de una universidad colombiana, docentes, tutores y técnicos concluyeron que estandarizar los OVA es difícil, y que para reutilizarlos tienen que poder adaptarse a cada grupo de estudiantes ([Ayala Doval y Gómez Zermeño, 2025](https://doi.org/10.33407/itlt.v59i3.1531)).

### Animar y hacer interactivo ayuda poco por sí solo

La pregunta sobre las ilustraciones animadas tiene una respuesta empírica larga.

- **Animación frente a imagen fija.** Dos metaanálisis encuentran una ventaja pequeña de la animación: d = 0,37 en [Höffler y Leutner (2007)](https://doi.org/10.1016/j.learninstruc.2007.09.013) y g = 0,226 en [Berney y Bétrancourt (2016)](https://doi.org/10.1016/j.compedu.2016.06.005). En el segundo, el efecto sube cuando la animación avanza sola (g = 0,309) y cuando la acompaña una narración (g = 0,336). Son estudios de antes de 2023, pero ninguno posterior los contradice.
- **Visualización dinámica con propósito.** En matemáticas, un metaanálisis de 14 estudios con 1 334 participantes halló un efecto medio a grande (g = 0,653) de las visualizaciones dinámicas de GeoGebra sobre el rendimiento ([Zhang et al., 2023](https://doi.org/10.1080/15391523.2023.2250886)). Allí la visualización suele ser parte de una tarea, no un adorno.
- **La interactividad no garantiza retención.** En un experimento con 622 personas sobre la incertidumbre de los modelos climáticos, un artículo interactivo y un video explicativo dieron la misma retención inmediata y a una semana, y el grado de interacción no se correlacionó con lo retenido. El video fue 29 % más eficiente en el tiempo ([Poehls et al., 2025](https://doi.org/10.1111/cgf.70129)). En un ensayo cruzado aleatorizado en un curso de psicología en línea, los videos interactivos H5P no cambiaron las notas, y la mayoría de los estudiantes apenas los usó ([Jacob y Centofanti, 2023](https://doi.org/10.1007/s12528-023-09361-6)).
- **Las animaciones también se malinterpretan.** Quince estudiantes universitarios que vieron animaciones de reacciones de óxido-reducción las leyeron a través de sus ideas previas, como que los iones siguen unidos en pares en la solución. Las animaciones no corrigieron esas ideas por sí solas ([Niyamae y Cheng, 2026](https://doi.org/10.1039/d5rp00192g)). Es un estudio cualitativo pequeño; sirve como advertencia, no como medida.

La teoría que ordena estos resultados es la del aprendizaje multimedia de Mayer. Tiene tres supuestos: canales separados para lo verbal y lo visual, capacidad limitada y procesamiento activo (seleccionar, organizar e integrar). Su revisión de 2024 los mantiene ([Mayer, 2024](https://doi.org/10.1007/s10648-023-09842-1)). De ahí sale la explicación de los resultados: una animación ayuda si dirige la atención a lo que cambia y no satura, y enseña solo si el aprendiz hace algo con lo que ve.

### Las simulaciones enseñan cuando hay una tarea alrededor

Las simulaciones tienen mejor evidencia que las animaciones, siempre que estén dentro de una actividad.

- En física, 202 estudiantes de secundaria aprendieron más combinando un experimento real y uno virtual que con el real solo, en cualquier orden ([Flegr et al., 2023](https://doi.org/10.1016/j.compedu.2023.104745)).
- En un experimento con 71 universitarios, explorar una simulación de transmisión de un virus **antes** de la explicación rindió menos de inmediato, pero mejoró la transferencia a un problema nuevo, de depredadores y presas ([Saba, Kapur y Roll, 2025](https://doi.org/10.1007/s11251-025-09726-7)). Es el mismo «fracaso productivo» que se discute en [El entrenador socrático](entrenador-socratico.md).

### El microaprendizaje recicla la idea del OVA

Una revisión sistemática de 40 estudios define el microaprendizaje como contenido breve y orientado a la acción para un objetivo específico, y halla efectos positivos sobre resultados cognitivos, de conducta y afectivos ([Monib et al., 2024](https://doi.org/10.1016/j.heliyon.2024.e41413)). Es, en lo esencial, un OVA de grano fino con otro nombre: unidad pequeña, objetivo declarado y uso autónomo. Esta lectura es una inferencia del autor, no una afirmación de la revisión.

### La IA cambia quién produce el objeto, no lo que lo hace educativo

- Una revisión sistemática de 31 estudios sobre materiales didácticos hechos con IA generativa encontró que predominan los textos y los modelos de lenguaje tipo ChatGPT. Reporta ahorro de tiempo y personalización, pero también problemas de calidad, de preparación docente y de ética, y algunos efectos negativos sobre el aprendizaje ([Nuryadin et al., 2026](https://doi.org/10.17275/per.26.27.13.2)).
- Los videos didácticos generados con IA alcanzan una calidad suficiente para usarse en clase, pero motivan menos y dan menos sensación de presencia que los producidos de forma tradicional. La revisión que lo concluye incluye 12 estudios y se publicó en un congreso ([Shu et al., 2025](https://doi.org/10.1109/cste64638.2025.11091997)).
- Un docente sin experiencia en programación construyó con IA una simulación de evolución en HTML5, con exportación de datos para evaluación formativa. Concluye que la supervisión humana y el conocimiento del tema siguen siendo indispensables, por los errores que reaparecen al iterar ([Williams, 2026](https://doi.org/10.1080/07380569.2026.2712289)). Es el caso más parecido a las ilustraciones de este portal.
- Con modelos de lenguaje y recuperación aumentada (RAG) se pueden generar preguntas de un curso con sus metadatos semánticos completos, listas para un modelo del estudiante ([Lohr et al., 2024](https://doi.org/10.1111/jcal.13101)). Es decir, la IA también puede producir la parte del OVA que nadie quiere escribir a mano: los metadatos.
- La IA generativa ya se usa para producir visualizaciones de muchos tipos, aunque la evaluación de su valor didáctico es todavía escasa ([Ye et al., 2024](https://doi.org/10.1016/j.visinf.2024.04.003)).

(perspectivas)=
## Perspectivas en contraste

### La postura técnica: un OVA es una pieza intercambiable

**Qué afirma.** El valor del objeto de aprendizaje está en poder describirlo, empaquetarlo, almacenarlo y combinarlo, como piezas de construcción. Es la tradición de ARIADNE, del LOM y de SCORM, que hoy continúan xAPI, cmi5 y LTI.

**Quién la sostiene.** Los comités de estándares (IEEE, 1EdTech) y la investigación sobre repositorios y recomendadores, que es la mayor parte de lo que aparece en inglés bajo *learning objects*.

**Con qué evidencia.** El estándar se mantiene (LOM 2020) y los repositorios siguen creciendo. Un ejemplo es el OVA de animación de [Braguez y Santos (2026)](https://journals.uab.pt/index.php/rcc/article/view/424), que combina contenido H5P en Moodle con un tablero alimentado por datos xAPI. Es nivel C: OpenAlex lo registra como versión enviada, sin confirmar la revisión por pares.

**Qué critica de las otras.** Un recurso sin metadatos ni empaquetado no se encuentra ni se reutiliza, por bueno que sea.

### La postura pedagógica: un OVA es una situación de aprendizaje

**Qué afirma.** Sin objetivo, actividad y contexto no hay objeto de aprendizaje, solo contenido. Es la definición de Chiappe y del MEN.

**Quién la sostiene.** La comunidad iberoamericana de tecnología educativa y la psicología del aprendizaje multimedia.

**Con qué evidencia.** La evidencia de la sección anterior: la animación sola aporta poco, y la tarea alrededor es la que explica los efectos.

**Qué critica de las otras.** El enfoque técnico produjo repositorios llenos de recursos que nadie reutiliza. La llamada **paradoja de la reutilización**, atribuida a David Wiley, lo resume: cuanto más descontextualizado es un objeto, más fácil es reutilizarlo y menos enseña; cuanto más contextualizado, más enseña y menos se reutiliza ([EduTech Wiki](https://edutechwiki.unige.ch/en/Learning_object); no se halló el texto original de Wiley, así que se cita por una fuente secundaria).

### La postura de lo abierto: lo que importa es poder adaptarlo

**Qué afirma.** La reutilización depende menos del diseño que de la licencia. Si el docente puede editar el recurso, la paradoja se disuelve, porque lo vuelve a contextualizar. Por eso el movimiento REA desplazó la conversación de los OVA hacia la apertura.

**Quién la sostiene.** La UNESCO (Recomendación de 2019) y la comunidad REA. Una revisión de revisiones contó 42 revisiones de literatura sobre REA, con calidad metodológica media baja, y vacíos en sostenibilidad y cooperación internacional ([Mishra, 2025](https://doi.org/10.55982/openpraxis.17.2.851)). Otra halló que las revisiones sistemáticas sobre REA hablan mucho de licencias y poco de los aspectos técnicos que permiten editar de verdad ([Sousa et al., 2023](https://doi.org/10.19173/irrodl.v24i3.7196)).

**Qué critica de las otras.** Un OVA bien diseñado y bien descrito, pero cerrado, no se puede adaptar.

### La postura constructivista: el OVA predefine demasiado

**Qué afirma.** El objeto de aprendizaje nació para transmitir contenido estructurado, y eso choca con el aprendizaje como participación y creación de conocimiento.

**Quién la sostiene.** [Dahl y Mørch (2025)](https://doi.org/10.1007/s10639-025-13636-z), que es la fuente crítica principal de esta revisión, comparan los principios clásicos de diseño de objetos de aprendizaje con tres metáforas del aprendizaje: adquisición, participación y creación de conocimiento. También revisan cómo encajan la IA simbólica, la IA generativa y la recuperación aumentada. Concluyen que algunas aplicaciones de IA refuerzan el aprendizaje predefinido y otras permiten diseños abiertos y colaborativos. En entrevistas, los docentes vuelven al modelo de transmisión cuando la tecnología los limita, aunque su teoría sea otra. Piden marcos de objetos de aprendizaje «pedagógicamente flexibles».

**Qué critica de las otras.** Tanto la postura técnica como buena parte de la producción iberoamericana tratan al estudiante como receptor.

### Lo bien sustentado y lo controvertido

- **Bien sustentado:** la animación sola tiene un efecto pequeño. La tarea, la guía y la narración explican la mayor parte del aprendizaje con recursos visuales. Los metadatos y las licencias determinan si un recurso se encuentra y se adapta.
- **Controvertido:** si «OVA» es todavía una categoría útil o solo una etiqueta regional, y si la IA hará los objetos más abiertos o más estandarizados.

(comparativo)=
## Análisis comparativo

### Criterios

Los mismos para todas las filas:
- **Qué lo define:** el rasgo sin el cual deja de ser lo que es.
- **Actividad:** si exige que el aprendiz haga algo más que mirar.
- **Evaluación:** si incluye cómo saber qué se aprendió.
- **Metadatos:** si se describe para encontrarlo y reutilizarlo.
- **Licencia:** si permite adaptarlo.
- **Evidencia de aprendizaje:** qué tan bien está demostrado que enseña.
- **Vigencia (2023-2026):** cuánto se investiga y usa hoy.

### Seis categorías frente a frente

| Categoría | Qué lo define | Actividad | Evaluación | Metadatos | Licencia | Evidencia de aprendizaje | Vigencia |
|---|---|---|---|---|---|---|---|
| OVA (Chiappe, MEN) | Propósito + contenido + actividad + contexto + metadatos | Sí, obligatoria | Sí, como parte del contexto | Sí, obligatorios | No la exige | Depende del diseño; casi toda es de satisfacción, sin control | Alta en Iberoamérica, baja como término en inglés |
| REA (UNESCO) | Licencia abierta | No la exige | No la exige | Recomendados | Sí, obligatoria | La de sus contenidos; 42 revisiones, calidad media baja | Alta |
| Microaprendizaje | Brevedad + objetivo específico | Casi siempre | A veces | No los exige | No la exige | Positiva en 40 estudios revisados | Alta |
| Simulación interactiva | Modelo que el aprendiz manipula | Sí | Si hay tarea | Variable | Variable (PhET es abierta) | Positiva cuando hay guía o tarea | Alta |
| Animación o ilustración interactiva | Proceso que se muestra por pasos | Control del ritmo | No | No | Variable | Pequeña sin tarea (g ≈ 0,2 a 0,4) | Alta, y más barata con IA |
| Material hecho con IA | Quién lo produce | Variable | Variable | Puede generarlos | Variable | Escasa y mixta | Creciente |

### Las tres ilustraciones del portal, con los criterios de la definición de trabajo

| Componente | Cafetera de goteo (Colorfigures) | Cosechador de agua del aire | Perro robot ElectroPup |
|---|---|---|---|
| Propósito educativo declarado | No: es una demostración de estilo | Implícito (explicar el ciclo), no escrito como objetivo | Implícito (explicar la marcha), no escrito como objetivo |
| Contenido | Sí: proceso en 5 pasos | Sí: ciclo en 5 pasos, con fuente revisada por pares | Sí: marcha en pasos, con parámetros del código fuente |
| Actividad del aprendiz | Botones de paso y un control deslizante | Botones de paso y «Reproducir ciclo» | Botones de paso y «Reproducir»; la animación calcula la cinemática pero el aprendiz no cambia variables |
| Evaluación o retroalimentación | No | No | No |
| Contexto (a quién va, cómo se usa, límites) | Pie de figura con créditos | Pie de figura con límites («no está a escala», «porcentajes ilustrativos») y lo no verificado | Pie de figura con límites y lista de lo no verificado |
| Metadatos | Solo el título del HTML | Título y descripción accesible (`aria-label`) | Título y descripción accesible (`aria-label`) |
| Licencia que permita adaptarla | Obra de terceros, no declarada aquí | No declarada | No declarada (el repositorio de origen tampoco la declara) |
| Autocontenida y reutilizable | Sí: un HTML para iframe | Sí: un HTML, abre un paso con `#step=N` | Sí: un HTML, abre un paso con `#step=N` |

**Lectura de la matriz.** Con la definición amplia de Wiley o del IEEE, las tres son objetos de aprendizaje. Con la definición pedagógica que se usa en Colombia, ninguna es un OVA completo: son **contenidos** de alta calidad, autocontenidos y reutilizables, que cumplen 3 de los 7 componentes (contenido, contexto y, de forma mínima, metadatos). Les faltan los otros cuatro: objetivo escrito, actividad con propósito, evaluación y licencia. El cosechador y el robot están más cerca que la cafetera, porque declaran sus fuentes y sus límites, que es parte del contexto.

### Compromisos

Hay dos compromisos. El primero: cada componente que se añade para hacerla OVA (objetivo, preguntas, evaluación) ata la ilustración a un público y le resta reutilización. Es la paradoja de la reutilización en pequeño. La salida práctica es separar las capas: la ilustración queda como un contenido abierto y reutilizable, y el OVA es una envoltura delgada que la usa. El segundo: la IA abarata el contenido, pero no la actividad ni la evaluación, que son las que enseñan.

(sintesis)=
## Síntesis crítica

**Respuesta a la pregunta.** Un OVA es un recurso digital con propósito educativo que reúne contenido, actividad y contexto, y se describe con metadatos para reutilizarlo. El concepto **sigue vigente, pero ya no está solo**: en Iberoamérica se usa y se investiga mucho, y la infraestructura de metadatos se mantiene, pero sus rasgos se repartieron entre 4 vecinos más visibles. La apertura la reclaman los REA, la granularidad el microaprendizaje, la interacción las simulaciones y la producción la IA. Lo que ninguno de esos vecinos reemplaza es la exigencia central de la definición colombiana: que el recurso traiga consigo la actividad y el contexto que lo hacen enseñar. La evidencia de 2023 a 2026 respalda esa exigencia: animar, hacer interactivo o producir con IA no basta. Esta conclusión tiene confianza media: la teoría y los metaanálisis son sólidos, pero los estudios de 2023 a 2026 son pocos por categoría y muchos se leyeron solo por su resumen.

**Sobre las animaciones.** Las ilustraciones interactivas son objetos de aprendizaje en sentido amplio y contenidos de OVA en sentido estricto. Pasar de una cosa a la otra no exige rehacerlas, sino envolverlas (ver «Implicaciones y uso»).

**Consensos.**
- La animación sola tiene un efecto pequeño. Mejora con narración, con control del ritmo y, sobre todo, con una tarea.
- Las simulaciones enseñan cuando hay guía o una secuencia pensada.
- Sin metadatos ni licencia, un recurso no se reutiliza.

**Controversias.**
- Si el término OVA aporta algo que «recurso educativo abierto con actividad» no diga ya.
- Si los objetos de aprendizaje empujan hacia la transmisión o pueden sostener aprendizaje constructivo ([Dahl y Mørch, 2025](https://doi.org/10.1007/s10639-025-13636-z)).

**Incertidumbres y vacíos.**
- Casi no hay estudios con grupo de control sobre OVA en Colombia: la producción abunda, pero se evalúa con encuestas de satisfacción.
- No se encontró ningún estudio que evalúe el aprendizaje con ilustraciones o simulaciones hechas por IA frente a las hechas a mano.
- La evidencia sobre la educación para desastres viene sobre todo del área de la salud y de Asia (ver «Implicaciones y uso»).

**Preguntas abiertas.**
- ¿Puede la IA generar la envoltura del OVA (objetivo, preguntas, metadatos) con la misma calidad que el contenido?
- ¿Mejora la interacción el aprendizaje en ilustraciones de mecanismos, o solo el tiempo de uso?

**Límites de esta búsqueda.**
- Un solo revisor, una sola base bibliográfica y lectura por resumen.
- Literatura gris (MEN, Colombia Aprende) no hallada en línea.
- La definición del MEN se toma de Chiappe (2009), que la presenta como base de la propuesta nacional.

(implicaciones)=
## Implicaciones y uso

### Guía de decisión

| Si necesitas… | Usa… | Porque… |
|---|---|---|
| Mostrar un mecanismo o un proceso (cómo funciona una máquina, cómo avanza una creciente) | Una ilustración por pasos con narración breve | La animación ayuda más cuando señala lo que cambia y se acompaña de texto o voz |
| Que el aprendiz entienda relaciones entre variables | Una simulación con una tarea de predicción o exploración | Las simulaciones enseñan con guía; explorar antes de la explicación favorece la transferencia |
| Que otros docentes lo usen y lo adapten | Un REA con licencia abierta y metadatos | La reutilización depende de poder editarlo y encontrarlo |
| Que cuente como OVA en una institución colombiana | Contenido + actividad + evaluación + contexto + metadatos | Es la definición del MEN |
| Producir rápido con IA | IA para el contenido y los metadatos; revisión humana del contenido y diseño humano de la actividad | La IA abarata la producción; la calidad y la actividad siguen requiriendo a alguien que sepa del tema |

### Cómo convertir una ilustración interactiva en OVA (propuesta propia)

Son siete componentes, en una envoltura que no toca el HTML de la ilustración:

1. **Objetivo escrito.** Una frase con verbo observable: «Al terminar, podrás explicar por qué el cosechador produce agua de noche y la libera de día».
2. **Pregunta de predicción antes de ver.** «¿En qué momento del día crees que el material atrapa el agua?». Pone a trabajar las ideas previas, que de otro modo filtran lo que se ve (ver el caso de las animaciones de óxido-reducción).
3. **Preguntas de autoexplicación por paso**, usando el ancla `#step=N` que ya tienen las figuras.
4. **Autoevaluación con retroalimentación:** tres a cinco preguntas, con la explicación de cada respuesta.
5. **Guía de uso:** a quién va, conocimientos previos, tiempo estimado y límites de la figura (ya están en el pie).
6. **Metadatos mínimos** en el front matter o en un JSON junto al HTML: título, descripción, palabras clave, idioma, nivel, autor, fecha, requisitos técnicos, licencia y fuentes. Son un subconjunto de LOM o Dublin Core. La IA puede redactarlos; alguien los revisa.
7. **Licencia abierta** para lo propio (p. ej. CC BY 4.0), declarando aparte lo que es de terceros. La cafetera de Colorfigures no se puede envolver como OVA propio sin permiso de su autora.

El portal ya tiene el mecanismo para publicar la envoltura: un `_<slug>-ova.html` montado como iframe, como el de [El entrenador socrático](entrenador-socratico.md).

### Para la gestión del riesgo de desastres

- Una revisión de alcance de 16 estudios, con 1 744 participantes (sobre todo de salud), muestra que la gamificación se usa cada vez más en la educación para desastres ([Bai et al., 2024](https://doi.org/10.2196/64939)). Otra, de 46 estudios sobre educación a distancia en preparación para desastres, halló que la simulación es el método más usado ([Bosak et al., 2023](https://doi.org/10.4103/jehp.jehp_1721_22)).
- La búsqueda en la hoja Vigilancia-CTeI no encontró producción colombiana sobre OVA para la gestión del riesgo. Es un vacío y a la vez una oportunidad: los mecanismos de amenaza (crecientes, deslizamientos, sismos, tsunamis) son exactamente el tipo de proceso que una ilustración por pasos explica bien. Esto es una inferencia del autor.
- Para la UNGRD o una secretaría de educación, lo que sostiene un programa no es el número de animaciones, sino que cada una tenga actividad, evaluación, metadatos y licencia abierta. Así un docente de otro municipio la encuentra y la adapta.

(recursos)=
## Recursos y ruta de aprendizaje

| Recurso | Autor o productor | Tipo | Nivel (A/B/C) | Para qué sirve | Acceso | Verificado |
|---|---|---|---|---|---|---|
| [Acerca de lo pedagógico en los objetos de aprendizaje](https://doi.org/10.4067/s0718-07052009000100016) | Chiappe (2009) | Artículo | B | La definición colombiana, explicada componente por componente | Abierto | 2026-12-11 |
| [IEEE 1484.12.1-2020 (LOM)](https://standards.ieee.org/ieee/1484.12.1/7699/) | IEEE LTSC | Estándar | A | Esquema de metadatos de objetos de aprendizaje | De pago | 2026-12-11 |
| [Recomendación sobre los REA](https://www.unesco.org/en/legal-affairs/recommendation-open-educational-resources-oer) | UNESCO (2019) | Norma internacional | A | Definición y política de recursos educativos abiertos | Abierto | 2026-12-11 |
| [The Past, Present, and Future of the Cognitive Theory of Multimedia Learning](https://doi.org/10.1007/s10648-023-09842-1) | Mayer (2024) | Revisión | A | Por qué una animación ayuda o no | Abierto | 2026-12-11 |
| [Does animation enhance learning?](https://doi.org/10.1016/j.compedu.2016.06.005) | Berney y Bétrancourt (2016) | Metaanálisis | A | Cuánto ayuda la animación y cuándo más | Abierto (repositorio) | 2026-12-11 |
| [Tensions between learning objects and constructivism](https://doi.org/10.1007/s10639-025-13636-z) | Dahl y Mørch (2025) | Artículo | B | La crítica actual al concepto y el papel de la IA | Abierto | 2026-12-11 |
| [A Review of Reviews on OER](https://doi.org/10.55982/openpraxis.17.2.851) | Mishra (2025) | Revisión terciaria | A | Mapa de lo que se sabe sobre REA | Abierto | 2026-12-11 |
| [Análisis de la producción científica sobre RED y OVA](https://doi.org/10.6018/rie.518741) | Gutiérrez González et al. (2023) | Bibliometría | B | El panorama iberoamericano y el lugar de Colombia | Abierto | 2026-12-11 |
| [Guía para el diseño de objetos virtuales de aprendizaje](http://www.scielo.org.co/scielo.php?script=sci_arttext&pid=S1900-65862016000200008) | SciELO Colombia (2016) | Guía | B | Diseño paso a paso | Abierto | 2026-12-11 |
| [OVA, Ávaco](https://avaco.unibague.edu.co/creacion/objetos-virtuales-de-aprendizaje) | Universidad de Ibagué | Guía institucional | C | Ejemplo de proceso de producción universitario | Abierto | 2026-12-11 |
| [OVA: qué son y cómo crearlos](https://beeznest.com/es/2025/08/12/objetos-virtuales-aprendizaje-ova-educacion-digital) | BeezNest (2025) | Blog | C | Introducción práctica | Abierto | 2026-12-11 |
| [PhET](https://phet.colorado.edu/es/) | Universidad de Colorado | Simulaciones abiertas | B | Ejemplo de referencia de simulación con guías docentes | Abierto | 2026-12-11 |
| [MIT BLOSSOMS](https://web.mit.edu/blossoms/) | MIT | Videolecciones activas | B | Video corto + ejercicios en clase + guía docente | Abierto | 2026-12-11 |
| [MIT OpenCourseWare](https://ocw.mit.edu/) | MIT | Cursos abiertos | B | Conjuntos de recursos organizados como curso | Abierto | 2026-12-11 |
| [OpenLearn](https://www.open.edu/openlearn/) | Open University | Unidades de curso abierto | B | Módulos reutilizables | Abierto | 2026-12-11 |
| [MERLOT](https://www.merlot.org/) | MERLOT | Repositorio con revisión por pares | B | Buscar OVA evaluados para educación superior | Abierto | 2026-12-11 |
| [Learning Resource Exchange](https://lreforschools.eun.org/) | European Schoolnet | Agregador de metadatos (cerrado) | B | Caso histórico de federación de metadatos; el portal se cerró y los metadatos se entregan a pedido | Cerrado | 2026-12-11 |
| [Europeana en la LRE](https://pro.europeana.eu/post/introducing-europeana-to-the-learning-resource-exchange) | Europeana | Colecciones patrimoniales | C | Patrimonio cultural como recurso educativo | Abierto | 2026-12-11 |
| [La experiencia ARIADNE](https://www.researchgate.net/publication/221549663_How_to_Share_and_Reuse_Learning_Resources_The_ARIADNE_Experience) | ARIADNE | Artículo histórico | B | El origen europeo de los repositorios federados y del LOM | Abierto (ResearchGate) | 2026-12-11 |
| [Infraestructura de ARIADNE](https://www.researchgate.net/publication/232639855_The_Ariadne_Infrastructure_for_Managing_and_Storing_Metadata) | ARIADNE | Artículo histórico | B | Cómo se almacenan y gestionan los metadatos | Abierto (ResearchGate) | 2026-12-11 |

**Ruta de aprendizaje**

1. **Empieza aquí.** Lee la definición de Chiappe (2009) y compárala con la de la UNESCO para los REA. Objetivo: distinguir OVA, REA y RED. Unos 45 minutos.
2. **Fundamentos.** Lee la revisión de Mayer (2024). Objetivo: entender por qué una animación sola enseña poco. Una hora.
3. **Estado del arte.** Lee a Dahl y Mørch (2025) y la revisión de revisiones de Mishra (2025). Objetivo: ver las tensiones actuales del concepto. Dos horas.
4. **Profundiza.** Toma una ilustración de [Ilustraciones](../ciencia-datos/ilustraciones.md) y aplícale los siete componentes de «Implicaciones y uso». Revisa la calidad con el instrumento LORI ([Marcos et al., 2024](https://doi.org/10.24109/2176-6681.rbep.105.5651)). Medio día.

**Ver también:**
- [El entrenador socrático](entrenador-socratico.md), con un OVA de práctica y la evidencia sobre el esfuerzo al aprender, que es lo que la actividad de un OVA debe provocar.
- [Ilustraciones](../ciencia-datos/ilustraciones.md), con las figuras que se analizan aquí y el *prompt* para hacerlas.
- [Docencia y educación](docenciaeducacion.md).

(conclusiones)=
## Conclusiones

Un OVA, en la definición que se usa en Colombia, es más que un recurso digital: es un recurso con propósito, actividad, contexto y metadatos. Con esa definición, el concepto sigue vigente, aunque sus funciones se repartieron entre los recursos educativos abiertos, el microaprendizaje, las simulaciones y la producción con IA. La evidencia reciente confirma, con confianza media, la idea central de la definición: lo que enseña no es la animación ni la interacción, sino la tarea que el aprendiz hace con ellas. Las ilustraciones interactivas del portal son contenidos de buena calidad y objetos de aprendizaje en sentido amplio. Para ser OVA les faltan un objetivo, una actividad, una evaluación, metadatos y una licencia, y todo eso se puede añadir en una envoltura sin rehacerlas. Quedan abiertas dos preguntas: si la IA puede producir bien esa envoltura, y si la interacción mejora de verdad el aprendizaje en ilustraciones de mecanismos.

(referencias)=
## Referencias

- Ayala Doval, M. M. y Gómez Zermeño, M. G. (2025). Selection and quality of learning objects. Are they usable and reusable? *Information Technologies and Learning Tools*. [https://doi.org/10.33407/itlt.v59i3.1531](https://doi.org/10.33407/itlt.v59i3.1531)
- Bai, S., Zeng, H., Zhong, Q., Shen, Y. et al. (2024). Application of gamification teaching in disaster education: Scoping review. *JMIR Serious Games*. [https://doi.org/10.2196/64939](https://doi.org/10.2196/64939)
- Berney, S. y Bétrancourt, M. (2016). Does animation enhance learning? A meta-analysis. *Computers & Education*, 101, 150-167. [https://doi.org/10.1016/j.compedu.2016.06.005](https://doi.org/10.1016/j.compedu.2016.06.005)
- Bosak, S., Namaky, A., Aghababaeian, H., Bazyar, J. et al. (2023). Applied distance learning methods in disaster preparedness: A systematic review. *Journal of Education and Health Promotion*. [https://doi.org/10.4103/jehp.jehp_1721_22](https://doi.org/10.4103/jehp.jehp_1721_22)
- Braguez, J. y Santos, A. (2026). Animation learning object: An interactive approach using digital storytelling and serious games techniques. *Revista de Ciências da Computação* (Universidade Aberta). Versión enviada según OpenAlex. [https://journals.uab.pt/index.php/rcc/article/view/424](https://journals.uab.pt/index.php/rcc/article/view/424)
- Chiappe Laverde, A. (2009). Acerca de lo pedagógico en los objetos de aprendizaje: reflexiones conceptuales hacia la construcción de su estructura teórica. *Estudios Pedagógicos*, 35(1), 261-272. [https://doi.org/10.4067/s0718-07052009000100016](https://doi.org/10.4067/s0718-07052009000100016)
- Dahl, J. E. y Mørch, A. I. (2025). A theoretical and empirical analysis of tensions between learning objects and constructivism. *Education and Information Technologies*. [https://doi.org/10.1007/s10639-025-13636-z](https://doi.org/10.1007/s10639-025-13636-z)
- EduTech Wiki (s. f.). *Learning object*. Universidad de Ginebra. [https://edutechwiki.unige.ch/en/Learning_object](https://edutechwiki.unige.ch/en/Learning_object)
- Flegr, S., Kühn, J. y Scheiter, K. (2023). When the whole is greater than the sum of its parts: Combining real and virtual experiments in science education. *Computers & Education*. [https://doi.org/10.1016/j.compedu.2023.104745](https://doi.org/10.1016/j.compedu.2023.104745)
- Gutiérrez González, C., Montero Caicedo, L. L., Espitia Maldonado, L. y Torres Cubillos, Y. (2023). Análisis de la producción científica relacionada con Recursos Educativos Digitales (RED) y Objetos Virtuales de Aprendizaje (OVA), entre 2000-2021. *Revista de Investigación Educativa*. [https://doi.org/10.6018/rie.518741](https://doi.org/10.6018/rie.518741)
- Höffler, T. N. y Leutner, D. (2007). Instructional animation versus static pictures: A meta-analysis. *Learning and Instruction*. [https://doi.org/10.1016/j.learninstruc.2007.09.013](https://doi.org/10.1016/j.learninstruc.2007.09.013)
- Hohman, F., Conlen, M., Heer, J. y Chau, D. H. (2020). Communicating with interactive articles. *Distill*. [https://doi.org/10.23915/distill.00028](https://doi.org/10.23915/distill.00028)
- IEEE (2020). *IEEE 1484.12.1-2020, Standard for Learning Object Metadata*. [https://standards.ieee.org/ieee/1484.12.1/7699/](https://standards.ieee.org/ieee/1484.12.1/7699/)
- Jacob, T. T. y Centofanti, S. A. (2023). Effectiveness of H5P in improving student learning outcomes in an online tertiary education setting. *Journal of Computing in Higher Education*. [https://doi.org/10.1007/s12528-023-09361-6](https://doi.org/10.1007/s12528-023-09361-6)
- Lohr, D., Berges, M., Chugh, A. y Kohlhase, M. et al. (2024). Leveraging large language models to generate course-specific semantically annotated learning objects. *Journal of Computer Assisted Learning*. [https://doi.org/10.1111/jcal.13101](https://doi.org/10.1111/jcal.13101)
- Marcos, L., Puricelli, M. A. N. y Grosseman, S. (2024). Adaptação transcultural do Learning Object Review Instrument para o uso no Brasil. *Revista Brasileira de Estudos Pedagógicos*. [https://doi.org/10.24109/2176-6681.rbep.105.5651](https://doi.org/10.24109/2176-6681.rbep.105.5651)
- Mayer, R. E. (2024). The past, present, and future of the cognitive theory of multimedia learning. *Educational Psychology Review*. [https://doi.org/10.1007/s10648-023-09842-1](https://doi.org/10.1007/s10648-023-09842-1)
- Mishra, S. (2025). A review of reviews on open educational resources. *Open Praxis*. [https://doi.org/10.55982/openpraxis.17.2.851](https://doi.org/10.55982/openpraxis.17.2.851)
- Monib, W. K., Qazi, A. y Apong, R. A. A. H. M. et al. (2024). Microlearning beyond boundaries: A systematic review and a novel framework for improving learning outcomes. *Heliyon*. [https://doi.org/10.1016/j.heliyon.2024.e41413](https://doi.org/10.1016/j.heliyon.2024.e41413)
- Niyamae, A. N. y Cheng, M. M. W. (2026). Why learning redox is difficult even with animations: Students' adherence to cognitive resources. *Chemistry Education Research and Practice*. [https://doi.org/10.1039/d5rp00192g](https://doi.org/10.1039/d5rp00192g)
- Nuryadin, A., Karlimah, K. y Nugraha, M. R. (2026). Generative artificial intelligence in education: A systematic literature review on instructional materials development. *Participatory Educational Research*. [https://doi.org/10.17275/per.26.27.13.2](https://doi.org/10.17275/per.26.27.13.2)
- Poehls, J., Meuschke, M., Carvalhais, N. y Lawonn, K. (2025). Either or: Interactive articles or videos for climate science communication. *Computer Graphics Forum*. [https://doi.org/10.1111/cgf.70129](https://doi.org/10.1111/cgf.70129)
- Saba, J., Kapur, M. y Roll, I. (2025). Learning about multivariable causality with interactive simulations: Exploration before instruction may hurt immediate gains but benefits transfer. *Instructional Science*. [https://doi.org/10.1007/s11251-025-09726-7](https://doi.org/10.1007/s11251-025-09726-7)
- Shu, J., Kou, H., Zhang, J. y Zhang, T. (2025). AI-generated instructional videos: A systematic review of learning impacts, applications, and research perspectives. *International Conference on Computer Science and Technologies in Education (CSTE)*. [https://doi.org/10.1109/cste64638.2025.11091997](https://doi.org/10.1109/cste64638.2025.11091997)
- Sousa, L., Pedro, L. F. M. G. y Santos, C. (2023). A systematic review of systematic reviews on open educational resources: An analysis of the legal and technical openness. *The International Review of Research in Open and Distributed Learning*, 24(3). [https://doi.org/10.19173/irrodl.v24i3.7196](https://doi.org/10.19173/irrodl.v24i3.7196)
- ten Voorde, A., Piroi, M. y Bos, R. (2024). A taxonomy of didactic roles of dynamic visualization in animated mathematics videos. *Teaching Mathematics and its Applications*. [https://doi.org/10.1093/teamat/hrae007](https://doi.org/10.1093/teamat/hrae007)
- UNESCO (2019). *Recomendación sobre los Recursos Educativos Abiertos (REA)*. [https://www.unesco.org/en/legal-affairs/recommendation-open-educational-resources-oer](https://www.unesco.org/en/legal-affairs/recommendation-open-educational-resources-oer)
- Veytia Bucheli, M. G., Lara Villanueva, R. S. y García Robelo, O. (2026). Objetos virtuales de aprendizaje en la educación superior. *Eikasía Revista de Filosofía*. [https://doi.org/10.57027/eikasia.79.2536](https://doi.org/10.57027/eikasia.79.2536)
- Wiley, D. A. (2000). Connecting learning objects to instructional design theory: A definition, a metaphor, and a taxonomy. En D. A. Wiley (Ed.), *The Instructional Use of Learning Objects*. [https://reusability.org/read/chapters/wiley.doc](https://reusability.org/read/chapters/wiley.doc)
- Williams, A. E. (2026). Human-artificial intelligence collaboration for the design of interactive simulations for formative assessment in STEM education. *Computers in the Schools*. [https://doi.org/10.1080/07380569.2026.2712289](https://doi.org/10.1080/07380569.2026.2712289)
- Ye, Y., Hao, J., Hou, Y. y Wang, Z. et al. (2024). Generative AI for visualization: State of the art and future directions. *Visual Informatics*. [https://doi.org/10.1016/j.visinf.2024.04.003](https://doi.org/10.1016/j.visinf.2024.04.003)
- Zhang, Y., Wang, P., Jia, W. y Zhang, A. et al. (2023). Dynamic visualization by GeoGebra for mathematics learning: A meta-analysis of 20 years of research. *Journal of Research on Technology in Education*. [https://doi.org/10.1080/15391523.2023.2250886](https://doi.org/10.1080/15391523.2023.2250886)

:::{note} Registro de actualización
:class: dropdown

| Fecha | Cambio | Alcance |
|---|---|---|
| 2026-12-11 | Resumen visual de 7 cajas (generador en `educacion/data/ova/resumen_visual/`) y pódcast de 11 minutos, con guion revisado contra el texto. En «Análisis comparativo» se explicitan los 3 de 7 componentes que cumplen las ilustraciones. | Complementos |
| 2026-12-11 | Learning Resource Exchange: el portal `lre.eun.org` no responde y European Schoolnet anuncia que el servicio terminó; se conserva como caso histórico con su página de aviso. | Recursos |
| 2026-12-11 | Convertido a estructura KN-REV a partir de la página migrada de MR-Web (definición, LOM/SCORM/ARIADNE, tipos por función y repositorios, conservados en «Fundamentos» y «Recursos»). Búsqueda nueva 2023-2026 y análisis de las ilustraciones de `ciencia-datos/ilustraciones.md`. La versión anterior queda en `_archivo/educacion/`. | Completo |

**Uso de IA:** Claude (Opus 5.5, 2026-12-11) hizo la búsqueda en OpenAlex, la verificación de definiciones y la redacción a partir de la pregunta y el esquema que eligió el autor, y el resumen visual. Gemini (gemini-flash-latest) escribió el borrador del guion del pódcast y lo grabó; Claude lo corrigió contra el artículo. Requiere verificación humana de: las cifras tomadas solo de resúmenes (todas salvo Chiappe, 2009), el estado editorial de Braguez y Santos (2026) y la descripción de las tres ilustraciones.
:::
