# Protocolo de búsqueda: El entrenador socrático

Ejecutado el 2026-12-10. Revisión narrativa con búsqueda documentada. Un solo revisor, con apoyo de IA.

1. **Origen y pregunta central.**
   - La idea viene de un video de Facebook que el autor compartió (https://www.facebook.com/share/v/1AHSPmH5Fj/). El video no se pudo revisar, porque Facebook no deja leer su contenido sin sesión. No se usa como fuente de evidencia.
   - Los tres párrafos semilla del autor (qué es la fricción cognitiva, cómo funciona el entrenador socrático, ejemplo de conversación) fijaron las afirmaciones que la revisión debía contrastar.
   - Pregunta (propuesta por la IA a partir de los párrafos semilla; pendiente de confirmación del autor): ¿Qué evidencia respalda que la fricción cognitiva es necesaria para aprender, cuándo la IA que entrega respuestas la elimina, y cómo debe diseñarse un entrenador socrático de IA que la produzca sin complacer ni abandonar al estudiante?
   - Subpreguntas:
     - ¿Qué dicen las dificultades deseables, el fracaso productivo y el efecto de evaluación?
     - ¿Qué efectos documentan los estudios sobre IA generativa y aprendizaje?
     - ¿Funcionan los tutores socráticos de IA, y qué los hace fallar?
     - ¿Qué riesgos añade la complacencia (sicofancia) de los modelos?

2. **Fuentes.** Solo OpenAlex, siguiendo el criterio del artículo anterior de la sección IA. No se consultaron Scopus, Zotero, la hoja Vigilancia-CTeI ni la base RAG-GRD, porque el tema no es de gestión del riesgo.

3. **Cadenas** (parámetro `search` de OpenAlex, por relevancia; tipos: artículo, revisión, libro, capítulo, preprint; 20 primeros resultados de cada una):

| Id | Cadena | Desde |
|---|---|---|
| q01 | "desirable difficulties" AND learning | 1994 |
| q02 | "productive failure" AND (learning OR instruction) | 2005 |
| q03 | "cognitive offloading" AND ("artificial intelligence" OR "generative AI" OR ChatGPT) | 2020 |
| q04 | ("generative AI" OR ChatGPT) AND "critical thinking" AND (students OR learners) | 2022 |
| q05 | Socratic AND ("large language model" OR LLM OR chatbot OR "AI tutor") | 2020 |
| q06 | "Socratic questioning" AND (learning OR education OR "critical thinking") | 1995 |
| q07 | ("generative AI" OR "GPT-4" OR ChatGPT) AND learning AND (guardrails OR "randomized controlled trial" OR "field experiment") | 2023 |
| q08 | sycophancy AND ("language model" OR "language models") | 2022 |
| q09 | ("AI tutor" OR "AI tutoring") AND (randomized OR experiment OR "learning gains") | 2023 |
| q10 | ("retrieval practice" OR "testing effect") AND meta-analysis | 2005 |
| q11 | "generation effect" AND meta-analysis | 1990 |
| q12 | "intelligent tutoring systems" AND meta-analysis | 2010 |
| q13 | ("metacognitive laziness" OR "cognitive debt" OR "cognitive atrophy") AND (AI OR ChatGPT OR "language model") | 2023 |
| q14 | ("self-explanation" OR "elaborative interrogation") AND (meta-analysis OR review) AND learning | 2000 |
| q15 | "cognitive offloading" AND "critical thinking" AND "AI tools" | 2024 |
| q16 | "generative AI" AND "critical thinking" AND "knowledge workers" | 2024 |
| q17 | "testing versus restudy" OR ("testing effect" AND "meta-analytic review") | 2010 |
| q18 | SocraticLM OR "Socratic teaching" AND "large language model" | 2023 |
| q19 | "illusion of competence" OR "fluency illusion" OR "illusion of explanatory depth" AND learning | 2000 |
| q20 | "overreliance" AND ("AI" OR "language model") AND ("decision making" OR learning) AND explanations | 2021 |

4. **Criterios.**
   - Inclusión: evidencia o teoría sobre el esfuerzo en el aprendizaje (dificultades deseables, fracaso productivo, evaluación, generación, autoexplicación); preguntas socráticas en la enseñanza; efectos de la IA generativa sobre el aprendizaje y el pensamiento crítico; tutores de IA y tutores inteligentes; complacencia de los modelos; dependencia de la IA en decisiones.
   - Exclusión: aplicaciones clínicas o sectoriales sin medida de aprendizaje; textos sin resumen; opiniones sin datos cuando había una fuente con datos sobre lo mismo.
   - Jerarquía: A = revisado por pares con diseño fuerte (experimento, ensayo, metaanálisis); B = revisado por pares con diseño más débil (encuesta, correlación, caso, ensayo conceptual); C = preprint o depósito sin revisión.

5. **Embudo.** 235 365 coincidencias en 20 cadenas → 400 revisados por título (385 únicos) → 39 incluidos, leídos por su resumen.

6. **Atajos y su efecto.**
   - Una sola base. Se pierde literatura en español y literatura gris (informes de la OCDE y la UNESCO, guías de universidades).
   - Solo los 20 primeros resultados de cada cadena. La búsqueda de OpenAlex no es booleana estricta, así que los totales no miden la literatura pertinente.
   - Las cifras se tomaron de los resúmenes. Cinco fuentes candidatas quedaron fuera porque no tenían resumen disponible (entre ellas, un experimento de dos años con Khanmigo y un estudio con un agente socrático en Computers & Education). Bertsch et al. (2007), Bisra et al. (2018) y Bjork y Bjork (2020) se citan solo por su tema, sin cifras, porque no tienen resumen en OpenAlex.
   - Una parte de la evidencia sobre IA es de preprints de 2025 y 2026.
