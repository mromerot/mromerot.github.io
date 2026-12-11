---
title: FODA y métodos cuantitativos
lang: es
---

<!-- Migrado de MR-Web: gestiondeproyectos/swot.qmd → gestion-proyectos/swot.md (scripts/qmd_a_myst.py) -->

DOFA, FODA o SWOT es un análisis estratégico que organiza en cuatro categorías los factores que afectan a una organización, un proyecto o un sector, cruzando dos ejes: el origen del factor (interno o externo) y su efecto (favorable o desfavorable).

- **Strengths (Fortalezas)**: capacidades y recursos internos que dan ventaja frente a los objetivos.
- **Weaknesses (Debilidades)**: limitaciones o carencias internas que dificultan alcanzarlos.
- **Opportunities (Oportunidades)**: condiciones externas favorables que se pueden aprovechar.
- **Threats (Amenazas)**: condiciones externas desfavorables que pueden afectar los resultados.

La construcción de la matriz, el cruce de sus dimensiones en estrategias FO, DO, FA y DA, y las metodologías para levantar información interna y externa se explican en detalle en el [artículo sobre la matriz DOFA](/gestion-proyectos/dofa); este artículo asume esa base y se concentra en un problema distinto: cómo llevar un SWOT cualitativo hacia una decisión cuantificada y priorizada.

(por-que-integrar-swot-con-metodos-cuantitativos)=
## Por qué integrar SWOT con métodos cuantitativos

El SWOT clásico es, ante todo, una herramienta descriptiva: organiza factores en cuatro cuadrantes, pero no dice cuáles de esos factores importan más ni qué tan atractiva es una estrategia frente a otra. Esta limitación tiene consecuencias concretas en la práctica:

- **No hay ponderación**: una fortaleza menor y una fortaleza decisiva quedan registradas al mismo nivel dentro del cuadrante, salvo que alguien las jerarquice de forma manual y subjetiva.
- **No hay comparación objetiva entre estrategias**: cuando el cruce de dimensiones (FO, DO, FA, DA) genera varias estrategias candidatas, el SWOT no ofrece un mecanismo propio para decidir cuál ejecutar primero.
- **Depende fuertemente del juicio de quien lo elabora**: sin un mecanismo de agregación de opiniones expertas, el resultado final puede reflejar más la percepción individual que un consenso verificable.

Para resolver estas limitaciones, la literatura de gestión estratégica y de investigación de operaciones ha desarrollado un conjunto de métodos híbridos que combinan el SWOT con técnicas de decisión multicriterio. Estos métodos no reemplazan el SWOT: toman sus cuatro categorías como punto de partida y les añaden una capa de ponderación, comparación o priorización numérica. Las secciones siguientes describen los cinco enfoques más usados con ese propósito: AHP, ANP, análisis multicriterio general, SWOT difuso y QSPM.

(integracion-con-ahp-proceso-analitico-jerarquico)=
## Integración con AHP (Proceso Analítico Jerárquico)

El Proceso Analítico Jerárquico (AHP, por sus siglas en inglés) es el método más usado para ponderar los factores de un SWOT. Su lógica consiste en pedir a un grupo de expertos que hagan comparaciones por pares entre los factores, usando la escala de Saaty (de 1, igual importancia, a 9, importancia extrema de un factor sobre otro), en lugar de asignarles un peso directamente.

La integración SWOT-AHP suele seguir tres pasos:

1.  **Prioridad local de cada factor dentro de su grupo**: se comparan por pares las fortalezas entre sí, las debilidades entre sí, y así con oportunidades y amenazas, obteniendo un peso relativo de cada factor dentro de su propio cuadrante.
2.  **Prioridad del grupo**: se comparan por pares los cuatro grupos (F, O, D, A) entre sí, para saber, por ejemplo, si en el caso analizado las oportunidades pesan más que las fortalezas.
3.  **Prioridad global**: se multiplica la prioridad local de cada factor por la prioridad de su grupo, obteniendo un ranking único de todos los factores del SWOT, sin importar a qué cuadrante pertenecen.

Un elemento distintivo de AHP es el **índice de consistencia**: el método verifica matemáticamente qué tan coherentes fueron los juicios de comparación (por ejemplo, que si A se prefiere sobre B y B sobre C, no se prefiera C sobre A de forma contradictoria). Si la razón de consistencia supera un umbral aceptable (típicamente 0.10), se recomienda repetir las comparaciones antes de usar los resultados.

```{iframe} https://www.youtube.com/embed/gaML3XIHiGc
:width: 100%
Proceso Analítico Jerárquico (AHP): fundamentos del método de comparaciones por pares.
```

(integracion-con-anp-proceso-analitico-en-red)=
## Integración con ANP (Proceso Analítico en Red)

El Proceso Analítico en Red (ANP) es una generalización de AHP para los casos en que los factores del SWOT no son independientes entre sí. AHP asume una estructura jerárquica estricta (los grupos no interactúan entre ellos, solo con los criterios de nivel superior), pero en la práctica es común que una amenaza externa agrave una debilidad interna, o que una fortaleza determine qué tan aprovechable es una oportunidad. ANP reemplaza la jerarquía por una red, donde los factores y grupos pueden tener relaciones de dependencia e influencia mutua en cualquier dirección.

Metodológicamente, ANP se apoya en la construcción de una **supermatriz**, que recoge las prioridades relativas entre todos los elementos de la red (incluyendo las relaciones de un grupo consigo mismo, llamadas bucles internos). Esa supermatriz se pondera y se eleva a potencias sucesivas hasta obtener una **matriz límite**, cuyos valores estabilizados representan los pesos finales de cada factor una vez incorporadas todas las interdependencias.

La principal razón para preferir ANP sobre AHP en un SWOT es la sospecha (o evidencia) de que los cuatro grupos no son compartimentos aislados. El costo es una mayor complejidad de cálculo y una necesidad más alta de datos de comparación, por lo que ANP suele reservarse para análisis donde las interdependencias son un rasgo central del problema, y no un detalle secundario.

```{iframe} https://www.youtube.com/embed/M22tLa2_ICM
:width: 100%
Proceso Analítico en Red (ANP): decisiones con dependencias y retroalimentación.
```

(integracion-con-analisis-multicriterio)=
## Integración con análisis multicriterio

Una vez que el SWOT genera estrategias candidatas (por ejemplo, mediante el cruce FO-DO-FA-DA descrito en el artículo sobre la matriz DOFA), suele quedar pendiente una pregunta distinta a la que resuelven AHP o ANP: dado un conjunto de estrategias alternativas, ¿cuál es la mejor cuando se evalúa frente a varios criterios simultáneamente (costo, tiempo de implementación, riesgo, impacto esperado, recursos requeridos)? Esa es la pregunta que responde la familia de métodos de análisis de decisión multicriterio (MCDM, por sus siglas en inglés), entre los que destacan:

- **TOPSIS**: ordena las estrategias según su distancia a una "solución ideal" (la combinación hipotética de los mejores valores posibles en cada criterio) y a una "solución ideal negativa"; gana la estrategia más cercana a la primera y más lejana de la segunda.
- **PROMETHEE**: construye relaciones de preferencia entre pares de estrategias para cada criterio y las agrega en un ranking, permitiendo distintos grados de sensibilidad a las diferencias entre alternativas.
- **ELECTRE**: identifica relaciones de superioridad (*outranking*) entre estrategias, útil cuando no se quiere forzar una comparación numérica directa entre criterios muy distintos entre sí.
- **VIKOR**: busca una solución de compromiso cuando existen criterios en conflicto, priorizando cercanía al mejor desempeño posible en el conjunto de criterios.

En la práctica, estos métodos casi nunca se usan solos: los pesos de los criterios que necesitan como insumo suelen obtenerse justamente con AHP o ANP, de modo que es común encontrar combinaciones de dos etapas (por ejemplo, AHP para ponderar los criterios y TOPSIS para ordenar las estrategias resultantes del SWOT).

```{iframe} https://www.youtube.com/embed/p8WyEn14Cto
:width: 100%
Método de decisión multicriterio TOPSIS: cómo ordenar alternativas frente a varios criterios.
```

(swot-difuso-fuzzy-swot)=
## SWOT difuso (Fuzzy SWOT)

Tanto en el SWOT clásico como en su versión ponderada con AHP o ANP, se asume que los expertos pueden expresar sus juicios con números precisos. En la práctica, sin embargo, es habitual que las personas se sientan más cómodas describiendo la importancia de un factor en términos lingüísticos ("alta", "media", "baja") que asignándole un número exacto, y que exista incertidumbre genuina sobre la magnitud o la probabilidad de ocurrencia de un factor externo.

El SWOT difuso (*fuzzy SWOT*) responde a esa realidad usando la teoría de conjuntos difusos: en lugar de un número único, cada factor se representa mediante un **número difuso** (típicamente triangular o trapezoidal), que captura un rango de valores posibles con distintos grados de pertenencia. Los términos lingüísticos usados por los expertos se traducen a estos números difusos mediante escalas predefinidas, se agregan matemáticamente (por ejemplo, con operadores de mínimo, máximo o promedios ponderados difusos), y finalmente se **desdifusifican** para obtener un valor numérico único que sí puede compararse o rankear.

Este enfoque se combina frecuentemente con los métodos ya descritos, dando lugar a variantes como **Fuzzy AHP** (comparaciones por pares expresadas con números difusos en lugar de la escala de Saaty tradicional) o **Fuzzy TOPSIS** (donde tanto los pesos de los criterios como el desempeño de las estrategias se expresan como números difusos). La ventaja de estas variantes es que reducen la falsa precisión de forzar un juicio experto incierto a un número exacto; la desventaja es una mayor complejidad matemática y la necesidad de definir con cuidado las escalas lingüísticas y las funciones de pertenencia usadas.

```{iframe} https://www.youtube.com/embed/4uyTQtU_JEY
:width: 100%
Qué es la lógica difusa: funciones de membresía, reglas y aplicación en análisis de decisión.
```

(integracion-con-qspm-matriz-cuantitativa-de-planificacion-estrategica)=
## Integración con QSPM (Matriz Cuantitativa de Planificación Estratégica)

La Matriz Cuantitativa de Planificación Estratégica (QSPM, por sus siglas en inglés, también citada como MCPE o MPEC en español) proviene del marco de gestión estratégica propuesto por Fred David, en el que el análisis pasa por tres etapas: una etapa de insumos (matrices EFE e IFE, que resumen los factores externos e internos, de forma análoga a las oportunidades/amenazas y fortalezas/debilidades del SWOT), una etapa de ajuste (donde se ubica la matriz DOFA/TOWS junto con otras herramientas como la matriz interna-externa) y una etapa de decisión, en la que se aplica QSPM.

QSPM toma como insumo los factores internos y externos ya identificados y ponderados en el SWOT (los mismos pesos que, en muchos casos, se obtienen con AHP), y los cruza con un conjunto de **estrategias alternativas** generadas previamente. El procedimiento consiste en:

1.  **Listar los factores clave** (internos y externos) con su peso relativo, tomado directamente de las matrices EFE/IFE o del SWOT ponderado.
2.  **Asignar un Puntaje de Atractividad (AS)** a cada estrategia alternativa frente a cada factor, en una escala típica de 1 a 4, que refleja qué tanto esa estrategia responde específicamente a ese factor (1 = no atractiva, 4 = muy atractiva); si un factor no afecta la comparación entre estrategias, no se le asigna puntaje.
3.  **Calcular el Puntaje Total de Atractividad (TAS)** de cada estrategia, multiplicando el peso de cada factor por su puntaje de atractividad y sumando los resultados en todos los factores.
4.  **Comparar los TAS entre estrategias**: la estrategia con el TAS más alto se considera, en principio, la más atractiva dado el conjunto de factores internos y externos considerados.

A diferencia de AHP, ANP o los métodos MCDM generales, QSPM está pensado específicamente para el último paso del proceso de planeación estratégica: no pondera factores desde cero ni construye redes de dependencia, sino que ofrece un mecanismo explícito y trazable para decidir, entre varias estrategias ya formuladas a partir del SWOT, cuál merece priorizarse primero.

```{iframe} https://www.youtube.com/embed/pkFwI0zytX8
:width: 100%
Qué es la Matriz Cuantitativa de Planificación Estratégica (QSPM/MCPE) y cómo se construye.
```

(infografia-metodos-para-priorizar-un-swot)=
## Infografía: métodos para priorizar un SWOT

<div class="bloque-html bloque-src-gestion-proyectos-swot-1"></div>
