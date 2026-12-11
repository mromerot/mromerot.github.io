# Protocolo de búsqueda: Objetos virtuales de aprendizaje (OVA)

Ejecutado el 2026-12-11. Revisión narrativa con búsqueda documentada. Un solo revisor, con apoyo de IA.

1. **Origen y pregunta central.**
   - Semillas: la página anterior `educacion/ova.md`, migrada de MR-Web (definición, LOM/SCORM/ARIADNE, tipos por función y repositorios), y las ilustraciones interactivas de `ciencia-datos/ilustraciones.md`.
   - Pregunta elegida por el autor (opción 2 de tres propuestas, con la condición de explicar qué es un OVA): ¿Qué es un objeto virtual de aprendizaje y sigue vigente el concepto frente a los recursos educativos abiertos, el microaprendizaje, las simulaciones interactivas y los contenidos generados con IA?
   - Subpreguntas:
     - ¿Cómo se define hoy un OVA y en qué se diferencia de un REA?
     - ¿Qué dice la evidencia de 2023 a 2026 sobre animaciones, visualizaciones dinámicas y simulaciones?
     - ¿Qué cambia cuando el material lo hace una IA?
     - ¿Es un OVA una ilustración interactiva como las de `ciencia-datos/ilustraciones.md`?

2. **Fuentes.**
   - Hoja Vigilancia-CTeI (`buscar_vigilancia.py`, palabras: objeto virtual, learning object, educational resource, serious game, juego serio, animation, material didáctico, teaching material): 2 candidatos, 0 incluidos (no tratan de recursos educativos). Tabla: `vigilancia_2026-12-11.tsv`.
   - RAG-GRD (consulta bilingüe sobre objetos de aprendizaje, animación y simulación): sin fragmentos pertinentes.
   - OpenAlex (24 cadenas, abajo). Resultados en bruto: `ova-openalex-bruto_2026-12-11.json`.
   - Web: ficha del estándar IEEE 1484.12.1-2020, Recomendación UNESCO 2019 sobre REA, texto completo de Chiappe (2009) en Redalyc, metaanálisis de Berney y Bétrancourt (2016), EduTech Wiki para la paradoja de la reutilización.
   - No se consultaron Scopus ni Zotero.

3. **Cadenas** (parámetro `search` de OpenAlex, por relevancia; tipos: artículo, revisión, libro, capítulo, preprint; 25 primeros resultados de q01-q18 y 20 de q19-q24; desde 2023 salvo donde se indica):

| Id | Cadena | Desde |
|---|---|---|
| q01 | "learning object" OR "learning objects" | 2023 |
| q02 | "objeto virtual de aprendizaje" OR "objetos virtuales de aprendizaje" | 2023 |
| q03 | "objetos de aprendizaje" AND (definición OR diseño OR repositorio) | 2023 |
| q04 | "learning objects" AND (reusability OR metadata OR repository) | 2023 |
| q05 | "open educational resources" AND ("learning objects" OR reuse OR "systematic review") | 2023 |
| q06 | microlearning AND ("systematic review" OR "meta-analysis") | 2023 |
| q07 | ("interactive simulation(s)" OR PhET) AND learning AND (meta-analysis OR review OR experiment) | 2023 |
| q08 | (animation OR animations) AND learning AND (meta-analysis OR "systematic review") | 2023 |
| q09 | ("generative AI" OR ChatGPT OR "large language model") AND ("learning objects" OR "learning materials" OR "educational content") | 2023 |
| q10 | "interactive visualization" OR "explorable explanation(s)" | 2023 |
| q11 | "multimedia learning" AND (meta-analysis OR "cognitive theory") AND (interactivity OR animation) | 2023 |
| q12 | ("learning object(s)") AND (critique OR "reusability paradox" OR obsolete OR beyond) | 2019 |
| q13 | ("recursos educativos abiertos" OR REA) AND (objetos OR reutilización) | 2023 |
| q14 | xAPI OR cmi5 OR (SCORM AND (LMS OR interoperability)) | 2023 |
| q15 | ("learning object(s)") AND (quality OR evaluation) AND (instrument OR LORI OR rubric) | 2023 |
| q16 | ("disaster risk" OR "disaster education" OR "disaster preparedness") AND (simulation OR "serious game" OR "learning object" OR animation) | 2023 |
| q17 | H5P AND (learning OR interactive) | 2023 |
| q18 | ("AI-generated" OR "generative AI") AND (simulation OR visualization OR animation) AND (education OR learning) | 2024 |
| q19 | ("dynamic visualizations" OR "instructional animations") AND (meta-analysis OR "learner control" OR interactivity) | 2023 |
| q20 | "learning object" AND (Wiley OR definition OR "instructional design theory"), por citas | 2000 |
| q21 | "explorable explanations" OR "interactive articles" OR "interactive essays" | 2018 |
| q22 | ("recursos educativos digitales" OR "objetos virtuales de aprendizaje") AND Colombia | 2023 |
| q23 | ("learning objects" OR "objetos de aprendizaje") AND ("generative AI" OR ChatGPT OR LLM) | 2023 |
| q24 | ("interactive simulations" OR "computer simulations") AND (inquiry OR science) AND meta-analysis | 2023 |

4. **Criterios.**
   - Inclusión: definiciones y estándares de OVA y REA; revisiones o experimentos sobre animación, visualización dinámica, simulación, contenido interactivo, microaprendizaje y materiales generados con IA; críticas al concepto; aplicaciones en educación para desastres.
   - Exclusión: desarrollos de un OVA para una asignatura sin evaluación del aprendizaje; textos sin resumen; homónimos (detección de objetos en visión por computador, que dominó q20).
   - Jerarquía: A = estándar, síntesis sistemática, metaanálisis o experimento revisado por pares; B = revisado por pares con diseño más débil, ensayo conceptual o congreso; C = repositorio, wiki o sin revisión.

5. **Embudo.** 535 424 coincidencias en 24 cadenas → 570 revisados por título (522 únicos) → 28 incluidos de OpenAlex, leídos por su resumen, más 6 de la web → 34 incluidos. De ellos, 26 son de 2023 a 2026.

6. **Atajos y su efecto.**
   - Un solo revisor y lectura por resumen, salvo Chiappe (2009), leído completo. Algunas cifras vienen solo del resumen.
   - Solo 20 a 25 resultados por cadena, por relevancia: se pierden estudios pertinentes con poca coincidencia léxica.
   - Gran parte de la literatura iberoamericana sobre OVA son desarrollos de un recurso para un curso, sin grupo de control; se tamizó por título y se usaron sobre todo las revisiones.
   - La definición del MEN se tomó de Chiappe (2009), que la presenta como base de la propuesta nacional; no se halló en línea el documento original del MEN.
