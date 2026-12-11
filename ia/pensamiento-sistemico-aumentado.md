---
title: "Pensamiento sistémico aumentado por IA"
subtitle: "Qué sostiene la idea de que la IA generativa amplía la capacidad de pensar en sistemas, y cuándo la degrada"
author: "Mauricio Romero Torres"
date: 2026-12-09
date-modified: 2026-12-09
lang: es
icono: network
keywords: [pensamiento sistémico, IA generativa, aumento cognitivo, mente extendida, diagramas causales, descarga cognitiva, riesgo sistémico]
kn:
  tipo: REV
  pregunta: "¿Qué marcos teóricos y qué evidencia sostienen que la IA generativa amplía la capacidad de una persona para pensar sistémicamente, y bajo qué condiciones la amplía o la degrada?"
  proposito: "Afinar y fundamentar el concepto de pensamiento sistémico aumentado por IA, y derivar condiciones de uso para el trabajo en gestión del riesgo y en CTeI."
  audiencia: "Profesionales e investigadores en gestión del riesgo de desastres y gestión de CTeI"
  nivel: avanzado
  alcance: "Mundo; teoría desde 1960; evidencia sobre IA generativa de 2022 a 2026"
  estado: borrador
  fuentes-verificadas: 2026-12-09
  metodo-busqueda: "Revisión narrativa con búsqueda documentada (solo OpenAlex)"
  hermanos: []
---

<div class="pod-lugar pod-src-pensamiento-sistemico-aumentado"></div>

:::{note} Ficha del artículo
**Tipo:** KN-REV · Revisión de conocimiento · **Nivel:** avanzado · **Estado:** borrador

**Pregunta central:** ¿Qué marcos teóricos y qué evidencia sostienen que la IA generativa amplía la capacidad de una persona para pensar sistémicamente, y bajo qué condiciones la amplía o la degrada?

**Resumen:** La IA generativa no piensa sistémicamente por una persona, pero reduce el costo de integrar disciplinas, fuentes y datos, y eso hace practicable el pensamiento sistémico a una escala que antes exigía un equipo. La revisión de 46 fuentes de OpenAlex muestra ganancias de productividad bien documentadas en tareas dentro de la «frontera» de la IA. También muestra pérdidas cuando la tarea cae fuera de ella, cuando se delega la decisión o cuando la confianza en la herramienta desplaza la verificación. Los modelos de lenguaje recuperan parte de la estructura causal de un texto, pero por sí solos no hacen análisis sistémico. Se propone definir el concepto por tres condiciones: la IA integra, la persona estructura y la persona verifica.

**Fuentes verificadas el:** 2026-12-09 · **Palabras clave:** pensamiento sistémico, IA generativa, aumento cognitivo, mente extendida, diagramas causales, descarga cognitiva
:::

<div class="rv-lugar rv-src-pensamiento-sistemico-aumentado"></div>

(introduccion)=
## Introducción

Los problemas que interesan a la gestión del riesgo de desastres y a la política de ciencia son, en el sentido de [Rittel y Webber (1973)](https://doi.org/10.1007/bf01405730), problemas perversos. No tienen una formulación definitiva, cada solución cambia el problema y sus causas atraviesan disciplinas. El riesgo sistémico agrava esta condición: según [Renn et al. (2022)](https://doi.org/10.1111/risa.13657), se caracteriza por alta complejidad, incertidumbres múltiples, ambigüedad y efectos que transgreden el sistema donde se originan. El [Informe de Evaluación Global 2019 de UNDRR](https://doi.org/10.18356/f4ae4888-en) puso esa noción en el centro de la reducción del riesgo. Comprender estos problemas exige conectar conocimiento de muchos campos, y esa conexión ha sido siempre cara en tiempo, lectura y coordinación.

La IA generativa cambió ese costo. Una persona puede hoy leer, resumir, cruzar y reorganizar en horas lo que antes le llevaba semanas. De esa experiencia nace la idea que este artículo examina: que la IA potencia una forma de trabajar que el autor llama **pensamiento sistémico aumentado por IA**. La pregunta es si el nombre está justificado, qué lo sostiene y qué lo amenaza:

> ¿Qué marcos teóricos y qué evidencia sostienen que la IA generativa amplía la capacidad de una persona para pensar sistémicamente, y bajo qué condiciones la amplía o la degrada?

**Alcance.** Teoría del pensamiento sistémico y del aumento cognitivo desde 1960, y evidencia empírica sobre IA generativa publicada entre noviembre de 2022 y diciembre de 2026. El foco es el trabajo individual de conocimiento, no la automatización de organizaciones ni la IA como sistema de control.

**Método.** Es una revisión narrativa con búsqueda documentada, hecha por un solo autor con apoyo de IA, sin doble tamizaje. Por decisión del autor se usó **solo OpenAlex**. El protocolo, las cadenas y el embudo están en la sección «Estado del conocimiento» y en los archivos de datos del artículo.

**Sobre el término.** El 2026-12-09 se buscaron en títulos y resúmenes de OpenAlex las frases «augmented systems thinking», «AI-augmented systems thinking» y «pensamiento sistémico aumentado». La primera devolvió 3 registros, ninguno de los cuales lo define como concepto; las otras dos, ninguno. Hasta donde alcanza esta búsqueda, el término es una **propuesta propia**. Se apoya en dos tradiciones que sí están establecidas y que se presentan a continuación.

(fundamentos)=
## Fundamentos conceptuales

### Pensamiento sistémico

No hay una definición única de pensamiento sistémico. [Monat y Gannon (2015)](https://openalex.org/W1008973256) revisaron la literatura y concluyeron que es a la vez una perspectiva, un lenguaje y un conjunto de herramientas. Lo caracterizan por oposición al pensamiento lineal: reconoce que los patrones recurrentes nacen de estructuras sistémicas, que esas estructuras nacen de modelos mentales y que el comportamiento deriva de la estructura. Sus herramientas incluyen bucles causales con retroalimentación y retardos, diagramas de stocks y flujos, gráficos de comportamiento en el tiempo y modelos de dinámica de sistemas.

[Arnold y Wade (2015)](https://doi.org/10.1016/j.procs.2015.03.050) propusieron una definición que integra los componentes recurrentes de la literatura, derivada de aplicar el pensamiento sistémico a sí mismo. Su argumento central es útil aquí: un conjunto de habilidades sueltas no basta; el pensamiento sistémico es un sistema de habilidades que se usan juntas para identificar y comprender sistemas, predecir su comportamiento y modificarlos. [Cabrera, Colosi y Lobdell (2008)](https://doi.org/10.1016/j.evalprogplan.2007.12.001) lo reducen a cuatro operaciones cognitivas, conocidas como DSRP: distinguir, organizar en sistemas y partes, relacionar y tomar perspectivas.

Las tradiciones difieren en énfasis:

- **Dinámica de sistemas.** Forrester y [Sterman (2000)](https://openalex.org/W2988934653) modelan stocks, flujos, retroalimentaciones y retardos, y simulan.
- **Organizaciones que aprenden.** [Senge (1990)](https://openalex.org/W3093012486) hace del pensamiento sistémico la «quinta disciplina» de las organizaciones.
- **Sistemas blandos.** [Checkland (1981)](https://openalex.org/W1492856410) trata los sistemas como construcciones para aprender sobre situaciones problemáticas, no como objetos del mundo.
- **Puntos de apalancamiento.** [Meadows (1999, reeditado en 2012)](https://doi.org/10.4324/9781849773386-15) ordena los lugares donde intervenir un sistema, desde los parámetros hasta los paradigmas.

Una revisión en español de esta trayectoria es la de [Salazar-Guamán (2024)](https://doi.org/10.33386/593dp.2024.3.2352).

:::{important} Lo que no es pensamiento sistémico
Conectar muchos temas no es, por sí solo, pensar sistémicamente. Lo que distingue al pensamiento sistémico en todas las definiciones revisadas es que hace explícita la **estructura**: relaciones causales con signo, bucles de retroalimentación, retardos, límites del sistema y puntos donde intervenir. Un mapa de asociaciones sin esa estructura es integración de conocimiento, no análisis sistémico.
:::

El pensamiento sistémico es además difícil para las personas. En el inventario de «dinámica de la bañera», [Booth Sweeney y Sterman (2000)](https://doi.org/10.1002/sdr.198) encontraron que estudiantes de posgrado con alta formación cuantitativa fallaban en relacionar stocks y flujos en problemas simples. [Richmond (1993)](https://doi.org/10.1002/sdr.4260090203) ya había descrito el pensamiento sistémico como un conjunto de habilidades que hay que entrenar. Esta dificultad importa: si la IA aporta algo, no será resolver lo que a las personas les cuesta, sino liberar tiempo y atención para eso.

### Aumento del intelecto y cognición extendida

La idea de usar máquinas para ampliar la capacidad humana de enfrentar problemas complejos es anterior a la IA moderna. [Licklider (1960)](https://doi.org/10.1109/thfe2.1960.4503259) propuso la simbiosis humano-computador: la máquina haría el trabajo rutinario de preparar el terreno para que la persona formulara preguntas y tomara decisiones. [Engelbart (1962)](https://doi.org/10.21236/ad0289565) definió el aumento del intelecto humano como aumentar la capacidad de una persona para abordar una situación problemática compleja, comprenderla y encontrar soluciones. Su unidad de análisis no era la persona sola sino el sistema formado por la persona, el lenguaje, los artefactos, la metodología y el entrenamiento.

Dos teorías de la ciencia cognitiva dan sustento a esa unidad de análisis:

- **Cognición distribuida.** [Hutchins (1995)](https://doi.org/10.7551/mitpress/1881.001.0001) mostró que la cognición de un equipo de navegación está repartida entre personas, instrumentos y procedimientos.
- **Mente extendida.** [Clark y Chalmers (1998)](https://doi.org/10.1093/analys/58.1.7) sostuvieron que un recurso externo forma parte de la mente si cumple el papel que cumpliría un proceso interno. [Clark (2025)](https://doi.org/10.1038/s41467-025-59906-9) extendió la tesis a la IA generativa: es propio de la naturaleza humana construir sistemas de pensamiento híbridos que incorporan recursos no biológicos, y eso cambia cómo deben evaluarse las amenazas y las promesas de la IA.

### Descarga cognitiva

La otra cara del aumento es la **descarga cognitiva**: usar acciones físicas o herramientas para reducir la demanda cognitiva de una tarea ([Risko y Gilbert, 2016](https://doi.org/10.1016/j.tics.2016.07.002)). La descarga no es buena ni mala en sí. Libera recursos, pero puede reducir lo que se aprende y se recuerda, como ya mostró el «efecto Google» sobre la memoria ([Sparrow, Liu y Wegner, 2011](https://doi.org/10.1126/science.1207745)).

### Definición de trabajo

Con estas bases se propone la siguiente definición (**propuesta propia**):

:::{tip} Pensamiento sistémico aumentado por IA
Práctica en la que una persona usa IA generativa para reducir el costo de integrar problemas, disciplinas, fuentes y datos, y dedica la capacidad liberada a hacer explícita la estructura del sistema (relaciones causales, retroalimentaciones, retardos, límites y puntos de apalancamiento) y a verificar cada conexión contra evidencia. La IA amplía la integración; la estructuración y la verificación siguen siendo responsabilidad humana.
:::

La definición tiene tres componentes que las secciones siguientes contrastan con la evidencia: **integrar**, **estructurar** y **verificar**.

(estado)=
## Estado del conocimiento

### Búsqueda

Se ejecutaron 12 cadenas en OpenAlex el 2026-12-09, en inglés y una en español. Cubrieron pensamiento sistémico con IA generativa, aumento de la inteligencia, diagramas causales y dinámica de sistemas con modelos de lenguaje, descarga cognitiva, pensamiento crítico en trabajo de conocimiento, mente extendida, riesgo sistémico, síntesis interdisciplinaria, experimentos de productividad e ilusiones de comprensión. Se completó con una búsqueda dirigida de obras canónicas y estudios clave.

> **Embudo:** 653 535 coincidencias en 12 cadenas → 300 revisados por título (287 únicos) → 20 incluidos de las cadenas, más 26 de la búsqueda dirigida → **46 incluidos**.

La cifra de coincidencias no mide la literatura pertinente: la búsqueda de OpenAlex ordena por relevancia y admite coincidencias parciales. La tabla completa está en `data/pensamiento-sistemico-aumentado-fuentes.csv` y el protocolo en `data/protocolo-busqueda.md`.

La literatura se organiza en tres líneas que corresponden a los tres componentes de la definición.

### La IA generativa aumenta la productividad en tareas de integración, pero de forma desigual

La evidencia experimental más sólida muestra que la IA generativa acelera el trabajo de conocimiento y, en promedio, mejora su calidad. En un experimento preregistrado con 453 profesionales, [Noy y Zhang (2023)](https://doi.org/10.1126/science.adh2586) encontraron que ChatGPT redujo el tiempo de tareas de escritura profesional en un 40 % y elevó la calidad en un 18 %. En datos de campo de 5 172 agentes de soporte, [Brynjolfsson, Li y Raymond (2025)](https://doi.org/10.1093/qje/qjae044) midieron un aumento promedio del 15 % en casos resueltos por hora. Los menos experimentados ganaron en velocidad y calidad, mientras que los más expertos tuvieron pequeñas ganancias de velocidad y pequeñas pérdidas de calidad.

El hallazgo más importante para esta revisión es que la ganancia depende de la tarea. [Dell'Acqua et al. (2026)](https://doi.org/10.1287/orsc.2025.21838) llamaron «frontera tecnológica irregular» al hecho de que la IA mejora unas tareas y empeora otras de dificultad aparentemente similar, dentro del mismo flujo de trabajo. Con 758 consultores en tareas realistas, quienes usaron GPT-4 en tareas dentro de la frontera completaron un 12,2 % más de tareas, un 25,1 % más rápido y con mejor calidad. En una tarea compleja elegida para quedar fuera de la frontera, tuvieron un 19 % menos de probabilidad de dar la respuesta correcta.

El metaanálisis de [Vaccaro, Almaatouq y Malone (2024)](https://doi.org/10.1038/s41562-024-02024-1), con 106 experimentos y 370 tamaños de efecto, matiza aún más la idea de aumento. En promedio, la combinación humano-IA rindió peor que el mejor de los dos por separado (g de Hedges = −0,23; IC 95 %: −0,39 a −0,07). Hubo pérdidas en tareas de decisión y ganancias en tareas de creación de contenido. Cuando el humano superaba a la IA, la combinación ganaba; cuando la IA superaba al humano, la combinación perdía.

**Lectura para el concepto (inferido).** La integración de conocimiento, que consiste en leer, resumir, cruzar y redactar, se parece más a las tareas de creación y a las que quedan dentro de la frontera. Es ahí donde la evidencia documenta las ganancias. La decisión final sobre qué estructura tiene un sistema y dónde intervenirlo se parece más a las tareas de decisión, donde la combinación tiende a perder.

### Los modelos de lenguaje recuperan parte de la estructura causal, pero no hacen análisis sistémico solos

Una línea de investigación reciente, concentrada en *System Dynamics Review*, prueba si los modelos de lenguaje pueden construir diagramas de bucles causales. El System Dynamics Bot de [Hosseinichimeh et al. (2024)](https://doi.org/10.1002/sdr.1782) identificó aproximadamente el 60 % de los vínculos entre variables y de los bucles de retroalimentación en dos conjuntos de prueba. [Waaijers et al. (2025)](https://doi.org/10.31234/osf.io/gu9yq_v4), en un preprint sin revisión por pares, construyeron con su herramienta CLDassist un diagrama de 113 síntomas en un solo día. Reportan que el acuerdo entre los juicios causales del modelo y los de evaluadores humanos fue comparable al acuerdo entre los propios evaluadores. [Reinholtz y Eftekhari Shahroudi (2025)](https://doi.org/10.1002/iis2.70057) compararon diagramas de un modelo con los de 43 estudiantes de posgrado sobre el fenómeno del pensamiento de grupo, y encontraron diagramas cercanos al nivel experto cuando el modelo recibía el papel de estudiante sobresaliente.

Los mismos estudios muestran el límite. En el trabajo de [Reinholtz, Eftekhari Shahroudi y Lawrence (2025)](https://doi.org/10.3390/systems13090784), un modelador experto encontró en el primer diagrama generado la falta de patrones de buena práctica y una dependencia excesiva del enunciado del problema. Cuando se pidió a ChatGPT y Gemini hacer solos un análisis de seguridad con STPA y FRAM, ambos «fallaron en usar el pensamiento sistémico» y no retomaron sus propios resultados previos ([Kaya et al., 2025](https://doi.org/10.1016/j.ssci.2025.106960)). En educación, ChatGPT produjo unidades que solo alcanzaban niveles básicos de pensamiento sistémico, con imprecisiones que la iteración no corrigió en lo sustancial ([Courchesne, Powell y Zeidler, 2026](https://doi.org/10.1186/s43031-026-00170-2)).

Los trabajos que obtienen buenos resultados combinan IA y experto. [Zarinbal, Izadbakhsh y Kalantari-Banadaki (2026)](https://doi.org/10.1002/sres.70044) construyeron un diagrama causal de la fecundidad en Irán en seis pasos: hipótesis dinámica, diagrama de expertos, diagrama de la IA, integración, anclaje en literatura revisada por pares y validación por expertos. [Akhavan y Jalali (2024)](https://doi.org/10.1002/sdr.1773) proponen usar la IA generativa en todo el ciclo de la modelación, desde la formulación del problema hasta la documentación, como complemento y no como reemplazo del pensamiento crítico.

**Lectura para el concepto (inferido).** El componente «estructurar» puede apoyarse en la IA como borrador, pero la evidencia no sostiene delegarlo. Un 60 % de vínculos recuperados es un buen punto de partida y un mal punto de llegada.

### La forma de uso decide si la IA amplía o sustituye el pensamiento

La tercera línea estudia qué le pasa al pensamiento de quien usa la IA. En una encuesta a 319 trabajadores del conocimiento con 936 ejemplos de uso, [Lee et al. (2025)](https://doi.org/10.1145/3706598.3713778) encontraron que una mayor confianza en la IA se asocia con menos pensamiento crítico, y una mayor confianza en uno mismo con más. Además, el pensamiento crítico cambia de naturaleza: se desplaza hacia verificar información, integrar respuestas y supervisar la tarea. Es decir, hacia dos de los tres componentes de la definición propuesta.

[Zhu et al. (2026)](https://doi.org/10.3389/fpsyg.2026.1878629), con 589 estudiantes y trabajadores jóvenes en tres mediciones, distinguen la descarga **dependiente**, que delega el pensamiento central, de la **autónoma**, que usa la IA como andamio sin ceder el control. Solo la primera se asoció con peores resultados percibidos. En una revisión sistemática de 89 estudios, [Alubthane (2026)](https://doi.org/10.3389/fpsyg.2026.1863931) encontró efectos positivos en el 40,4 % y mixtos o condicionales en el 23,6 %. La sobredependencia fue el riesgo más citado, en el 33,7 %. La autora propone un modelo de doble mecanismo: la IA actúa como amplificador cognitivo cuando su uso es estructurado y como sustituto cuando no lo es.

En trabajo experto, [Siu y Fok (2025)](https://doi.org/10.48550/arxiv.2503.24334), en un preprint, encontraron que los expertos delegan con gusto la búsqueda repetitiva de información, pero prefieren conservar el control de la síntesis compleja y la interpretación. Esa división coincide con la de la definición propuesta.

(perspectivas)=
## Perspectivas en contraste

Cuatro posturas leen de forma distinta la relación entre IA y pensamiento. Se presentan con su evidencia y con lo que critican de las otras.

### 1. Aumento: la IA amplía la mente

Para [Clark (2025)](https://doi.org/10.1038/s41467-025-59906-9), siguiendo a [Engelbart (1962)](https://doi.org/10.21236/ad0289565), la IA generativa es la continuación de una larga historia de herramientas que extienden la cognición. Preocuparse porque «piense por nosotros» malinterpreta lo que siempre ha sido el pensamiento humano. La evidencia de productividad ([Noy y Zhang, 2023](https://doi.org/10.1126/science.adh2586); [Brynjolfsson, Li y Raymond, 2025](https://doi.org/10.1093/qje/qjae044)) apoya esta lectura en tareas dentro de la frontera. **Critica a las otras** que confunden el cambio en la forma de pensar con una pérdida de pensamiento.

### 2. Descarga y pérdida de habilidades

[Gerlich (2025)](https://doi.org/10.3390/soc15010006), con 666 participantes, encontró una correlación negativa entre el uso frecuente de herramientas de IA y el pensamiento crítico, mediada por la descarga cognitiva. Es un estudio correlacional, que no permite inferir causalidad, y tiene una [corrección publicada](https://doi.org/10.3390/soc15090252). En un ensayo aleatorizado con 120 estudiantes, [Barcauí (2025)](https://doi.org/10.1016/j.ssaho.2025.102287) midió que quienes estudiaron con ChatGPT retuvieron menos a los 45 días: 57,5 % frente a 68,5 % de aciertos (d de Cohen = 0,68). **Critica a la postura del aumento** que mide el rendimiento inmediato e ignora lo que la persona deja de aprender.

### 3. Ilusión de comprensión

[Messeri y Crockett (2024)](https://doi.org/10.1038/s41586-024-07146-0) advierten que la IA puede producir ilusiones de comprensión en la ciencia: creer que se entiende más de lo que se entiende, que se ha explorado todo el espacio de hipótesis cuando solo se exploró lo que la herramienta facilita, y que sus resultados son objetivos. El riesgo final son «monoculturas» de conocimiento. Las alucinaciones de los modelos de lenguaje están bien documentadas ([Ji et al., 2023](https://doi.org/10.1145/3571730)), así como su tendencia a producir texto plausible sin anclaje en el significado ([Bender et al., 2021](https://doi.org/10.1145/3442188.3445922)). El experimento de [Doshi y Hauser (2024)](https://doi.org/10.1126/sciadv.adn5290) mostró que las ideas de la IA hacen más creativo a cada escritor, pero más parecidas entre sí a las historias del conjunto. Algo análogo podría ocurrir con los modelos sistémicos (**inferido**). [Burton et al. (2024)](https://doi.org/10.1038/s41562-024-01959-9) plantean ese mismo doble filo para la inteligencia colectiva. **Critica a las otras dos** que discuten cuánto se piensa, cuando el problema es si lo pensado es verdadero y diverso.

### 4. Crítica sistémica

Desde la propia comunidad de dinámica de sistemas, la advertencia es que el modelo de lenguaje produce listas de relaciones plausibles, no estructura. [Kaya et al. (2025)](https://doi.org/10.1016/j.ssci.2025.106960) lo observaron en análisis de seguridad, y [Akhavan y Jalali (2024)](https://doi.org/10.1002/sdr.1773) insisten en que la IA no sustituye el pensamiento crítico propio de la modelación. Desde los sistemas blandos de [Checkland (1981)](https://openalex.org/W1492856410), se podría añadir (**inferido**) que el valor del modelo está en el aprendizaje que produce en quien lo construye, y ese aprendizaje no se delega. **Critica a la postura del aumento** que confunde velocidad de integración con comprensión de la estructura.

### Lo bien sustentado y lo controvertido

- **Bien sustentado:** las ganancias de productividad en tareas dentro de la frontera, la desigualdad de esas ganancias entre tareas, las pérdidas de la combinación humano-IA en tareas de decisión, y la capacidad parcial de los modelos para recuperar vínculos causales. Todo esto viene de experimentos, metaanálisis o evaluaciones con datos de referencia.
- **Controvertido:** el efecto de largo plazo sobre las habilidades. La evidencia es mayoritariamente correlacional y de autoinforme, y se concentra en estudiantes. El único ensayo aleatorizado incluido mide retención en estudiantes, no pensamiento sistémico en expertos.

(comparativo)=
## Análisis comparativo

Se comparan cuatro modos de trabajar frente a un problema complejo. Los criterios, iguales para los cuatro, se definen antes de la tabla:

- **Quién integra:** quién reúne y conecta fuentes, disciplinas y datos.
- **Quién estructura:** quién decide relaciones causales, bucles, límites y puntos de intervención.
- **Quién verifica:** quién contrasta cada conexión con evidencia.
- **Velocidad:** tiempo para llegar a un primer modelo útil.
- **Producto típico.**
- **Riesgo principal.**
- **Evidencia disponible** sobre ese modo.

| Modo | Quién integra | Quién estructura | Quién verifica | Velocidad | Producto típico | Riesgo principal | Evidencia disponible |
|---|---|---|---|---|---|---|---|
| **Pensamiento sistémico clásico** | Persona o equipo | Persona o equipo | Persona o equipo | Lenta: semanas o meses | Diagrama causal, modelo de simulación | Alcance limitado por el tiempo; integración incompleta | Amplia en teoría; [Booth Sweeney y Sterman (2000)](https://doi.org/10.1002/sdr.198) muestran que incluso personas formadas fallan |
| **Integración asistida por IA** | IA, con supervisión | Nadie de forma explícita | Persona, a veces | Muy rápida | Síntesis, resúmenes, mapas de temas | Amplitud sin estructura; ilusión de comprensión | Experimentos de productividad ([Noy y Zhang, 2023](https://doi.org/10.1126/science.adh2586); [Dell'Acqua et al., 2026](https://doi.org/10.1287/orsc.2025.21838)) |
| **Delegación a la IA** («piloto automático») | IA | IA | Nadie o casi nadie | La más rápida | Diagrama o análisis generado de una vez | Conexiones espurias; pérdida de habilidades; fallas fuera de la frontera | Fallas documentadas ([Kaya et al., 2025](https://doi.org/10.1016/j.ssci.2025.106960); [Courchesne et al., 2026](https://doi.org/10.1186/s43031-026-00170-2)) |
| **Pensamiento sistémico aumentado por IA** (propuesta) | IA, dirigida por la persona | Persona, con borradores de la IA | Persona, enlace por enlace | Rápida: días | Diagrama causal verificado, con límites y apalancamiento declarados | Carga de verificación; confianza excesiva en la herramienta | Indirecta: estudios híbridos ([Zarinbal et al., 2026](https://doi.org/10.1002/sres.70044); [Hosseinichimeh et al., 2024](https://doi.org/10.1002/sdr.1782)) y descarga autónoma ([Zhu et al., 2026](https://doi.org/10.3389/fpsyg.2026.1878629)) |

**Compromisos.** El modo aumentado sacrifica parte de la velocidad de la integración asistida a cambio de estructura y verificación. Frente al modo clásico, gana alcance y velocidad, pero introduce un riesgo nuevo: que la confianza en la herramienta erosione la verificación. La evidencia de [Lee et al. (2025)](https://doi.org/10.1145/3706598.3713778) indica que eso ocurre cuando la confianza en la IA supera la confianza en el propio juicio. El modo de delegación es el más rápido y el menos defendible: la evidencia disponible documenta sobre todo sus fallas.

El propio concepto puede representarse como un sistema (**propuesta propia**, a partir de la evidencia citada). El bucle R1 es el que el autor experimenta: la IA abarata la integración y eso abre más conexiones. El bucle B1 lo frena: más conexiones exigen más verificación. El bucle R2 es el riesgo: la confianza en la IA reduce la verificación ([Lee et al., 2025](https://doi.org/10.1145/3706598.3713778)), menos verificación detecta menos errores, y menos errores detectados sostienen la confianza. Es un bucle de refuerzo que, una vez en marcha, deja pasar cada vez más conexiones espurias.

```{mermaid}
flowchart TB
  IA[Uso de IA generativa] -- "−" --> C[Costo de integrar]
  C -- "−" --> X[Conexiones exploradas]
  X -- "+" --> E[Comprensión del sistema]
  E -- "+" --> P[Preguntas nuevas]
  P -- "+" --> IA
  X -- "+" --> V[Carga de verificación]
  V -- "−" --> F[Fracción verificada]
  F -- "−" --> S[Conexiones espurias]
  S -- "−" --> E
  K[Confianza en la IA] -- "−" --> F
  F -- "+" --> D[Errores detectados]
  D -- "−" --> K
```

*Bucles: R1 (refuerzo) Uso de IA → Costo de integrar → Conexiones exploradas → Comprensión → Preguntas nuevas → Uso de IA. B1 (balance) Conexiones exploradas → Carga de verificación → Fracción verificada → Conexiones espurias → Comprensión, que cierra por R1. R2 (refuerzo del riesgo) Confianza en la IA → Fracción verificada → Errores detectados → Confianza en la IA. Signos: «+» la variable de llegada se mueve en el mismo sentido; «−» en sentido contrario.*

(sintesis)=
## Síntesis crítica

**Respuesta a la pregunta.** Hay base teórica sólida y evidencia empírica parcial para sostener que la IA generativa puede ampliar la capacidad de una persona para pensar sistémicamente. Lo hace por una vía específica: reduce el costo de integrar, que es el cuello de botella práctico del pensamiento sistémico aplicado a problemas transdisciplinarios. La teoría del aumento del intelecto ([Engelbart, 1962](https://doi.org/10.21236/ad0289565)) y de la mente extendida ([Clark y Chalmers, 1998](https://doi.org/10.1093/analys/58.1.7); [Clark, 2025](https://doi.org/10.1038/s41467-025-59906-9)) da el marco. La evidencia de productividad muestra el mecanismo.

La misma evidencia muestra las condiciones en que la ampliación se convierte en degradación:

1. **Cuando la tarea cae fuera de la frontera de la IA.** La decisión sobre la estructura de un sistema complejo probablemente lo está (**inferido** de [Dell'Acqua et al., 2026](https://doi.org/10.1287/orsc.2025.21838), y de [Vaccaro et al., 2024](https://doi.org/10.1038/s41562-024-02024-1)).
2. **Cuando se delega la estructuración.** Los modelos solos no hacen análisis sistémico ([Kaya et al., 2025](https://doi.org/10.1016/j.ssci.2025.106960)).
3. **Cuando la confianza en la herramienta desplaza la verificación** ([Lee et al., 2025](https://doi.org/10.1145/3706598.3713778)).
4. **Cuando la descarga es dependiente y no autónoma** ([Zhu et al., 2026](https://doi.org/10.3389/fpsyg.2026.1878629)).

**Consensos.** Con confianza alta: la IA generativa acelera el trabajo de conocimiento dentro de su frontera, y sus beneficios dependen de la tarea y de la forma de uso. También con confianza alta: los modelos de lenguaje recuperan parte de la estructura causal de un texto, pero no la totalidad, y necesitan revisión experta.

**Controversias.** Con evidencia limitada: si el uso sostenido erosiona habilidades de pensamiento de orden superior en expertos. La evidencia disponible es sobre todo correlacional, de autoinforme y en estudiantes.

**Vacíos.**

- No se encontró ningún estudio que mida directamente si el uso de IA mejora la calidad del pensamiento sistémico de un profesional en problemas reales, por ejemplo con inventarios como el de [Booth Sweeney y Sterman (2000)](https://doi.org/10.1002/sdr.198) antes y después.
- No se encontraron estudios sobre IA generativa y pensamiento sistémico aplicados a la gestión del riesgo de desastres. La cadena q07 devolvió sobre todo trabajos de ciberseguridad, finanzas e infraestructura.
- El término «pensamiento sistémico aumentado por IA» no aparece definido en OpenAlex. Su validez como concepto depende de que se pueda observar y medir la diferencia entre sus tres componentes.

**Preguntas abiertas y rumbo probable (inferido).** El campo se mueve hacia diseños que preservan el juicio humano: herramientas con «provocaciones» que critican las sugerencias de la IA ([Drosos et al., 2025](https://doi.org/10.48550/arxiv.2501.17247), preprint con 24 participantes), y flujos híbridos con validación experta ([Zarinbal et al., 2026](https://doi.org/10.1002/sres.70044)). La pregunta pendiente es si esos diseños mantienen las ganancias de velocidad.

**Límites de esta revisión.**

- Usó una sola base, OpenAlex, por decisión del autor. Quedaron fuera Scopus, la literatura gris (UNDRR, OCDE) y la producción colombiana sobre gestión del riesgo.
- Revisó por título solo los 25 primeros resultados de cada cadena.
- Las cifras se tomaron de los resúmenes, no del texto completo.
- Tuvo un solo revisor, con apoyo de IA. Es decir, la propia revisión es un ejemplo del modo que estudia, con sus mismos riesgos.

(implicaciones)=
## Implicaciones y uso

### Guía de decisión

| Si la tarea es… | Conviene… | Porque… |
|---|---|---|
| Buscar, leer y resumir literatura o datos de varias disciplinas | Delegar a la IA y verificar por muestreo | Es la tarea de integración dentro de la frontera; los expertos la delegan con gusto ([Siu y Fok, 2025](https://doi.org/10.48550/arxiv.2503.24334)) |
| Proponer variables y vínculos para un diagrama causal | Pedir a la IA un borrador y depurarlo | Los modelos recuperan cerca del 60 % de vínculos y bucles ([Hosseinichimeh et al., 2024](https://doi.org/10.1002/sdr.1782)) |
| Decidir la estructura del sistema, sus límites y dónde intervenir | Hacerlo la persona; usar la IA solo para criticar | La combinación humano-IA pierde en tareas de decisión ([Vaccaro et al., 2024](https://doi.org/10.1038/s41562-024-02024-1)) |
| Verificar cada vínculo causal | Exigir a la IA la fuente de cada vínculo y leerla | Las alucinaciones están documentadas ([Ji et al., 2023](https://doi.org/10.1145/3571730)); las herramientas que buscan literatura por vínculo, como CLDassist, apuntan en esa dirección |
| Aprender un campo nuevo | Usar la IA como andamio, no como sustituto | La descarga dependiente se asocia con peores resultados ([Zhu et al., 2026](https://doi.org/10.3389/fpsyg.2026.1878629)); el uso libre redujo la retención ([Barcauí, 2025](https://doi.org/10.1016/j.ssaho.2025.102287)) |
| Una tarea donde no se sabe si la IA es buena | Probar primero con un caso cuya respuesta se conoce | La frontera es irregular y no se ve a simple vista ([Dell'Acqua et al., 2026](https://doi.org/10.1287/orsc.2025.21838)) |

### Protocolo mínimo (propuesta propia)

1. **Delimitar.** Escribir el propósito del análisis y los límites del sistema antes de abrir la IA.
2. **Integrar.** Usar la IA para reunir fuentes, datos y perspectivas de cada disciplina. Pedirle explícitamente perspectivas contrarias, para contrarrestar la homogeneización ([Doshi y Hauser, 2024](https://doi.org/10.1126/sciadv.adn5290)).
3. **Estructurar.** Dibujar el diagrama causal propio. Contrastarlo después con uno generado por la IA y explicar cada diferencia.
4. **Verificar.** Anotar para cada vínculo su fuente y su estatus: documentado, inferido o propuesta propia.
5. **Provocar.** Pedir a la IA que critique el modelo: bucles faltantes, retardos ignorados, límites mal puestos.
6. **Registrar.** Declarar qué hizo la IA y qué hizo la persona.

### Implicaciones para la gestión del riesgo y la CTeI en Colombia

Todas son **inferidas**, porque la búsqueda no encontró evidencia colombiana ni de gestión del riesgo sobre este tema.

- **Riesgo sistémico.** El enfoque que exige el riesgo sistémico, integrar modelos de complejidad con datos empíricos y evidencia social ([Renn et al., 2022](https://doi.org/10.1111/risa.13657)), es justo el tipo de integración que la IA abarata. El modo aumentado podría hacer viables análisis sistémicos en entidades territoriales sin equipos de modelación, siempre que alguien con formación sistémica estructure y verifique.
- **Vigilancia y gestión de CTeI.** Cruzar patentes, grupos, capacidades, retos y convocatorias es integración de alto volumen. Allí la IA aporta más. La decisión de qué retos priorizar es una tarea de decisión. Allí la evidencia aconseja que la IA critique y no decida.
- **Formación.** Si el pensamiento sistémico es difícil de por sí, la formación en gestión del riesgo debería enseñarlo antes que la herramienta, para que la descarga sea autónoma y no dependiente.

(recursos)=
## Recursos y ruta de aprendizaje

| Recurso | Autor o productor | Tipo | Nivel (A/B/C) | Para qué sirve | Acceso | Verificado |
|---|---|---|---|---|---|---|
| [Thinking in Systems: A Primer](https://openalex.org/W4238149961) | Donella Meadows (2008) | Libro | A | Introducción clara a stocks, flujos y bucles | Comercial | 2026-12-09 |
| [Leverage Points](https://doi.org/10.4324/9781849773386-15) | Donella Meadows | Capítulo | A | Dónde intervenir un sistema | Comercial | 2026-12-09 |
| [A Definition of Systems Thinking](https://doi.org/10.1016/j.procs.2015.03.050) | Arnold y Wade (2015) | Artículo | A | Definición integrada | Abierto | 2026-12-09 |
| [Business Dynamics](https://openalex.org/W2988934653) | John Sterman (2000) | Libro | A | Manual de dinámica de sistemas | Comercial | 2026-12-09 |
| [Augmenting Human Intellect](https://doi.org/10.21236/ad0289565) | Douglas Engelbart (1962) | Informe | A | Origen del concepto de aumento | Por verificar | 2026-12-09 |
| [The Extended Mind](https://doi.org/10.1093/analys/58.1.7) | Clark y Chalmers (1998) | Artículo | A | Tesis de la mente extendida | Cerrado | 2026-12-09 |
| [Extending Minds with Generative AI](https://doi.org/10.1038/s41467-025-59906-9) | Andy Clark (2025) | Artículo | A | La tesis aplicada a la IA generativa | Abierto | 2026-12-09 |
| [Navigating the Jagged Technological Frontier](https://doi.org/10.1287/orsc.2025.21838) | Dell'Acqua et al. (2026) | Artículo | A | Por qué la IA ayuda en unas tareas y no en otras | Abierto | 2026-12-09 |
| [When combinations of humans and AI are useful](https://doi.org/10.1038/s41562-024-02024-1) | Vaccaro, Almaatouq y Malone (2024) | Metaanálisis | A | Cuándo la combinación humano-IA gana o pierde | Abierto | 2026-12-09 |
| [The Impact of Generative AI on Critical Thinking](https://doi.org/10.1145/3706598.3713778) | Lee et al. (2025) | Artículo de congreso | B | Cómo cambia el pensamiento crítico con IA | Abierto | 2026-12-09 |
| [AI and illusions of understanding in scientific research](https://doi.org/10.1038/s41586-024-07146-0) | Messeri y Crockett (2024) | Artículo | A | Riesgos epistémicos de la IA en la ciencia | Cerrado | 2026-12-09 |
| [From text to map: a system dynamics bot](https://doi.org/10.1002/sdr.1782) | Hosseinichimeh et al. (2024) | Artículo | A | Diagramas causales generados por IA y su precisión | Abierto | 2026-12-09 |
| [Generative AI and simulation modeling](https://doi.org/10.1002/sdr.1773) | Akhavan y Jalali (2024) | Artículo | A | Guía de uso de IA en modelación | Abierto | 2026-12-09 |
| [CLDassist](https://doi.org/10.31234/osf.io/gu9yq_v4) | Waaijers et al. (2025) | Preprint y software | C | Herramienta para diagramas causales con IA y literatura por vínculo | Abierto | 2026-12-09 |
| [Systemic Risks from Different Perspectives](https://doi.org/10.1111/risa.13657) | Renn et al. (2022) | Artículo | A | Riesgo sistémico y su gobernanza | Abierto | 2026-12-09 |

**Ruta de aprendizaje**

1. **Empieza aquí** (3 horas). Entender qué es y qué no es pensamiento sistémico: Arnold y Wade (2015) y el capítulo de puntos de apalancamiento de Meadows.
2. **Fundamentos** (10 horas). Practicar stocks, flujos y bucles con *Thinking in Systems* de Meadows. Para quien vaya a modelar, los primeros capítulos de *Business Dynamics*.
3. **Fundamentos del aumento** (3 horas). Engelbart (1962), Clark y Chalmers (1998) y Clark (2025), en ese orden.
4. **Estado del arte** (4 horas). La evidencia empírica: Dell'Acqua et al. (2026), Vaccaro et al. (2024) y Lee et al. (2025). Luego los riesgos: Messeri y Crockett (2024).
5. **Aplica** (6 horas). Hosseinichimeh et al. (2024) y Akhavan y Jalali (2024). Después, construir un diagrama causal propio de un problema de gestión del riesgo, compararlo con uno de la IA y verificar cada vínculo, siguiendo el protocolo mínimo.
6. **Consulta.** Renn et al. (2022) y el GAR 2019 para el riesgo sistémico; la tabla de fuentes del artículo para todo lo demás.

**Ver también:** las secciones [Ciencia y tecnología](../ciencia-tecnologia.md) y [Ciencia de datos](../ciencia-datos.md) del portal. Artículos hermanos propuestos: un KN-MTH con el protocolo mínimo aplicado paso a paso, y un KN-CS sobre el propio sistema de conocimiento del autor como caso.

(conclusiones)=
## Conclusiones

El nombre **pensamiento sistémico aumentado por IA** está justificado con una condición: que se use para un modo de trabajo en el que la IA integra y la persona estructura y verifica. La teoría del aumento del intelecto y de la mente extendida sostiene la idea con solidez. La evidencia empírica la sostiene de forma parcial: muestra ganancias en integración y en borradores de estructura causal, y pérdidas cuando se delega la decisión, cuando la tarea queda fuera de la frontera de la IA o cuando la confianza desplaza la verificación.

Lo que la IA cambia no es la naturaleza del pensamiento sistémico sino su costo. Un análisis que antes exigía un equipo transdisciplinario puede hoy empezarlo una persona. Pero el valor del análisis sigue dependiendo de lo que la IA no hace bien sola: declarar límites, encontrar bucles y retardos, y comprobar que cada conexión es real.

Queda abierto medir directamente si este modo de trabajo mejora la calidad del pensamiento sistémico en profesionales, y probarlo en problemas de gestión del riesgo. Ambas cosas son vacíos de la literatura, no solo de esta revisión.

(referencias)=
## Referencias

- Akhavan, A. y Jalali, M. S. (2024). Generative AI and simulation modeling: how should you (not) use large language models like ChatGPT. *System Dynamics Review*, 40(3), e1773. <https://doi.org/10.1002/sdr.1773>
- Alubthane, F. O. (2026). Amplifier or substitute? A systematic review of generative AI's impact on higher-order cognitive skills among university students. *Frontiers in Psychology*, 17, 1863931. <https://doi.org/10.3389/fpsyg.2026.1863931>
- Arnold, R. D. y Wade, J. P. (2015). A definition of systems thinking: a systems approach. *Procedia Computer Science*, 44, 669-678. <https://doi.org/10.1016/j.procs.2015.03.050>
- Barcauí, A. (2025). ChatGPT as a cognitive crutch: Evidence from a randomized controlled trial on knowledge retention. *Social Sciences & Humanities Open*, 12, 102287. <https://doi.org/10.1016/j.ssaho.2025.102287>
- Bender, E. M., Gebru, T., McMillan-Major, A. y Shmitchell, S. (2021). On the dangers of stochastic parrots: Can language models be too big? En *Proceedings of the ACM Conference on Fairness, Accountability, and Transparency* (pp. 610-623). <https://doi.org/10.1145/3442188.3445922>
- Booth Sweeney, L. y Sterman, J. D. (2000). Bathtub dynamics: initial results of a systems thinking inventory. *System Dynamics Review*, 16(4), 249-286. <https://doi.org/10.1002/sdr.198>
- Brynjolfsson, E., Li, D. y Raymond, L. (2025). Generative AI at work. *The Quarterly Journal of Economics*, 140(2), 889-942. <https://doi.org/10.1093/qje/qjae044>
- Burton, J. W., Lopez-Lopez, E., Hechtlinger, S., Rahwan, Z., Aeschbach, S., Bakker, M. A., Becker, J. A., Berditchevskaia, A., et al. (2024). How large language models can reshape collective intelligence. *Nature Human Behaviour*, 8(9), 1643-1655. <https://doi.org/10.1038/s41562-024-01959-9>
- Cabrera, D., Colosi, L. y Lobdell, C. (2008). Systems thinking. *Evaluation and Program Planning*, 31(3), 299-310. <https://doi.org/10.1016/j.evalprogplan.2007.12.001>
- Checkland, P. (1981). *Systems thinking, systems practice*. Wiley. Registro en OpenAlex: <https://openalex.org/W1492856410>
- Clark, A. (2025). Extending minds with generative AI. *Nature Communications*, 16, 4627. <https://doi.org/10.1038/s41467-025-59906-9>
- Clark, A. y Chalmers, D. J. (1998). The extended mind. *Analysis*, 58(1), 7-19. <https://doi.org/10.1093/analys/58.1.7>
- Courchesne, S., Powell, W. A. y Zeidler, D. L. (2026). ChatGPT-generated socioscientific issues in the context of systems thinking: affordances and limitations. *Disciplinary and Interdisciplinary Science Education Research*, 8, 27. <https://doi.org/10.1186/s43031-026-00170-2>
- Dell'Acqua, F., McFowland, E., Mollick, E., Lifshitz-Assaf, H., Kellogg, K. C., Rajendran, S., Krayer, L., Candelon, F., et al. (2026). Navigating the jagged technological frontier: Field experimental evidence of the effects of artificial intelligence on knowledge worker productivity and quality. *Organization Science*, 37(2), 403-423. <https://doi.org/10.1287/orsc.2025.21838>
- Doshi, A. R. y Hauser, O. P. (2024). Generative AI enhances individual creativity but reduces the collective diversity of novel content. *Science Advances*, 10(28), eadn5290. <https://doi.org/10.1126/sciadv.adn5290>
- Drosos, I., Sarkar, A., Xu, X. y Toronto, N. (2025). «It makes you think»: Provocations help restore critical thinking to AI-assisted knowledge work [preprint]. arXiv. <https://doi.org/10.48550/arxiv.2501.17247>
- Engelbart, D. C. (1962). *Augmenting human intellect: A conceptual framework*. Stanford Research Institute. <https://doi.org/10.21236/ad0289565>
- Gerlich, M. (2025). AI tools in society: Impacts on cognitive offloading and the future of critical thinking. *Societies*, 15(1), 6. <https://doi.org/10.3390/soc15010006>. Corrección: <https://doi.org/10.3390/soc15090252>
- Hosseinichimeh, N., Majumdar, A., Williams, R. y Ghaffarzadegan, N. (2024). From text to map: a system dynamics bot for constructing causal loop diagrams. *System Dynamics Review*, 40(3), e1782. <https://doi.org/10.1002/sdr.1782>
- Hutchins, E. (1995). *Cognition in the wild*. MIT Press. <https://doi.org/10.7551/mitpress/1881.001.0001>
- Ji, Z., Lee, N., Frieske, R., Yu, T., Su, D., Xu, Y., Ishii, E., Bang, Y. J., et al. (2023). Survey of hallucination in natural language generation. *ACM Computing Surveys*, 55(12), 1-38. <https://doi.org/10.1145/3571730>
- Kaya, G. K., Bovell, D., Sujan, M. A. y Braithwaite, G. R. (2025). Large language models powered system safety assessment: applying STPA and FRAM. *Safety Science*, 191, 106960. <https://doi.org/10.1016/j.ssci.2025.106960>
- Lee, H.-P., Sarkar, A., Tankelevitch, L., Drosos, I., Rintel, S., Banks, R. y Wilson, N. (2025). The impact of generative AI on critical thinking: Self-reported reductions in cognitive effort and confidence effects from a survey of knowledge workers. En *Proceedings of the CHI Conference on Human Factors in Computing Systems* (pp. 1-22). <https://doi.org/10.1145/3706598.3713778>
- Licklider, J. C. R. (1960). Man-computer symbiosis. *IRE Transactions on Human Factors in Electronics*, HFE-1(1), 4-11. <https://doi.org/10.1109/thfe2.1960.4503259>
- Meadows, D. H. (2008). *Thinking in systems: A primer*. Chelsea Green. Registro en OpenAlex (reseña): <https://openalex.org/W4238149961>
- Meadows, D. H. (2012). Leverage points: places to intervene in a system. En *The Sustainability Reader* (pp. 152-172). Routledge (original de 1999). <https://doi.org/10.4324/9781849773386-15>
- Messeri, L. y Crockett, M. J. (2024). Artificial intelligence and illusions of understanding in scientific research. *Nature*, 627(8002), 49-58. <https://doi.org/10.1038/s41586-024-07146-0>
- Monat, J. P. y Gannon, T. F. (2015). What is systems thinking? A review of selected literature plus recommendations. *American Journal of Systems Science*, 4(1), 11-26. Registro en OpenAlex: <https://openalex.org/W1008973256>
- Noy, S. y Zhang, W. (2023). Experimental evidence on the productivity effects of generative artificial intelligence. *Science*, 381(6654), 187-192. <https://doi.org/10.1126/science.adh2586>
- Reinholtz, K. y Eftekhari Shahroudi, K. (2025). AI outperforms 43 SE graduates in creating causal loop diagrams of Janis groupthink phenomenon. *INCOSE International Symposium*. <https://doi.org/10.1002/iis2.70057>
- Reinholtz, K., Eftekhari Shahroudi, K. y Lawrence, S. (2025). LLM-powered, expert-refined causal loop diagramming via pipeline algebra. *Systems*, 13(9), 784. <https://doi.org/10.3390/systems13090784>
- Renn, O., Laubichler, M., Lucas, K., Kröger, W., Schanze, J., Scholz, R. W. y Schweizer, P.-J. (2022). Systemic risks from different perspectives. *Risk Analysis*, 42(9), 1902-1920. <https://doi.org/10.1111/risa.13657>
- Richmond, B. (1993). Systems thinking: critical thinking skills for the 1990s and beyond. *System Dynamics Review*, 9(2), 113-133. <https://doi.org/10.1002/sdr.4260090203>
- Risko, E. F. y Gilbert, S. J. (2016). Cognitive offloading. *Trends in Cognitive Sciences*, 20(9), 676-688. <https://doi.org/10.1016/j.tics.2016.07.002>
- Rittel, H. W. J. y Webber, M. M. (1973). Dilemmas in a general theory of planning. *Policy Sciences*, 4(2), 155-169. <https://doi.org/10.1007/bf01405730>
- Salazar-Guamán, X. (2024). Trayectoria histórica, exponentes y perspectivas del pensamiento sistémico: una revisión integradora. *593 Digital Publisher CEIT*, 9(3), 297-311. <https://doi.org/10.33386/593dp.2024.3.2352>
- Senge, P. M. (1990). *The fifth discipline: The art and practice of the learning organization*. Doubleday. Registro en OpenAlex: <https://openalex.org/W3093012486>
- Siu, A. F. y Fok, R. (2025). Augmenting expert cognition in the age of generative AI: Insights from document-centric knowledge work [preprint]. arXiv. <https://doi.org/10.48550/arxiv.2503.24334>
- Sparrow, B., Liu, J. y Wegner, D. M. (2011). Google effects on memory: Cognitive consequences of having information at our fingertips. *Science*, 333(6043), 776-778. <https://doi.org/10.1126/science.1207745>
- Sterman, J. D. (2000). *Business dynamics: Systems thinking and modeling for a complex world*. Irwin/McGraw-Hill. Registro en OpenAlex: <https://openalex.org/W2988934653>
- UNDRR (2019). *Global Assessment Report on Disaster Risk Reduction 2019*. United Nations. <https://doi.org/10.18356/f4ae4888-en>
- Vaccaro, M., Almaatouq, A. y Malone, T. (2024). When combinations of humans and AI are useful: A systematic review and meta-analysis. *Nature Human Behaviour*, 8(12), 2293-2303. <https://doi.org/10.1038/s41562-024-02024-1>
- Waaijers, M., Rosenbusch, H., Van Lissa, C. J., Roefs, A. y Borsboom, D. (2025). CLDassist: LLM-assisted CLD construction [preprint]. PsyArXiv. <https://doi.org/10.31234/osf.io/gu9yq_v4>
- Zarinbal, M., Izadbakhsh, H. y Kalantari-Banadaki, S. Z. (2026). Bridging expert insight and AI reasoning: A hybrid systems model of Iran's fertility dynamics. *Systems Research and Behavioral Science*, 43(4), 1471-1491. <https://doi.org/10.1002/sres.70044>
- Zhu, Q., Li, X., Dong, Y., Chang, P. y Fan, M. (2026). Not all cognitive offloading is equal: distinguishing dependent and autonomous offloading to generative AI. *Frontiers in Psychology*, 17, 1878629. <https://doi.org/10.3389/fpsyg.2026.1878629>

:::{note} Registro de actualización
:class: dropdown

| Fecha | Cambio | Alcance |
|---|---|---|
| 2026-12-09 | Primera versión | Completo |
| 2026-12-09 | Resumen visual interactivo (6 cajas y diagrama de bucles); bucle R2 corregido para que cierre; diagrama en vertical | Resumen visual, Análisis comparativo |
| 2026-12-09 | Pódcast en audio al inicio (guion de Gemini revisado contra el artículo; voces de Gemini TTS) | Audio |

**Uso de IA:** Claude (Opus 5.5, 2026-12-09) ejecutó la búsqueda en OpenAlex, leyó los resúmenes, redactó el borrador y armó la tabla de fuentes, a partir de la pregunta, el nombre del concepto, el nivel y la restricción de fuentes definidos por el autor. Las cifras se tomaron de los resúmenes de OpenAlex, no del texto completo. Requiere verificación humana de: las cifras de cada estudio en su texto completo; la caracterización de Messeri y Crockett (2024), de Burton et al. (2024) y de Cabrera et al. (2008), cuyo resumen no estaba en OpenAlex; y la definición de trabajo, que es propuesta del autor.
:::
