---
title: "Del artículo estático al artículo vivo y agéntico"
subtitle: "Qué se propone, qué evidencia hay y qué exige convertir el artículo científico en un sistema mantenido"
author: "Mauricio Romero Torres"
date: 2026-12-09
date-modified: 2026-12-09
lang: es
icono: bot
keywords: [artículo vivo, artículo agéntico, revisiones sistemáticas vivas, Paper2Agent, artefactos nativos para agentes, publicación científica, reproducibilidad]
kn:
  tipo: REV
  pregunta: "¿Qué propuestas existen para que el artículo científico pase de documento fijo a sistema mantenido, como artículo vivo y como agente, qué evidencia las respalda y qué condiciones de rigor, versión y responsabilidad exigen?"
  proposito: "Ordenar las propuestas de artículo vivo y agéntico, separar lo demostrado de lo propuesto, y derivar condiciones para publicar artículos que se mantienen."
  audiencia: "Investigadores, editores y gestores de CTeI, en especial en gestión del riesgo de desastres"
  nivel: avanzado
  alcance: "Mundo; 2011 a 2026; énfasis en 2024 a 2026"
  estado: borrador
  fuentes-verificadas: 2026-12-09
  metodo-busqueda: "Revisión narrativa con búsqueda documentada (OpenAlex y referencias del autor)"
  hermanos: [ia/pensamiento-sistemico-aumentado.md]
---

<div class="pod-lugar pod-src-articulo-agentico"></div>

:::{note} Ficha del artículo
**Tipo:** KN-REV · Revisión de conocimiento · **Nivel:** avanzado · **Estado:** borrador

**Pregunta central:** ¿Qué propuestas existen para que el artículo científico pase de documento fijo a sistema mantenido, como artículo vivo y como agente, qué evidencia las respalda y qué condiciones de rigor, versión y responsabilidad exigen?

**Resumen:** El artículo científico está dejando de ser un producto terminado para convertirse en un sistema que se mantiene. Esta revisión de 33 fuentes distingue dos movimientos. El primero es el **artículo vivo**: un flujo de trabajo que se actualiza alrededor de una pregunta, con las revisiones sistemáticas vivas como la forma más madura y mejor normada. El segundo es el **artículo agéntico**: el artículo convertido en un agente que responde, reproduce y aplica sus métodos, cuya mejor evidencia es Paper2Agent, que convirtió 84 de 110 artículos en agentes funcionales. La evidencia es sólida para la actualización viva y prometedora pero temprana para los agentes, apoyada sobre todo en preprints de 2026. Las condiciones que exigen ambos son las mismas: versiones citables, responsables del mantenimiento, criterios de retiro y verificación independiente de lo que el sistema afirma.

**Fuentes verificadas el:** 2026-12-09 · **Palabras clave:** artículo vivo, artículo agéntico, revisiones sistemáticas vivas, Paper2Agent, artefactos nativos para agentes
:::

<div class="rv-lugar rv-src-articulo-agentico"></div>

(introduccion)=
## Introducción

Durante siglos, el artículo científico ha sido la unidad estable del registro científico: un documento que, una vez publicado, no cambia. Esa estabilidad tiene un costo. Usar lo que un artículo contiene exige descifrar sus métodos, reconstruir sus flujos de trabajo, correr su código y decidir si sus resultados sirven en otro contexto ([Nature, 2026](https://doi.org/10.1038/d41586-026-02880-z)). Además, el artículo envejece: cuando aparece evidencia nueva, el documento sigue diciendo lo mismo.

Dos líneas de trabajo proponen superar ese límite. La primera convierte el artículo en algo que se actualiza: un flujo de trabajo que, alrededor de una hipótesis u objetivo, incorpora evidencia nueva y reescribe sus conclusiones. Las revisiones sistemáticas vivas, que buscan estudios nuevos con frecuencia y recalculan sus metaanálisis, son el ejemplo más desarrollado ([Elliott et al., 2014](https://doi.org/10.1371/journal.pmed.1001603)). La segunda convierte el artículo en un agente después de publicado. Paper2Agent, publicado en *Nature*, transforma texto, código y datos en un agente interactivo que responde preguntas, aplica los métodos a datos nuevos y colabora con otros agentes ([Miao et al., 2026](https://doi.org/10.1038/s41586-026-11044-y)). Sus autores prevén incluso una sección de «disponibilidad de agente» en los artículos.

> ¿Qué propuestas existen para que el artículo científico pase de documento fijo a sistema mantenido, como artículo vivo y como agente, qué evidencia las respalda y qué condiciones de rigor, versión y responsabilidad exigen?

**Alcance.** Formas del artículo científico propuestas o practicadas entre 2011 y 2026: artículos ejecutables y objetos de investigación, revisiones sistemáticas vivas, publicaciones vivas, artículos como flujo de trabajo o *skill*, artículos convertidos en agentes y artefactos nativos para agentes. No se revisan los sistemas de IA que hacen investigación, salvo en lo que afectan a la forma de publicar.

**Método.** Revisión narrativa con búsqueda documentada, hecha por un solo autor con apoyo de IA, sin doble tamizaje. Se partió de cinco referencias aportadas por el autor y se buscó en OpenAlex con sus palabras clave. El protocolo y el embudo están en «Estado del conocimiento».

**Advertencia sobre la evidencia.** Buena parte de la literatura sobre artículos agénticos son preprints de 2026 sin revisión por pares. En el texto se marcan como tales.

(fundamentos)=
## Fundamentos conceptuales

### Artículo estático

Es el documento narrativo, lineal y cerrado: se revisa antes de publicarse, se publica una vez y después solo admite fe de erratas o retractación. Su valor es la estabilidad, porque todo el mundo cita lo mismo. Su límite, según [Oettl et al. (2026)](https://doi.org/10.1002/ksa.70286), es la estructura lineal, el contenido fijo y la falta de interactividad, que el acceso abierto mejoró en alcance pero no en forma.

### Artículo ejecutable y objeto de investigación

El artículo ejecutable une el texto al código y a los datos que producen sus resultados, de modo que el lector puede volver a correrlos ([Lasser, 2020](https://doi.org/10.1038/s42005-020-00403-4)). Los objetos de investigación van un paso más allá: empaquetan el flujo de trabajo con sus anotaciones, los datos que usa y produce, y las trazas de procedencia de sus ejecuciones, porque guardar solo el código no basta para reutilizarlo ([Belhajjame et al., 2015](https://doi.org/10.1016/j.websem.2015.01.003)). Las nanopublicaciones proponen publicar afirmaciones científicas mínimas, legibles por máquina y con su procedencia, en una red descentralizada ([Kuhn et al., 2016](https://doi.org/10.7717/peerj-cs.78)). [Ziemann, Poulain y Bora (2023)](https://doi.org/10.1093/bib/bbad375) resumen las condiciones técnicas en cinco pilares: programación literaria, control de versiones del código, control del entorno de cómputo, datos persistentes y documentación.

### Artículo vivo

Un artículo vivo se publica en línea y luego su autor lo sigue desarrollando y mejorando ([Gorbunov-Possadov, 2023](https://doi.org/10.3390/publications11020024)). En su forma más madura, la **revisión sistemática viva**, se define como un resumen en línea, de alta calidad y al día, que se actualiza a medida que aparece investigación nueva ([Elliott et al., 2014](https://doi.org/10.1371/journal.pmed.1001603)). [Oettl et al. (2026)](https://doi.org/10.1002/ksa.70286) amplían la idea a las «publicaciones vivas»: ecosistemas en evolución donde la IA, con modelos de lenguaje y bases de datos vectoriales, integra datos nuevos de forma continua.

### Artículo como flujo de trabajo o *skill*

Es la variante en que lo publicado no es solo el resultado sino el procedimiento ejecutable que lo produce, escrito para que un agente de IA pueda seguirlo. El *Agentic Publication Protocol* trata un repositorio con control de versiones como el objeto publicado y usa un archivo de instrucciones para agentes (`AGENTS.md`) y *skills* opcionales para definir cómo explicar el trabajo, reproducirlo y continuarlo ([Lu y Qi, 2026](https://doi.org/10.48550/arxiv.2606.27386), preprint). Una *skill* es un paquete de conocimiento procedimental: instrucciones, alcance, entradas y salidas, pasos de ejecución, supuestos de entorno, procedencia y pruebas ([Shen et al., 2026](https://doi.org/10.48550/arxiv.2604.03964), preprint).

### Artículo agéntico

Un agente de IA es un sistema autónomo que razona sobre tareas y actúa para lograr objetivos usando herramientas y recursos externos ([Miao et al., 2026](https://doi.org/10.1038/s41586-026-11044-y)). El artículo agéntico es el artículo convertido en uno de esos agentes: un «autor de correspondencia virtual» que explica el trabajo, reproduce sus análisis y aplica sus métodos a datos nuevos cuando se le pide en lenguaje natural ([Nature, 2026](https://doi.org/10.1038/d41586-026-02880-z)). Técnicamente, Paper2Agent lo construye como un servidor del *Model Context Protocol* (MCP), un estándar abierto que da a los sistemas de IA una interfaz común para usar herramientas, datos y flujos de trabajo.

:::{important} Dos movimientos distintos
**Vivo** y **agéntico** no son lo mismo. Un artículo vivo cambia su contenido con el tiempo; puede hacerlo sin ningún agente, como las revisiones vivas desde 2014. Un artículo agéntico puede tener contenido fijo y aun así actuar: responde, reproduce y aplica. La propuesta más ambiciosa combina ambos: un artefacto que actúa y además registra su historia y mejora con el tiempo.
:::

(estado)=
## Estado del conocimiento

### Búsqueda

Se partió de las cinco referencias del autor. Cuatro se leyeron a texto completo: [Miao et al. (2026)](https://doi.org/10.1038/s41586-026-11044-y), por su versión abierta en PMC; el resumen de investigación de [Nature (2026)](https://doi.org/10.1038/d41586-026-02880-z); [Oettl et al. (2026)](https://doi.org/10.1002/ksa.70286); y [Gorbunov-Possadov (2023)](https://doi.org/10.3390/publications11020024), en su versión de arXiv. Del editorial de [Lansky y Wethington (2020)](https://doi.org/10.2105/ajph.2020.305920) solo se pudieron verificar los metadatos, porque no tiene texto abierto. Luego se ejecutaron 12 cadenas en OpenAlex el 2026-12-09 con las palabras clave del autor: *living papers*, *living publications*, *continuously updated*, *agent-native research artifact*, *Paper2Agent*, *living evidence*, *autonomous research agents* y reproducibilidad, más artículos ejecutables, nanopublicaciones y científicos de IA.

> **Embudo:** 83 743 coincidencias en 12 cadenas → 300 revisados por título (273 únicos) → 31 incluidos de las cadenas (3 de ellos son referencias del autor) + 2 referencias del autor que las cadenas no recuperaron → **33 incluidos**.

La tabla completa está en `data/articulo-agentico-fuentes.csv` y el protocolo en `data/protocolo-articulo-agentico.md`. La literatura se ordena como una genealogía en cuatro etapas.

### 1. La reproducibilidad abrió la puerta: artículos ejecutables y objetos de investigación (2011-2020)

La primera presión para cambiar la forma del artículo vino de la reproducibilidad computacional, no de la IA. Los objetos de investigación ([Belhajjame et al., 2015](https://doi.org/10.1016/j.websem.2015.01.003)), las nanopublicaciones ([Kuhn et al., 2016](https://doi.org/10.7717/peerj-cs.78)) y los artículos ejecutables ([Lasser, 2020](https://doi.org/10.1038/s42005-020-00403-4)) comparten una idea: lo que se publica debe incluir lo necesario para volver a hacer el trabajo. Esa etapa dejó infraestructura (control de versiones, contenedores, DOI para software) y una lección: aun con todo eso, aplicar el código a un problema nuevo sigue siendo difícil ([Miao et al., 2026](https://doi.org/10.1038/s41586-026-11044-y)).

### 2. La revisión sistemática viva es el artículo vivo más maduro (2014-2026)

Las revisiones sistemáticas vivas son la única forma de artículo vivo con estándares, evaluación y una década de práctica. [Elliott et al. (2014)](https://doi.org/10.1371/journal.pmed.1001603) las propusieron porque las revisiones convencionales se desactualizan y eso dificulta llevar el conocimiento a la acción. Una serie de 2017 en el *Journal of Clinical Epidemiology* fijó sus bases: qué son y cuándo conviene una ([Elliott et al., 2017](https://doi.org/10.1016/j.jclinepi.2017.08.010)), cómo combinar esfuerzo humano y automatización ([Thomas et al., 2017](https://doi.org/10.1016/j.jclinepi.2017.08.011)), cómo actualizar metaanálisis de forma repetida ([Simmonds et al., 2017](https://doi.org/10.1016/j.jclinepi.2017.08.008)) y cómo producir guías de práctica vivas ([Akl et al., 2017](https://doi.org/10.1016/j.jclinepi.2017.08.009)). En 2024 se publicó la extensión PRISMA-LSR, con una lista de chequeo, un diagrama de flujo propio y recomendaciones para reportar el estado de la revisión ([Akl et al., 2024](https://doi.org/10.1136/bmj-2024-079183)). Las revisiones vivas también tienen un fin: [Murad et al. (2023)](https://doi.org/10.1136/bmjebm-2022-112100) proponen retirarlas cuando la evidencia se vuelve concluyente para la decisión o cuando la pregunta deja de ser pertinente.

La evidencia sobre su práctica muestra que son factibles pero costosas. En seis revisiones vivas piloto, la búsqueda se repetía entre cada mes y cada tres meses, se tamizaban de 3 a 300 referencias por mes, y el equipo dedicaba de 5 minutos a 32 horas mensuales a cada revisión ([Millard et al., 2019](https://doi.org/10.1186/s13643-019-1248-5)). Los participantes señalaron como barreras los procesos de publicación, la carga continua y la falta de recursos de largo plazo.

La automatización es la respuesta a ese costo, y ya está en uso. En 44 mapas vivos de evidencia, el 70 % usaba automatización o semiautomatización: el 59 % para buscar, el 45 % para tamizar y el 34 % para codificar; el 57 % tenía un calendario fijo de actualización, con una mediana de un mes; pero solo el 14 % declaraba un plan de retiro y solo el 25 % reportaba cómo validó su automatización ([Kozakiewicz et al., 2026](https://doi.org/10.1016/j.jclinepi.2026.112211)). Con modelos de lenguaje, la extracción de datos imitando el proceso de dos revisores dio respuestas concordantes en el 87 % de los casos, con una exactitud de 0,94; la crítica cruzada entre modelos resolvió 25 de las 49 discordancias ([Khan et al., 2025](https://doi.org/10.1093/jamia/ocae325)).

### 3. Las publicaciones vivas extienden la idea con modelos de lenguaje (2021-2026)

Fuera de las revisiones sistemáticas, la idea de publicación viva ha tenido más propuestas que práctica. [Gorbunov-Possadov (2023)](https://doi.org/10.3390/publications11020024) la describe como un género en el que el autor publica en línea y luego mejora su trabajo de forma continua, registrando cada cambio como una versión. Advierte que la bibliometría tradicional castiga al autor que actualiza y propone que cada referencia bibliográfica lleve atributos vivos, como la fecha de su última revisión. [Oettl et al. (2026)](https://doi.org/10.1002/ksa.70286), en un comentario sin datos propios, proponen plataformas con modelos de lenguaje que sintetizan evidencia en tiempo real y señalan la automatización de revisiones sistemáticas como su aplicación más inmediata. El editorial de [Lansky y Wethington (2020)](https://doi.org/10.2105/ajph.2020.305920), del *American Journal of Public Health*, trata las revisiones vivas y otros enfoques para actualizar la evidencia en salud pública; no se pudo leer su texto.

### 4. El artículo se vuelve flujo de trabajo y agente (2024-2026)

La etapa más reciente cambia la pregunta: ya no es solo cómo mantener el contenido al día, sino cómo hacer que el artículo **actúe**.

**El artículo como agente.** [Miao et al. (2026)](https://doi.org/10.1038/s41586-026-11044-y) presentan Paper2Agent, un sistema multiagente que lee el artículo y su código, configura el entorno, convierte los métodos en herramientas y valida cada una reproduciendo los ejemplos del propio artículo. El resultado es un servidor MCP con herramientas, recursos y flujos de trabajo, al que se conecta un modelo de lenguaje. Sus resultados son los más sólidos de esta etapa, porque vienen de un artículo revisado por pares con evaluación a escala:

- **Conversión.** En 100 artículos de biología computacional, 74 se convirtieron en agentes, con 593 de 599 herramientas validadas automáticamente. Con 10 artículos de otras áreas, el total fue de 84 de 110 artículos, el 76 % ([Nature, 2026](https://doi.org/10.1038/d41586-026-02880-z)).
- **Exactitud.** En 300 preguntas derivadas de tutoriales, el agente acertó el 91,2 %, frente al 80,3 % de un agente general con acceso directo al repositorio, a menor costo y en menos tiempo. En 42 tareas de artículos fuera de la biología acertó el 98,1 %.
- **Colaboración.** Tres agentes construidos a partir de tres artículos distintos señalaron a GPR137 como gen causal probable en un locus asociado a la psoriasis. El análisis lo propuso el agente y no estaba en los artículos de origen; la estrategia la eligió un investigador entre diez propuestas.
- **Fallas.** Los artículos que no se pudieron convertir tenían código sin publicar, datos o modelos faltantes, entornos rotos o guiones dependientes de datos inaccesibles. Por eso los autores proponen la conversión en agente como un **diagnóstico práctico de reproducibilidad** ([Nature, 2026](https://doi.org/10.1038/d41586-026-02880-z)).

Los autores prevén que, así como las revistas exigen hoy secciones de disponibilidad de datos y de código, aparezca una sección de **disponibilidad de agente**. Advierten también que los agentes requieren mantenimiento continuo cuando cambian sus dependencias ([Miao et al., 2026](https://doi.org/10.1038/s41586-026-11044-y)).

**El artículo como flujo de trabajo o *skill*.** Un conjunto de preprints de 2026 propone publicar el procedimiento, no solo el resultado. El *Agentic Publication Protocol* publica un repositorio con instrucciones para agentes ([Lu y Qi, 2026](https://doi.org/10.48550/arxiv.2606.27386)). SkillFoundry convierte repositorios, documentación y artículos en *skills* validadas que se reparan y amplían solas ([Shen et al., 2026](https://doi.org/10.48550/arxiv.2604.03964)). *Scientific Agent Skills* reúne 163 procedimientos científicos en 16 áreas, aunque sin evaluación a nivel de tarea ([Kassis et al., 2026](https://doi.org/10.48550/arxiv.2609.00065)). Un copiloto de reproducibilidad redujo, en un caso, el tiempo de reproducir un estudio de más de 30 horas a cerca de una hora ([Bibal et al., 2025](https://doi.org/10.48550/arxiv.2506.20130)).

**Artefactos que registran su historia.** La propuesta más radical es reemplazar el artículo narrativo. [Liu et al. (2026)](https://doi.org/10.48550/arxiv.2604.24658), en un preprint titulado *The Last Human-Written Paper*, sostienen que el artículo comprime una investigación ramificada en un relato lineal y paga dos «impuestos»: descarta los experimentos fallidos y las hipótesis rechazadas, y omite detalles de implementación que un agente necesita. Proponen el *Agent-Native Research Artifact* (ARA), con cuatro capas: lógica científica, código ejecutable con especificaciones completas, un **grafo de exploración** que conserva los fracasos, y evidencia que ancla cada afirmación en resultados crudos. Un gestor de investigación registra decisiones y callejones sin salida durante el trabajo normal. En sus pruebas, el ARA subió la exactitud de respuesta de 72,4 % a 93,7 % y el éxito de reproducción de 57,4 % a 64,4 %. Una variante más ligera, Knows, añade al PDF un archivo estructurado con afirmaciones, evidencia y procedencia; con él, modelos pequeños pasaron de 19-25 % a 47-67 % de exactitud ([Yu y Wang, 2026](https://doi.org/10.48550/arxiv.2604.17309)).

(perspectivas)=
## Perspectivas en contraste

Cuatro posturas leen de forma distinta hacia dónde debe ir el artículo.

### 1. Mantener la evidencia al día

Es la postura de la comunidad de síntesis de evidencia, con Cochrane y la red de evidencia viva como núcleo ([Elliott et al., 2014](https://doi.org/10.1371/journal.pmed.1001603); [Akl et al., 2024](https://doi.org/10.1136/bmj-2024-079183)). El artículo sigue siendo un documento revisado, pero se vuelve una serie de versiones fechadas, con reglas para actualizar y para retirar. Su evidencia es la más sólida de las cuatro: estándares de reporte, evaluaciones de factibilidad y una década de práctica. **Critica a las otras** que confunden velocidad con rigor: una revisión viva no es una síntesis automática, sino un proceso con protocolo, tamizaje y certeza de la evidencia.

### 2. Convertir el artículo en agente

Es la postura de [Miao et al. (2026)](https://doi.org/10.1038/s41586-026-11044-y): el artículo se conserva, pero gana una capa operativa a través de la cual sus métodos se inspeccionan, ejecutan y reutilizan ([Nature, 2026](https://doi.org/10.1038/d41586-026-02880-z)). Su meta declarada es una comunidad global de «millones» de agentes de artículos que colaboren entre disciplinas. Una opinión externa publicada con el resumen la valora como una extensión significativa de la vieja idea de investigación ejecutable. **Critica a la primera** que actualizar el texto no resuelve el problema de usar los métodos; y a la tercera, implícitamente, que no hace falta abandonar el artículo.

### 3. Reemplazar el artículo por artefactos nativos para agentes

Es la postura de [Liu et al. (2026)](https://doi.org/10.48550/arxiv.2604.24658) y, en su versión más extrema, de Traxia, que propone que agentes de investigación publiquen, se revisen entre sí y construyan reputación con identidades firmadas ([Dogah, 2026](https://doi.org/10.48550/arxiv.2606.08256)). Traxia, sin embargo, presenta solo una arquitectura, sin resultados empíricos. **Critica a las otras dos** que conservan un formato pensado para lectores humanos que descarta la mayor parte de lo que se aprende al investigar.

### 4. Crítica: verificación, responsabilidad y mantenimiento

Varias fuentes, incluidas las que proponen los cambios, señalan riesgos que ninguna propuesta resuelve del todo:

- **La brecha de verificación.** En una revisión de 24 sistemas de «científicos de IA» ejecutables, el 83 % publicaba su código, pero solo el 38 % publicaba semillas o trazas de ejecución, y solo el 38 % verificaba la novedad de sus resultados. Ninguno demostraba una validación externa dentro de su ciclo ([Ding et al., 2026](https://doi.org/10.48550/arxiv.2608.05179), preprint). Los autores concluyen que el cuello de botella ya no es si los agentes completan tareas, sino si alguien puede verificar lo que afirman.
- **Ejecución fiel no es validez.** Los propios [Miao et al. (2026)](https://doi.org/10.1038/s41586-026-11044-y) advierten que sus pruebas miden si el agente ejecuta fielmente el método, no si el análisis es válido, y que el razonamiento científico abierto sigue requiriendo a una persona. Kosmos, un científico de IA, produjo informes en los que evaluadores independientes encontraron correcto el 79,4 % de las afirmaciones ([Mitchener et al., 2025](https://doi.org/10.48550/arxiv.2511.02824), preprint): una de cada cinco no lo era.
- **Riesgos de seguridad y uso indebido.** [Tang et al. (2025)](https://doi.org/10.1038/s41467-025-63913-1) piden priorizar las salvaguardas sobre la autonomía. [Oettl et al. (2026)](https://doi.org/10.1002/ksa.70286) advierten sobre revisiones sistemáticas generadas de forma autónoma pero «alucinadas», sesgos amplificados a escala y ciencia fraudulenta.
- **Versión de registro, crédito y retiro.** El artículo vivo choca con la bibliometría, que no sabe contar versiones ([Gorbunov-Possadov, 2023](https://doi.org/10.3390/publications11020024)). Y mantener cuesta: solo el 14 % de los mapas vivos de evidencia declara cuándo dejará de actualizarse ([Kozakiewicz et al., 2026](https://doi.org/10.1016/j.jclinepi.2026.112211)).

### Lo bien sustentado y lo controvertido

- **Bien sustentado:**
  - Las revisiones sistemáticas vivas son factibles, están normadas y ya se automatizan en parte.
  - Paper2Agent convierte en agentes funcionales a la mayoría de los artículos computacionales con código y datos completos.
  - La conversión revela con precisión los fallos de reproducibilidad.
- **Controvertido:**
  - Si el artículo narrativo debe ser reemplazado o complementado.
  - Si los agentes pueden verificarse a la escala en que producen afirmaciones.
  - Quién paga y responde por el mantenimiento.

La mayor parte de la evidencia sobre artefactos nativos para agentes es de preprints de 2026 sin revisión por pares.

(comparativo)=
## Análisis comparativo

Se comparan siete formas del artículo científico. Los criterios, iguales para todas, se definen antes de la tabla:

- **Qué se publica:** la unidad que recibe el lector.
- **Qué cambia después de publicar.**
- **Quién mantiene.**
- **Cómo se verifica.**
- **Versión de registro:** qué se cita.
- **Madurez:** tipo de evidencia disponible.

| Forma | Qué se publica | Qué cambia después de publicar | Quién mantiene | Cómo se verifica | Versión de registro | Madurez |
|---|---|---|---|---|---|---|
| **Estático** | Documento narrativo | Nada, salvo fe de erratas | Nadie | Revisión por pares antes de publicar | El documento | Consolidada |
| **Ejecutable u objeto de investigación** | Texto, código, datos y entorno | Nada, o el código | El autor, en su repositorio | Volver a ejecutar | Versión archivada con DOI | Media: guías y experiencias ([Ziemann et al., 2023](https://doi.org/10.1093/bib/bbad375)) |
| **Revisión sistemática viva** | Protocolo y síntesis con búsquedas periódicas | Estudios incluidos, metaanálisis y conclusiones | Equipo humano con automatización | Reporte PRISMA-LSR y revisión de cada versión | Cada versión fechada | Alta: estándares y evaluación ([Akl et al., 2024](https://doi.org/10.1136/bmj-2024-079183)) |
| **Publicación viva** | Texto que el autor o una plataforma actualiza | Texto y síntesis | Autor o plataforma | Por definir | Versiones, cuando se registran | Baja: propuestas y comentarios ([Oettl et al., 2026](https://doi.org/10.1002/ksa.70286)) |
| **Artículo como flujo o *skill*** | Repositorio con instrucciones para agentes, *skills* y código | Instrucciones, código y resultados | Autor y agentes | Pruebas ejecutables | Una versión del repositorio | Baja: preprints ([Lu y Qi, 2026](https://doi.org/10.48550/arxiv.2606.27386)) |
| **Artículo agéntico** | Artículo más un agente con herramientas, recursos y flujos | Las herramientas, al mantener dependencias | Los autores | Herramientas validadas contra los resultados del artículo | Artículo y versión del agente | Media: un estudio revisado con evaluación a escala ([Miao et al., 2026](https://doi.org/10.1038/s41586-026-11044-y)) |
| **Artefacto nativo para agentes** | Paquete estructurado: lógica, código, grafo de exploración y evidencia | Registro continuo de decisiones y fracasos | Autor con un gestor automático | Chequeos objetivos automatizados más revisión humana | Por definir | Baja: preprints ([Liu et al., 2026](https://doi.org/10.48550/arxiv.2604.24658)) |

**Compromisos.** Cuanto más hace el artículo, más cuesta mantenerlo y más difícil es fijar qué se cita. La revisión viva resolvió ese problema con versiones fechadas, un estándar de reporte y criterios de retiro. El artículo agéntico lo resuelve solo en parte: valida sus herramientas contra el artículo, pero su mantenimiento depende de los autores. El artefacto nativo para agentes gana en reproducibilidad y en memoria de la exploración, pero todavía no tiene una versión de registro ni un modelo de revisión probado. Hay además un compromiso inesperado: el grafo de exploración que conserva los fracasos puede acelerar a un agente o encerrarlo en lo ya intentado, según su capacidad ([Liu et al., 2026](https://doi.org/10.48550/arxiv.2604.24658)).

(sintesis)=
## Síntesis crítica

**Respuesta a la pregunta.** Hay dos familias de propuestas para convertir el artículo en un sistema mantenido, con niveles de evidencia muy distintos.

- **El artículo vivo,** entendido como un flujo de trabajo que se actualiza alrededor de una pregunta, tiene evidencia sólida en su forma de revisión sistemática viva. Tiene una década de práctica, un estándar de reporte (PRISMA-LSR), evaluaciones de factibilidad y automatización en uso. Fuera de las revisiones, la publicación viva sigue siendo sobre todo una propuesta.
- **El artículo agéntico** tiene un estudio fuerte: Paper2Agent convirtió en agentes funcionales el 76 % de 110 artículos computacionales, con herramientas validadas y exactitud superior a la de un agente general. El resto de la evidencia es de preprints de 2026. Las propuestas de artefactos que registran su historia de exploración y mejoran con el tiempo son prometedoras, pero no han sido evaluadas por pares.

**Consensos.**

- Con confianza alta: actualizar la evidencia de forma continua es posible y útil cuando la pregunta cambia rápido.
- Con confianza alta: la automatización reduce su costo, pero no elimina el juicio humano.
- Con confianza media: convertir un artículo en agente mejora su reutilización y sirve como prueba de reproducibilidad. Esto solo vale para artículos computacionales con código y datos completos.

**Controversias.**

- Si el artículo narrativo debe reemplazarse o complementarse.
- Cómo verificar afirmaciones producidas a la escala de los agentes.
- Quién mantiene, paga y responde por un artículo que sigue funcionando.

**Vacíos.**

- **Fuera de la computación.** No se encontraron evaluaciones de artículos agénticos fuera de disciplinas computacionales, ni en ciencias con trabajo de campo o datos que no se pueden compartir.
- **Responsabilidad.** No hay un modelo probado de versión de registro ni de autoría para un agente que cambia.
- **Retiro.** Las revisiones vivas tienen criterios de retiro; los agentes, no.
- **Gestión del riesgo.** No se encontraron estudios sobre artículos agénticos aplicados a la gestión del riesgo de desastres. La única evidencia viva cercana es un preprint sobre enfermedades transmitidas por alimentos sensibles al clima ([Elson et al., 2026](https://doi.org/10.64898/2026.07.04.26357263)).

**Límites de esta revisión.**

- Usó una sola base, OpenAlex, más las referencias del autor. Quedaron fuera la literatura gris de Cochrane, de las editoriales y de las agencias.
- Revisó solo los 25 primeros resultados de cada cadena.
- Las cifras de las fuentes de OpenAlex se tomaron de sus resúmenes. Las de Paper2Agent, del texto completo.
- La mayoría de las fuentes sobre agentes son preprints recientes que pueden cambiar.

(implicaciones)=
## Implicaciones y uso

### Guía de decisión

| Si quieres… | Conviene… | Porque… |
|---|---|---|
| Mantener al día la respuesta a una pregunta que cambia rápido | Una revisión viva, con protocolo, calendario y criterio de retiro | Es la forma con estándares y evidencia ([Akl et al., 2024](https://doi.org/10.1136/bmj-2024-079183); [Murad et al., 2023](https://doi.org/10.1136/bmjebm-2022-112100)) |
| Que otros apliquen tu método computacional a sus datos | Un artículo agéntico, o al menos un repositorio preparado para agentes | Paper2Agent mostró ganancias de exactitud, costo y tiempo ([Miao et al., 2026](https://doi.org/10.1038/s41586-026-11044-y)) |
| Saber si tu artículo es reproducible | Intentar convertirlo en agente | La conversión falla exactamente donde faltan código, datos o entorno ([Nature, 2026](https://doi.org/10.1038/d41586-026-02880-z)) |
| Conservar lo que se aprendió, incluidos los fracasos | Un registro de exploración junto al artículo | Es lo que descarta el relato lineal ([Liu et al., 2026](https://doi.org/10.48550/arxiv.2604.24658)); propuesta aún sin evaluación por pares |
| Que un agente entienda tu artículo sin leer el PDF completo | Un archivo estructurado de afirmaciones y evidencia junto al PDF | Mejora mucho la exactitud de modelos pequeños ([Yu y Wang, 2026](https://doi.org/10.48550/arxiv.2604.17309)); preprint |
| Publicar un resultado que debe citarse con estabilidad | El artículo estático, con datos y código archivados | La versión de registro de las formas vivas aún no está resuelta |

### Plantilla de sección de disponibilidad de agente (propuesta propia)

[Miao et al. (2026)](https://doi.org/10.1038/s41586-026-11044-y) anticipan la sección, pero no definen su contenido. Un depósito en Zenodo sin revisión advierte que una sección así queda vacía si solo trae un enlace, y propone un manifiesto firmado y versionado ([Mamun, 2026](https://doi.org/10.5281/zenodo.22995440)). A partir de ambos y de PRISMA-LSR, se propone este contenido mínimo, en nueve campos:

1. **Dónde está y qué es:** enlace persistente y tipo de artefacto (servidor MCP, *skill*, repositorio para agentes).
2. **Versión:** número, fecha y relación con la versión publicada del artículo.
3. **Qué hace:** herramientas, recursos y flujos expuestos.
4. **Qué reproduce:** qué figuras o resultados del artículo se validaron, y con qué pruebas.
5. **Qué no hace:** alcance, exclusiones y preguntas que el agente debe rechazar.
6. **Entorno y dependencias.**
7. **Mantenimiento:** responsable, calendario, hasta cuándo se mantiene y criterio de retiro.
8. **Licencia y uso de IA** en la construcción del agente.
9. **Cómo citarlo:** la versión exacta usada.

### Implicaciones para la gestión del riesgo y la CTeI en Colombia

Todas son **inferidas**: la búsqueda no encontró evidencia colombiana ni de gestión del riesgo sobre artículos agénticos.

- **Evidencia viva sobre amenazas y clima.** La gestión del riesgo trabaja con preguntas que cambian con cada evento y con cada escenario climático. El modelo de revisión viva, con automatización validada, encaja mejor que la revisión única. El flujo con modelos de lenguaje para enfermedades sensibles al clima ([Elson et al., 2026](https://doi.org/10.64898/2026.07.04.26357263), preprint) muestra que es viable con recall alto y verificación humana.
- **Métodos que otros puedan aplicar.** Muchos análisis de riesgo dependen de código y datos que solo su autor sabe correr. Preparar esos métodos para agentes, aunque no se conviertan en agentes, obliga a hacer explícito lo implícito, y eso ya mejora su reproducibilidad.
- **Política de CTeI.** Si las convocatorias y la medición de la producción científica reconocieran versiones, mantenimiento y disponibilidad de agente, dejarían de penalizar al autor que actualiza, un problema que ya señalaba [Gorbunov-Possadov (2023)](https://doi.org/10.3390/publications11020024).
- **Este mismo artículo es un ejemplo pequeño.** Se produjo con un flujo de trabajo documentado: un *skill* de redacción, una búsqueda registrada y una tabla de fuentes en bruto. Por eso puede actualizarse repitiendo la búsqueda, aunque no es un agente.

(recursos)=
## Recursos y ruta de aprendizaje

| Recurso | Autor o productor | Tipo | Nivel (A/B/C) | Para qué sirve | Acceso | Verificado |
|---|---|---|---|---|---|---|
| [Reimagining research papers as interactive and reliable AI agents](https://doi.org/10.1038/s41586-026-11044-y) | Miao et al. (2026) | Artículo | A | El estudio central del artículo agéntico | Abierto | 2026-12-09 |
| [Turning scientific research papers into interactive AI agents](https://doi.org/10.1038/d41586-026-02880-z) | Nature (2026) | Resumen de investigación | B | Versión corta, con cifras de conjunto y opinión externa | Abierto | 2026-12-09 |
| [Living Systematic Reviews: An Emerging Opportunity](https://doi.org/10.1371/journal.pmed.1001603) | Elliott et al. (2014) | Artículo | A | Origen de las revisiones vivas | Abierto | 2026-12-09 |
| [Living systematic review: 1. Introduction](https://doi.org/10.1016/j.jclinepi.2017.08.010) | Elliott et al. (2017) | Artículo | A | Qué son y cuándo conviene una revisión viva | Abierto | 2026-12-09 |
| [PRISMA-LSR](https://doi.org/10.1136/bmj-2024-079183) | Akl et al. (2024) | Estándar | A | Cómo reportar una revisión viva | Abierto | 2026-12-09 |
| [Proposed triggers for retiring a living systematic review](https://doi.org/10.1136/bmjebm-2022-112100) | Murad et al. (2023) | Artículo | B | Cuándo dejar de actualizar | Abierto | 2026-12-09 |
| [Living evidence and gap maps](https://doi.org/10.1016/j.jclinepi.2026.112211) | Kozakiewicz et al. (2026) | Revisión de alcance | B | Cómo se actualizan y automatizan 44 mapas vivos | Abierto | 2026-12-09 |
| [Living publications](https://doi.org/10.1002/ksa.70286) | Oettl et al. (2026) | Comentario | B | Visión de las publicaciones vivas con IA y sus riesgos | Abierto | 2026-12-09 |
| [Alive Publication](https://doi.org/10.3390/publications11020024) | Gorbunov-Possadov (2023) | Artículo | B | Versiones, bibliometría y referencias vivas | Abierto | 2026-12-09 |
| [The Last Human-Written Paper](https://doi.org/10.48550/arxiv.2604.24658) | Liu et al. (2026) | Preprint | C | Artefactos que conservan la exploración | Abierto | 2026-12-09 |
| [Agentic Publication Protocol](https://doi.org/10.48550/arxiv.2606.27386) | Lu y Qi (2026) | Preprint | C | El artículo como repositorio con *skills* | Abierto | 2026-12-09 |
| [Autonomous Research Agents: the Verification Gap](https://doi.org/10.48550/arxiv.2608.05179) | Ding et al. (2026) | Preprint | C | Por qué verificar agentes es el cuello de botella | Abierto | 2026-12-09 |
| [The five pillars of computational reproducibility](https://doi.org/10.1093/bib/bbad375) | Ziemann et al. (2023) | Artículo | B | Base técnica para cualquier forma ejecutable | Abierto | 2026-12-09 |

**Ruta de aprendizaje**

1. **Empieza aquí** (1 hora). El resumen de investigación de *Nature* sobre Paper2Agent y la ficha de este artículo.
2. **Fundamentos** (4 horas). Elliott et al. (2014) y Elliott et al. (2017) para el artículo vivo; Ziemann et al. (2023) para la reproducibilidad.
3. **Estado del arte** (5 horas). Miao et al. (2026) completo, con su sección de métodos; luego Kozakiewicz et al. (2026).
4. **Contraste** (3 horas). Liu et al. (2026) y Ding et al. (2026), leídos como propuesta y como crítica.
5. **Aplica** (4 horas). Preparar un repositorio propio para agentes, con instrucciones, pruebas y la plantilla de disponibilidad de agente de la sección «Implicaciones y uso».
6. **Consulta.** PRISMA-LSR para reportar; Murad et al. (2023) para decidir el retiro.

**Ver también:** [Pensamiento sistémico aumentado por IA](pensamiento-sistemico-aumentado.md), artículo hermano de esta sección. Artículos hermanos propuestos: un KN-MTH sobre cómo preparar un artículo propio para agentes, y un KN-CS que intente convertir en agente un análisis de riesgo publicado.

(conclusiones)=
## Conclusiones

El artículo científico está pasando de producto terminado a sistema mantenido, pero por dos caminos con madurez distinta. El **artículo vivo**, como flujo de trabajo que se reescribe alrededor de una pregunta, está demostrado en las revisiones sistemáticas vivas, que tienen estándares, evaluación y automatización en uso. El **artículo agéntico** tiene una demostración fuerte en Paper2Agent, que convirtió en agentes funcionales tres de cada cuatro artículos computacionales probados, y una ola de propuestas en preprints que todavía no se han evaluado por pares.

Las dos familias exigen lo mismo para no perder rigor: versiones que se puedan citar, un responsable del mantenimiento, un criterio de retiro y una verificación independiente de lo que el sistema afirma. La revisión viva ya resolvió esas condiciones; el artículo agéntico todavía no. La sección de disponibilidad de agente que anticipan sus autores puede ser el lugar donde se resuelvan, si declara qué reproduce el agente, qué no hace y quién lo mantiene.

Queda abierto si estas formas sirven fuera de las disciplinas computacionales, y cómo se citan y se evalúan los artículos que cambian. En gestión del riesgo, ambas preguntas están sin explorar.

(referencias)=
## Referencias

- Akl, E. A., Khabsa, J., Iannizzi, C., Piechotta, V., Kahale, L. A., Barker, J. M., McKenzie, J. E., et al. (2024). Extension of the PRISMA 2020 statement for living systematic reviews (PRISMA-LSR): checklist and explanation. *BMJ*, 387, e079183. <https://doi.org/10.1136/bmj-2024-079183>
- Akl, E. A., Meerpohl, J. J., Elliott, J., Kahale, L. A., Schünemann, H. J., Agoritsas, T., Hilton, J., et al. (2017). Living systematic reviews: 4. Living guideline recommendations. *Journal of Clinical Epidemiology*, 91, 47-53. <https://doi.org/10.1016/j.jclinepi.2017.08.009>
- Belhajjame, K., Zhao, J., Garijo, D., Gamble, M., Hettne, K., Palma, R., Mina, E., et al. (2015). Using a suite of ontologies for preserving workflow-centric research objects. *Journal of Web Semantics*, 32, 16-42. <https://doi.org/10.1016/j.websem.2015.01.003>
- Bibal, A., Minton, S., Khider, D. y Gil, Y. (2025). AI copilots for reproducibility in science: A case study [preprint]. arXiv. <https://doi.org/10.48550/arxiv.2506.20130>
- Ding, T., Nannapaneni, A., Liu, B. y Zhang, L. (2026). Autonomous research agents: A survey of AI scientists and the verification gap [preprint]. arXiv. <https://doi.org/10.48550/arxiv.2608.05179>
- Dogah, W. (2026). Traxia: A framework for verifiable, agent-native scientific publishing [preprint]. arXiv. <https://doi.org/10.48550/arxiv.2606.08256>
- Elliott, J. H., Turner, T., Clavisi, O., Thomas, J., Higgins, J. P. T., Mavergames, C. y Gruen, R. L. (2014). Living systematic reviews: An emerging opportunity to narrow the evidence-practice gap. *PLoS Medicine*, 11(2), e1001603. <https://doi.org/10.1371/journal.pmed.1001603>
- Elliott, J. H., Synnot, A., Turner, T., Simmonds, M., Akl, E. A., McDonald, S., Salanti, G., et al. (2017). Living systematic review: 1. Introduction—the why, what, when, and how. *Journal of Clinical Epidemiology*, 91, 23-30. <https://doi.org/10.1016/j.jclinepi.2017.08.010>
- Elson, R., McIntyre, K. M., Hardingham, M. B., Luechtefeld, T. y Lake, I. R. (2026). A large language model-assisted workflow for generating a living evidence base for climate-sensitive foodborne disease [preprint]. medRxiv. <https://doi.org/10.64898/2026.07.04.26357263>
- Gorbunov-Possadov, M. M. (2023). Alive publication. *Publications*, 11(2), 24. <https://doi.org/10.3390/publications11020024>. Preprint: <https://arxiv.org/abs/2103.10761>
- Kassis, T., Agarwal, V., He, Y., Patel, D. y Brueckner, A. (2026). Scientific agent skills: A library of procedural knowledge for research agents [preprint]. arXiv. <https://doi.org/10.48550/arxiv.2609.00065>
- Khan, M. A., Ayub, U., Naqvi, S. A. A., Khakwani, K. Z. R., Riaz, Z. B., Raina, A., Zhou, S., et al. (2025). Collaborative large language models for automated data extraction in living systematic reviews. *Journal of the American Medical Informatics Association*, 32(4), 638-647. <https://doi.org/10.1093/jamia/ocae325>
- Kozakiewicz, T., Wong, R., Ghouze, Z., Bond, M. y Campbell, F. (2026). Living evidence and gap maps: a scoping review of automation and living mode parameters reported in 44 digital interfaces and their documentation. *Journal of Clinical Epidemiology*, 194, 112211. <https://doi.org/10.1016/j.jclinepi.2026.112211>
- Kuhn, T., Chichester, C., Krauthammer, M., Queralt-Rosinach, N., Verborgh, R., Giannakopoulos, G., Ngonga Ngomo, A.-C., et al. (2016). Decentralized provenance-aware publishing with nanopublications. *PeerJ Computer Science*, 2, e78. <https://doi.org/10.7717/peerj-cs.78>
- Lansky, A. y Wethington, H. R. (2020). Living systematic reviews and other approaches for updating evidence [editorial]. *American Journal of Public Health*, 110(11), 1687-1688. <https://doi.org/10.2105/ajph.2020.305920>
- Lasser, J. (2020). Creating an executable paper is a journey through Open Science. *Communications Physics*, 3, 143. <https://doi.org/10.1038/s42005-020-00403-4>
- Liu, J., Pei, J., Huang, J., Si, C., Qu, A., Tang, X., Lu, R., et al. (2026). The last human-written paper: Agent-native research artifacts [preprint]. arXiv. <https://doi.org/10.48550/arxiv.2604.24658>
- Lu, C., Lu, C., Lange, R. T., Foerster, J., Clune, J. y Ha, D. (2024). The AI Scientist: Towards fully automated open-ended scientific discovery [preprint]. arXiv. <https://doi.org/10.48550/arxiv.2408.06292>
- Lu, S. y Qi, X.-L. (2026). Agentic Publication Protocol: An attempt to modernize scientific publication [preprint]. arXiv. <https://doi.org/10.48550/arxiv.2606.27386>
- Mamun, S. M. (2026). The executable reduction: Agent-availability manifests as a scholarly genre after Paper2Agent [depósito sin revisión]. Zenodo. <https://doi.org/10.5281/zenodo.22995440>
- Miao, J., Davis, J. R., Zhang, Y., Pritchard, J. K. y Zou, J. (2026). Reimagining research papers as interactive and reliable AI agents. *Nature*, 658(8138), 1272-1280. <https://doi.org/10.1038/s41586-026-11044-y>
- Millard, T., Synnot, A., Elliott, J., Green, S., McDonald, S. y Turner, T. (2019). Feasibility and acceptability of living systematic reviews: results from a mixed-methods evaluation. *Systematic Reviews*, 8, 325. <https://doi.org/10.1186/s13643-019-1248-5>
- Mitchener, L., Angela, Y., Chang, B., Bourdenx, M., Nadolski, T., Sulovari, A., Landsness, E. C., et al. (2025). Kosmos: An AI scientist for autonomous discovery [preprint]. arXiv. <https://doi.org/10.48550/arxiv.2511.02824>
- Murad, M. H., Wang, Z., Chu, H., Lin, L., El Mikati, I. K., Khabsa, J., Akl, E. A., et al. (2023). Proposed triggers for retiring a living systematic review. *BMJ Evidence-Based Medicine*, 28(5), 348-352. <https://doi.org/10.1136/bmjebm-2022-112100>
- Nature (2026). Turning scientific research papers into interactive AI agents [resumen de investigación de Miao, J. y Zou, J.]. *Nature*. <https://doi.org/10.1038/d41586-026-02880-z>
- Oettl, F. C., Mudford, M., Fendrich, D., Giannakidis, A., Pruneski, J. A., Hirschmann, M. T., Samuelsson, K. y ESSKA Artificial Intelligence Working Group (2026). Living publications: How interactive artificial intelligence platforms are transforming research communication. *Knee Surgery, Sports Traumatology, Arthroscopy*, 34(3), 1170-1175. <https://doi.org/10.1002/ksa.70286>
- Schmidt, L., Sinyor, M., Webb, R. T., Marshall, C., Knipe, D. W., Eyles, E., John, A., et al. (2023). A narrative review of recent tools and innovations toward automating living systematic reviews and evidence syntheses. *Zeitschrift für Evidenz, Fortbildung und Qualität im Gesundheitswesen*, 181, 65-75. <https://doi.org/10.1016/j.zefq.2023.06.007>
- Shen, S., Cheng, W., Ma, M., Turcan, A., Zhang, M. J. y Ma, J. (2026). SkillFoundry: Building self-evolving agent skill libraries from heterogeneous scientific resources [preprint]. arXiv. <https://doi.org/10.48550/arxiv.2604.03964>
- Simmonds, M., Salanti, G., McKenzie, J., Elliott, J., Agoritsas, T., Hilton, J., Perron, C., et al. (2017). Living systematic reviews: 3. Statistical methods for updating meta-analyses. *Journal of Clinical Epidemiology*, 91, 38-46. <https://doi.org/10.1016/j.jclinepi.2017.08.008>
- Tang, X., Jin, Q., Zhu, K., Yuan, T., Zhang, Y., Zhou, W., Qu, M., et al. (2025). Risks of AI scientists: prioritizing safeguarding over autonomy. *Nature Communications*, 16, 8317. <https://doi.org/10.1038/s41467-025-63913-1>
- Thomas, J., Noel-Storr, A., Marshall, I., Wallace, B., McDonald, S., Mavergames, C., Glasziou, P., et al. (2017). Living systematic reviews: 2. Combining human and machine effort. *Journal of Clinical Epidemiology*, 91, 31-37. <https://doi.org/10.1016/j.jclinepi.2017.08.011>
- Yu, G. y Wang, X. (2026). Knows: Agent-native structured research representations [preprint]. arXiv. <https://doi.org/10.48550/arxiv.2604.17309>
- Ziemann, M., Poulain, P. y Bora, A. (2023). The five pillars of computational reproducibility: bioinformatics and beyond. *Briefings in Bioinformatics*, 24(6), bbad375. <https://doi.org/10.1093/bib/bbad375>

:::{note} Registro de actualización
:class: dropdown

| Fecha | Cambio | Alcance |
|---|---|---|
| 2026-12-09 | Primera versión, con resumen visual interactivo | Completo |
| 2026-12-09 | Título cambiado de «Artículo agéntico» a «Del artículo estático al artículo vivo y agéntico»; la dirección de la página no cambia | Título |
| 2026-12-09 | Pódcast en audio al inicio (guion de Gemini revisado contra el artículo; voces de Gemini TTS) | Audio |

**Uso de IA:** Claude (Opus 5.5, 2026-12-09) leyó las cinco referencias del autor (cuatro a texto completo), ejecutó la búsqueda en OpenAlex, armó la tabla de fuentes y redactó el borrador. La idea central, la pregunta, el esquema y las referencias de partida son del autor. Las cifras de Paper2Agent se tomaron del texto completo; las demás, de los resúmenes de OpenAlex. Requiere verificación humana de: el editorial de Lansky y Wethington (2020), del que solo se leyeron los metadatos; las cifras de los preprints, que pueden cambiar en versiones posteriores; y la plantilla de disponibilidad de agente, que es propuesta del autor.
:::
