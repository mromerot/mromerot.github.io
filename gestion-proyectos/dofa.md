---
title: DOFA
subtitle: Cómo construir una matriz DOFA con evidencia, cruzar sus cuatro dimensiones y convertirla en estrategias para un plan
author: Mauricio Romero Torres
date: 2026-09-12
date-modified: 2026-11-29
lang: es
keywords:
- DOFA
- FODA
- SWOT
- TOWS
- planeación estratégica
- análisis situacional
kn:
  tipo: MTH
  pregunta: ¿Cómo se construye una matriz DOFA rigurosa y cómo se convierte en estrategias para un plan?
  proposito: Guiar la construcción de una DOFA basada en evidencia, desde el alcance hasta el plan de acción, en proyectos y organizaciones de ciencia y de gestión del riesgo
  audiencia: Equipos de planeación, gerentes de proyecto, grupos de investigación y entidades públicas
  nivel: introductorio
  alcance: Método general; ejemplos en CTeI y gestión del riesgo de desastres en Colombia
  estado: en-revision
  fuentes-verificadas: 2026-11-29
  metodo-busqueda: Revisión narrativa; fuentes clásicas verificadas en OpenAlex
  hermanos:
  - gestiondeproyectos/swot.qmd
  - gestiondeproyectos/pestel.qmd
  - cyt/futures-toolkit/foda.qmd
tags:
- gestión de proyectos
- planeación estratégica
---

<!-- Migrado de MR-Web: gestiondeproyectos/dofa.qmd → gestion-proyectos/dofa.md (scripts/qmd_a_myst.py) -->

:::{note} Ficha del artículo

**Tipo:** KN-MTH · Metodología  ·  **Nivel:** introductorio  ·  **Estado:** en revisión

**Pregunta central:** ¿Cómo se construye una matriz DOFA rigurosa y cómo se convierte en estrategias para un plan?

**Resumen:** La matriz DOFA solo es útil si cada factor es específico y verificable y si sus cuatro dimensiones se cruzan para formular estrategias. El método tiene siete pasos, desde el alcance hasta el plan de acción. El paso que convierte el diagnóstico en planificación es el cruce de la matriz TOWS (Weihrich, 1982). La crítica más citada (Hill y Westbrook, 1997) y la reconstrucción de su origen participativo (Puyt et al., 2023) señalan el mismo riesgo: usar la DOFA como una lista de opiniones que nadie vuelve a usar.

**Fuentes verificadas el:** 2026-11-29  ·  **Palabras clave:** DOFA, FODA, SWOT, TOWS
:::

<div class="rv-lugar rv-src-dofa">Resumen visual interactivo del artículo</div>

(introduccion)=
## Introducción

La DOFA es probablemente la herramienta de planeación más usada y la más fácil de hacer mal. Cualquier equipo puede llenar cuatro casillas en una tarde. Pocos llegan a decisiones a partir de ellas. Este artículo responde **cómo se construye una matriz DOFA rigurosa y cómo se convierte en estrategias para un plan**, con un procedimiento paso a paso, una plantilla y un ejemplo resuelto. Está pensado para proyectos y organizaciones de ciencia, tecnología e innovación (CTeI) y de gestión del riesgo de desastres (GRD), pero el método es general.

El artículo se apoya en la documentación clásica del método, verificada en OpenAlex el 29 de noviembre de 2026: el origen reconstruido por Puyt et al. (2023), la matriz TOWS de Weihrich (1982), la crítica de Hill y Westbrook (1997), la revisión de Helms y Nixon (2010) y la variante cuantitativa de Kurttila et al. (2000). El paso a paso, la plantilla y el ejemplo son una propuesta del autor construida sobre esas fuentes.

(fundamentos-conceptuales)=
## Fundamentos conceptuales

La matriz DOFA (Debilidades, Oportunidades, Fortalezas y Amenazas), conocida también como FODA en varios países de habla hispana y como SWOT en inglés (*Strengths, Weaknesses, Opportunities, Threats*), es una herramienta de análisis estratégico que organiza en cuatro categorías los factores que afectan a una organización, un proyecto o incluso una persona. Su utilidad principal es distinguir entre dos ejes: el origen del factor (interno o externo) y su efecto (favorable o desfavorable).

- **Fortalezas**: capacidades y recursos internos que dan ventaja frente a los objetivos planteados.
- **Debilidades**: limitaciones o carencias internas que dificultan alcanzar esos objetivos.
- **Oportunidades**: condiciones externas favorables que se pueden aprovechar.
- **Amenazas**: condiciones externas desfavorables que pueden afectar negativamente los resultados.

Al cruzar estos dos ejes (interno/externo y favorable/desfavorable) se obtiene una matriz de cuatro cuadrantes que permite pasar de un simple diagnóstico a una lectura estructurada de la situación de partida antes de planear.

```{table} Los dos ejes de la matriz DOFA.

| | Favorable | Desfavorable |
|---|---|---|
| **Interno** (se controla) | Fortalezas | Debilidades |
| **Externo** (no se controla) | Oportunidades | Amenazas |
```

**Origen.** Durante décadas el origen de la DOFA se atribuyó de forma vaga a los trabajos de planeación corporativa del Stanford Research Institute (SRI) en los años sesenta y setenta, y con frecuencia a Albert Humphrey. Puyt, Lie y Wilderom (2023) reconstruyeron la historia con investigación de archivo y entrevistas a expertos. Atribuyen el enfoque original a **Robert F. Stewart**, del SRI, con el nombre **SOFT**: *Satisfactory* (lo satisfactorio que hay que proteger), *Opportunities* (oportunidades que abrir), *Faults* (fallas que corregir) y *Threats* (amenazas que frustrar). Más tarde se renombró SWOT. En la versión original, cada gerente escribía entre 8 y 10 asuntos clave de su unidad y los calificaba **con evidencia** en una de las cuatro categorías. Luego, subgrupos de gerentes dialogaban sobre esos asuntos, con la instrucción de incluir las necesidades de todas las partes interesadas, y sus propuestas alimentaban al comité de planeación. Es decir, la DOFA nació como un **proceso participativo de planeación de largo plazo**, no como una plantilla de cuatro casillas.

Parte de la popularidad de la matriz DOFA radica en que no exige herramientas sofisticadas ni conocimientos técnicos avanzados: basta con información confiable sobre el contexto interno y externo, y un ejercicio disciplinado de análisis colectivo. Sin embargo, esa misma simplicidad es también su principal riesgo. Cuando se construye de forma apresurada o sin evidencia, la matriz puede convertirse en una lista de opiniones subjetivas en vez de un insumo riguroso para la toma de decisiones. Por eso la DOFA no es un fin en sí misma, sino un punto de partida que debe alimentarse con información verificable y complementarse con otras herramientas de análisis.

(el-metodo-paso-a-paso)=
## El método paso a paso

Construir una matriz DOFA rigurosa implica siete pasos que van más allá de llenar cuatro casillas. Los cinco primeros producen el diagnóstico; el sexto lo convierte en estrategias; el séptimo, en un plan.

```{table} Los siete pasos de una DOFA basada en evidencia (propuesta del autor a partir de Weihrich, 1982, y Puyt et al., 2023).

| # | Objetivo | Entradas | Actividades | Salidas | Criterio para seguir |
|---|---|---|---|---|---|
| 1 | Definir objetivo y alcance | La decisión que se quiere apoyar | Escribir la pregunta estratégica; fijar unidad de análisis, horizonte y límites | Pregunta y alcance por escrito | Todos saben qué decisión alimenta la matriz |
| 2 | Diagnóstico interno | Indicadores, auditorías, entrevistas con el equipo | Identificar capacidades y carencias | Fortalezas y debilidades con su evidencia | Cada factor tiene un dato o una fuente |
| 3 | Diagnóstico externo | PESTEL, cinco fuerzas de Porter, *benchmarking* | Identificar condiciones del entorno | Oportunidades y amenazas con su evidencia | Ningún factor externo depende de la organización |
| 4 | Contraste colectivo | Listas de los pasos 2 y 3; personas que conocen la operación | Taller para completar, depurar y contrastar | Lista consolidada | La matriz no refleja solo a quien la elaboró |
| 5 | Priorizar y validar | Lista consolidada | Quitar duplicados, redactar cada factor de forma específica, ponderar | 3 a 5 factores por cuadrante | Cada factor es específico y verificable |
| 6 | Cruzar las dimensiones (TOWS) | Matriz priorizada | Combinar FO, DO, FA y DA | Estrategias | Cada estrategia usa factores de los dos cuadrantes que cruza |
| 7 | Plan y seguimiento | Estrategias | Asignar objetivos, indicadores, responsables y fecha de revisión | Plan de acción | Hay fecha para actualizar la matriz |
```

**Pasos 1 a 3: diagnóstico.** No es lo mismo analizar una organización completa que un proyecto específico o una línea de trabajo; el alcance determina qué información es relevante. Para el entorno interno son útiles las auditorías internas, las entrevistas con el equipo y la revisión de indicadores de desempeño. Para el entorno externo suelen usarse otras metodologías de análisis estratégico:

- **Análisis [PESTEL](/gestion-proyectos/pestel)**, que examina factores Políticos, Económicos, Sociales, Tecnológicos, Ecológicos y Legales del macroentorno.
- **Las cinco fuerzas de Porter**, para entender la competencia, el poder de negociación de proveedores y clientes, y las barreras de entrada o sustitución en un sector.
- **Benchmarking**, para comparar el desempeño propio con el de referentes o competidores.

**Pasos 4 y 5: trabajo colectivo y validación.** Los factores se recolectan y depuran en talleres o sesiones de lluvia de ideas con las personas que conocen de primera mano la operación y el contexto. Luego se priorizan, descartando duplicados o elementos poco relevantes, y se asegura que cada factor esté redactado de forma específica y verificable en vez de como una afirmación genérica. La matriz puede organizarse en el formato clásico de cuatro cuadrantes o en plantillas digitales (Miro, Canva, hojas de cálculo) que facilitan el trabajo colaborativo y la actualización periódica.

**Paso 6: el cruce.** La matriz DOFA, por sí sola, es una herramienta descriptiva: organiza la información pero no genera decisiones. El paso a la planificación ocurre cuando se cruzan sistemáticamente sus cuatro dimensiones en la **matriz TOWS** que propuso Weihrich (1982). En lugar de leer cada cuadrante por separado, se combinan de dos en dos para formular cuatro tipos de estrategia:

-   **Estrategias FO (Fortalezas-Oportunidades)**: estrategias ofensivas o de crecimiento, que usan las fortalezas internas para aprovechar oportunidades externas. Por ejemplo, usar una capacidad técnica consolidada para entrar a un mercado o convocatoria que recién se abre.
-   **Estrategias DO (Debilidades-Oportunidades)**: estrategias de reorientación, que buscan superar debilidades internas aprovechando oportunidades externas. Por ejemplo, aliarse con un socio externo para suplir una capacidad que la organización no tiene, mientras se aprovecha una oportunidad de financiación.
-   **Estrategias FA (Fortalezas-Amenazas)**: estrategias defensivas, que usan las fortalezas internas para reducir el impacto de amenazas externas. Por ejemplo, apoyarse en una reputación institucional sólida para enfrentar un contexto regulatorio más exigente.
-   **Estrategias DA (Debilidades-Amenazas)**: estrategias de supervivencia, orientadas a minimizar debilidades internas y evitar amenazas externas simultáneamente. Suelen ser las más difíciles de resolver y muchas veces implican decisiones de reducción de alcance, cierre de líneas de trabajo o búsqueda urgente de recursos.

**Paso 7: plan y seguimiento.** Cada estrategia resultante se traduce en objetivos, indicadores y responsables dentro de un plan estratégico, un plan de proyecto o un plan de acción institucional. No todas las combinaciones son igual de relevantes: los equipos de planeación suelen enfocar sus recursos en las estrategias FO (para crecer) y DA (para no comprometer la viabilidad de la organización), sin descuidar del todo las DO y FA. Como fortalezas, debilidades, oportunidades y amenazas cambian, la matriz debe actualizarse periódicamente para verificar si las estrategias siguen siendo pertinentes. Esto es especialmente relevante en la gestión de proyectos y en la gestión de riesgos, donde el entorno regulatorio, financiero o social puede cambiar con rapidez.

La infografía resume el método en cuatro momentos: diagnóstico (pasos 1 a 3), factores priorizados (4 y 5), cruce (6) y plan (7).

<div class="bloque-html bloque-src-gestion-proyectos-dofa-2"></div>

(tutorial-aplicado)=
## Tutorial aplicado

**Qué se necesita:** la pregunta estratégica, la información de los pasos 2 y 3, un grupo de 5 a 12 personas que conozcan la operación, entre dos y cuatro horas de taller, y una hoja de cálculo o un tablero colaborativo. No hace falta software especializado.

**Plantilla.** Copia la siguiente tabla en un documento compartido. La columna de evidencia es la que separa una DOFA útil de una lista de opiniones.

```markdown
Pregunta estratégica: ...
Unidad de análisis: ...        Horizonte: ...        Fecha: ...        Próxima revisión: ...

| Cuadrante   | Factor (específico y verificable) | Evidencia o fuente | Peso (1-3) |
|-------------|-----------------------------------|--------------------|------------|
| Fortaleza   |                                   |                    |            |
| Debilidad   |                                   |                    |            |
| Oportunidad |                                   |                    |            |
| Amenaza     |                                   |                    |            |

| Cruce | Estrategia | Factores que usa | Responsable | Indicador | Fecha |
|-------|------------|------------------|-------------|-----------|-------|
| FO    |            |                  |             |           |       |
| DO    |            |                  |             |           |       |
| FA    |            |                  |             |           |       |
| DA    |            |                  |             |           |       |
```

:::{warning} Ejemplo ilustrativo

El ejemplo que sigue es **ficticio**. Lo construyó el autor para mostrar el método. Los factores y las cifras no describen a ningún grupo real.
:::

**Caso del ejemplo.** Un grupo de investigación universitario en gestión del riesgo decide si se presenta a una convocatoria nacional para desarrollar un sistema de alerta temprana comunitario por avenidas torrenciales.

**Pasos 1 a 5: factores priorizados, con evidencia.**

| Cuadrante | Factor | Evidencia | Peso |
|---|---|---|---|
| Fortaleza | El grupo opera desde hace tres años una red de cinco pluviómetros en la cuenca | Serie de datos publicada en el repositorio del grupo | 3 |
| Fortaleza | Dos investigadoras tienen experiencia en trabajo comunitario en la zona | Proyectos terminados y actas de socialización | 2 |
| Debilidad | Nadie del equipo programa sistemas en tiempo real | Inventario de competencias del grupo | 3 |
| Debilidad | El grupo no tiene personal administrativo propio para gestionar el proyecto | Estructura del grupo | 2 |
| Oportunidad | La convocatoria financia sistemas de alerta con participación comunitaria | Términos de referencia | 3 |
| Oportunidad | El municipio pidió por escrito apoyo técnico en alertas | Oficio de la alcaldía | 2 |
| Amenaza | Plazo de postulación de cuatro semanas | Términos de referencia | 2 |
| Amenaza | Otras universidades de la región también se presentarán | Convocatorias anteriores | 1 |

**Paso 6: cruce TOWS.**

| Cruce | Estrategia | Factores que usa |
|---|---|---|
| FO | Postular un sistema construido sobre la red de pluviómetros existente, con la alcaldía como aliada | Red de pluviómetros + convocatoria + oficio del municipio |
| DO | Incorporar como socio a un grupo de ingeniería de sistemas que aporte la programación en tiempo real | Falta de programación + convocatoria |
| FA | Destacar los tres años de datos y el trabajo comunitario previo, que otros proponentes no tienen | Serie de datos + experiencia comunitaria + competencia |
| DA | Pedir a la oficina de proyectos de la universidad que gestione los trámites desde la primera semana | Sin personal administrativo + plazo corto |

**Paso 7: priorización y plan.** Con los pesos, las estrategias FO y DO reúnen los factores de mayor peso (3 + 3 + 2 y 3 + 3). En este ejemplo se ejecutan primero, y la DA se vuelve una condición para poder postular. La priorización por suma de pesos es una simplificación del autor. Para ponderar con más rigor, ver los métodos AHP, ANP y QSPM en [FODA y métodos cuantitativos](/gestion-proyectos/swot).

**Errores frecuentes del taller y cómo evitarlos:**

- **Factores genéricos.** Registrar «el equipo es bueno» en lugar de «el equipo cuenta con certificación en gestión de proyectos» o «el 80 % del personal tiene más de cinco años de experiencia en el área». Corrección: pedir la evidencia de cada factor en el momento en que se propone.
- **Confundir interno y externo.** Una convocatoria es una oportunidad, no una fortaleza. Corrección: preguntar si la organización controla el factor.
- **Quedarse en el diagnóstico.** Una matriz sin cruce no es un plan. Corrección: no cerrar el taller sin al menos una estrategia por cruce.

(variantes-y-alternativas)=
## Variantes y alternativas

La DOFA tiene variantes que corrigen sus debilidades y alternativas que responden a otras preguntas. Se comparan con los mismos criterios: qué agrega, qué exige y cuándo conviene.

```{table} Variantes y alternativas a la matriz DOFA.

| Método | Qué agrega a la DOFA básica | Qué exige | Cuándo conviene | Fuente |
|---|---|---|---|---|
| **SOFT** (versión original) | Proceso participativo: cada responsable aporta asuntos con evidencia y los discute con otros | Tiempo y participación de varias unidades | Planeación de largo plazo de una organización completa | Puyt et al. (2023) |
| **TOWS** | Cruce sistemático de cuadrantes para formular estrategias | Una DOFA ya priorizada | Siempre que la DOFA deba terminar en un plan | Weihrich (1982) |
| **A'WOT** (DOFA + AHP) | Pesos numéricos de factores y cuadrantes mediante comparaciones por pares | Facilitación y cálculo; participantes que comparen consistentemente | Decisiones con varias alternativas y actores que deben justificar prioridades | Kurttila et al. (2000); [FODA y métodos cuantitativos](/gestion-proyectos/swot) |
| **FODA con interrelaciones** (Futures Toolkit) | Analiza cómo se afectan los factores entre sí y conecta con el largo plazo | Un taller con sesión informativa previa | Políticas públicas y ejercicios de prospectiva | [GO-Science (2024)](/ciencia-tecnologia/prospectiva/futures-toolkit/foda) |
| **PESTEL** (alternativa parcial) | Análisis profundo solo del entorno externo | Información sectorial y de contexto | Como insumo del paso 3, no como reemplazo | [PESTEL](/gestion-proyectos/pestel) |
| **Escenarios** (alternativa) | Varios futuros posibles en lugar de una foto del presente | Más tiempo y método | Cuando el entorno es muy incierto y el horizonte largo | [Escenarios](/ciencia-tecnologia/prospectiva/futures-toolkit/escenarios) |
```

**Cuándo usar cuál.** Para un proyecto con una decisión concreta y poco tiempo, sirve la DOFA con TOWS. Para priorizar entre muchas estrategias con actores que discrepan, conviene A'WOT. Si el entorno cambia tanto que una foto del presente no basta, hacen falta escenarios, y la DOFA puede ser su punto de partida.

(limitaciones-y-errores-frecuentes)=
## Limitaciones y errores frecuentes

- **Listas que nadie usa.** Hill y Westbrook (1997) revisaron cómo la usaban empresas en la práctica y propusieron, con ironía, «retirarla del mercado» (*product recall*). Señalaron listas largas, genéricas, sin priorizar ni verificar, que casi nunca se usaban después en la estrategia. Es la crítica más citada al método.
- **Es una foto, no una película.** La matriz describe un momento. Si no se actualiza, el plan sigue estrategias que ya no responden a la realidad.
- **Clasificación ambigua.** Un mismo factor puede ser fortaleza y debilidad según el objetivo (un equipo pequeño es ágil, pero tiene poca capacidad). Por eso el paso 1 fija el objetivo antes de clasificar.
- **Sesgo de quien la construye.** Si la hace una sola persona o solo la dirección, refleja su visión. La versión original de Stewart era participativa justamente para evitarlo (Puyt et al., 2023).
- **No pondera.** La DOFA básica trata igual todos los factores. Las variantes cuantitativas corrigen esto a costa de más trabajo.
- **No reemplaza el análisis.** Organiza información, pero no produce información nueva. Su calidad depende de los diagnósticos de los pasos 2 y 3.

Pese a estas críticas, la revisión de Helms y Nixon (2010) encontró que la literatura académica sigue respaldando la DOFA como herramienta de planeación, y propuso líneas de investigación para fortalecer su base teórica.

(aplicaciones)=
## Aplicaciones

- **Empresas, países e industrias.** Helms y Nixon (2010) documentan que la DOFA se extendió de las empresas al análisis de países y sectores. Además se usa en casi todos los casos de negocios para la enseñanza y como herramienta de consultores y formadores.
- **Gestión de recursos naturales.** Kurttila et al. (2000) presentaron el método A'WOT con un caso de certificación forestal, un ejemplo temprano de la DOFA fuera de la empresa.
- **Política pública y prospectiva.** El Futures Toolkit del Gobierno británico la incluye entre sus herramientas para identificar prioridades e incertidumbres de largo plazo ([traducción en este sitio](/ciencia-tecnologia/prospectiva/futures-toolkit/foda)).
- **CTeI y gestión del riesgo en Colombia.** La DOFA es de uso corriente en planes institucionales, planes de desarrollo y proyectos. Un ejemplo es la DOFA del sistema de CTeI en gestión del riesgo que se construye para la Estrategia de CTeI en GRD de la UNGRD (en preparación), organizada en cinco categorías: financiación, infraestructura científica, talento humano, gobernanza de la ciencia y producción, transferencia y apropiación del conocimiento (trabajo del autor, no publicado).

**Límites de transferencia.** Lo que se transfiere es el procedimiento, no los factores: una DOFA hecha para una organización no sirve para otra, aunque trabajen en el mismo tema.

(recursos-y-ruta-de-aprendizaje)=
## Recursos y ruta de aprendizaje

Nivel de fuente: **A** canónica, **B** de apoyo, **C** de consulta.

```{table} Recursos para aprender y aplicar la matriz DOFA.

| Recurso | Autor o productor | Tipo | Nivel | Para qué sirve | Acceso |
|---|---|---|---|---|---|
| [*The origins of SWOT analysis*](https://doi.org/10.1016/j.lrp.2023.102304) | Puyt, Lie y Wilderom (2023) | Artículo | A | Origen y versión participativa original | Por verificar |
| [*The TOWS matrix*](https://doi.org/10.1016/0024-6301(82)90120-0) | Weihrich (1982) | Artículo | A | Método del cruce de cuadrantes | Por verificar |
| [*Exploring SWOT analysis – where are we now?*](https://doi.org/10.1108/17554251011064837) | Helms y Nixon (2010) | Revisión | A | Usos y críticas en la literatura académica | Por verificar |
| [*SWOT analysis: It's time for a product recall*](https://doi.org/10.1016/s0024-6301(96)00095-7) | Hill y Westbrook (1997) | Artículo | B | La crítica más citada | Por verificar |
| [*Utilizing the analytic hierarchy process (AHP) in SWOT analysis*](https://doi.org/10.1016/s1389-9341(99)00004-0) | Kurttila et al. (2000) | Artículo | B | Variante cuantitativa A'WOT | Por verificar |
| [FODA en el Futures Toolkit](/ciencia-tecnologia/prospectiva/futures-toolkit/foda) | GO-Science (2024), traducción no oficial | Guía oficial | A | Taller paso a paso con interrelaciones | Abierto |
| [FODA y métodos cuantitativos](/gestion-proyectos/swot) · [PESTEL](/gestion-proyectos/pestel) | Este sitio | Artículos | — | Ponderación y diagnóstico externo | Abierto |
| Videos de la lista de abajo | Canales de YouTube | Video | C | Introducción rápida | Abierto |
```

**Videos introductorios (nivel C, sin revisión):**

```{iframe} https://www.youtube.com/embed/NJqAEWgtjl0
:width: 100%
Qué es la Matriz DOFA: características, factores y ejemplos.
```

```{iframe} https://www.youtube.com/embed/WnvVNmio1OI
:width: 100%
Qué es y cómo se hace un análisis FODA en 9 pasos, con ejemplo práctico.
```

```{iframe} https://www.youtube.com/embed/7FuIjOPbMH4
:width: 100%
Matriz FODA y formulación de las estrategias correspondientes al análisis.
```

**Ruta de aprendizaje** (tiempos estimados por el autor):

1. **Empieza aquí** (30 minutos). La infografía de este artículo y el primer video.
2. **Fundamentos** (1 hora). Las secciones de fundamentos y del método paso a paso. Después, la versión original SOFT en Puyt et al. (2023).
3. **Aplica** (medio día). Haz la DOFA de un proyecto real con la plantilla del tutorial, incluido el cruce TOWS. Con un grupo, sigue el taller del [Futures Toolkit](/ciencia-tecnologia/prospectiva/futures-toolkit/foda).
4. **Prioriza con rigor** (1 a 2 días). El método A'WOT en Kurttila et al. (2000) y en [FODA y métodos cuantitativos](/gestion-proyectos/swot).
5. **Profundiza** (1 día). Las críticas de Hill y Westbrook (1997) y la revisión de Helms y Nixon (2010), para saber cuándo no usarla.

**Ver también:** [FODA y métodos cuantitativos](/gestion-proyectos/swot) · [PESTEL](/gestion-proyectos/pestel) · [Mapa de actores](/gestion-proyectos/mapa-actores) · [Estrategia](/gestion-proyectos/estrategia) · [Riesgos en proyectos](/gestion-proyectos/riesgos-proyectos).

(conclusiones)=
## Conclusiones

Una matriz DOFA rigurosa se construye en siete pasos. Primero se fija el objetivo. Luego vienen el diagnóstico interno y externo con evidencia, el contraste colectivo y la priorización de factores específicos y verificables. Al final, las cuatro dimensiones se cruzan (TOWS) para formular estrategias con responsables, indicadores y fecha de revisión. El cruce es lo que convierte el diagnóstico en planificación.

La historia del método refuerza la lección práctica. La DOFA nació como un proceso participativo en el que cada asunto se calificaba con evidencia (Puyt et al., 2023). Su crítica más conocida (Hill y Westbrook, 1997) describe justamente lo que pasa cuando se pierden esas dos condiciones. Para decisiones con muchas alternativas, las variantes cuantitativas permiten ponderar. Cuando el entorno es muy incierto, la DOFA es el punto de partida de un ejercicio de escenarios, no su reemplazo.

(referencias)=
## Referencias

- Government Office for Science. (2024). *The Futures Toolkit* (2.ª ed.). Elaborado en colaboración con SAMI Consulting. Gobierno del Reino Unido. <https://www.gov.uk/government/publications/futures-toolkit-for-policy-makers-and-analysts>
- Helms, M. M. y Nixon, J. (2010). Exploring SWOT analysis – where are we now? A review of academic research from the last decade. *Journal of Strategy and Management, 3*(3), 215-251. <https://doi.org/10.1108/17554251011064837>
- Hill, T. y Westbrook, R. (1997). SWOT analysis: It's time for a product recall. *Long Range Planning, 30*(1), 46-52. <https://doi.org/10.1016/s0024-6301(96)00095-7>
- Kurttila, M., Pesonen, M., Kangas, J. y Kajanus, M. (2000). Utilizing the analytic hierarchy process (AHP) in SWOT analysis — a hybrid method and its application to a forest-certification case. *Forest Policy and Economics, 1*(1), 41-52. <https://doi.org/10.1016/s1389-9341(99)00004-0>
- Puyt, R. W., Lie, F. B. y Wilderom, C. P. M. (2023). The origins of SWOT analysis. *Long Range Planning, 56*(3), 102304. <https://doi.org/10.1016/j.lrp.2023.102304>
- Weihrich, H. (1982). The TOWS matrix—A tool for situational analysis. *Long Range Planning, 15*(2), 54-66. <https://doi.org/10.1016/0024-6301(82)90120-0>

:::{note} Registro de actualización
:class: dropdown

| Fecha | Cambio | Alcance |
|---|---|---|
| 2026-09-12 | Primera versión con infografía | Completo |
| 2026-11-29 | Convertido a estructura KN-MTH. Se agregan tabla de pasos, tutorial con plantilla y ejemplo ilustrativo, variantes y alternativas, limitaciones, aplicaciones, recursos con ruta de aprendizaje, conclusiones y referencias. Se corrige el origen del método con Puyt et al. (2023). | Estructura y contenido |

**Uso de IA:** Claude Opus 5.5 (Anthropic) hizo la conversión el 29 de noviembre de 2026, a partir del texto del autor. Las seis referencias se verificaron en OpenAlex (existencia, datos bibliográficos y resumen cuando estaba disponible). Requiere verificación humana: el contenido de Hill y Westbrook (1997) y de Weihrich (1982), porque OpenAlex no tiene sus resúmenes y se describen según la literatura secundaria; el tipo de acceso de cada artículo; y el ejemplo ilustrativo.
:::
