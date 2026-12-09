# Protocolo de búsqueda: Pensamiento sistémico aumentado por IA

Ejecutado el 2026-12-09. Revisión narrativa con búsqueda documentada. Un solo revisor, con apoyo de IA.

1. **Pregunta central.** ¿Qué marcos teóricos y qué evidencia sostienen que la IA generativa amplía la capacidad de una persona para pensar sistémicamente, y bajo qué condiciones la amplía o la degrada?
   - Subpreguntas: ¿qué es pensamiento sistémico y qué es aumento cognitivo? ¿Qué dice la evidencia empírica sobre IA generativa en trabajo de conocimiento? ¿Pueden los modelos de lenguaje construir estructura sistémica (diagramas causales, análisis sistémico de seguridad)? ¿Qué riesgos cognitivos documenta la literatura?
2. **Bases.** Solo OpenAlex (API con clave personal), por decisión del autor. No se consultaron Scopus, Zotero, la hoja Vigilancia-CTeI ni la base RAG-GRD.
3. **Cadenas** (parámetro `search` de OpenAlex, ordenadas por relevancia; tipos: artículo, revisión, libro, capítulo, preprint):

| Id | Cadena | Desde |
|---|---|---|
| q01 | "systems thinking" AND ("large language model" OR "generative AI" OR ChatGPT OR "generative artificial intelligence") | 2022-11-01 |
| q02 | ("intelligence augmentation" OR "augmented intelligence" OR "human augmentation") AND ("large language model" OR "generative AI") | 2022-11-01 |
| q03 | ("causal loop diagram" OR "system dynamics" OR "systems map") AND ("large language model" OR LLM OR GPT) | 2022-11-01 |
| q04 | "cognitive offloading" AND ("generative AI" OR "large language model" OR ChatGPT) | 2022-11-01 |
| q05 | "critical thinking" AND ("generative AI" OR "large language model") AND ("knowledge work" OR "knowledge workers") | 2022-11-01 |
| q06 | ("extended mind" OR "distributed cognition") AND ("large language model" OR "generative AI") | 2022-11-01 |
| q07 | ("systemic risk" OR "complex systems") AND ("large language model" OR "generative AI") AND (disaster OR resilience) | 2022-11-01 |
| q08 | ("interdisciplinary" OR "transdisciplinary" OR "knowledge synthesis" OR "literature synthesis") AND ("large language model" OR "generative AI") AND (integration OR synthesis) | 2022-11-01 |
| q09 | ("productivity" OR "performance") AND ("generative AI" OR "large language model") AND ("field experiment" OR "randomized" OR "experimental evidence") | 2022-11-01 |
| q10 | ("illusion of understanding" OR "illusion of explanatory depth" OR "epistemic") AND ("artificial intelligence" OR "large language model") AND science | 2022-11-01 |
| q11 | "pensamiento sistémico" AND ("inteligencia artificial" OR "IA generativa") | 2020-01-01 |
| q12 | "systems thinking" AND (definition OR "conceptual framework" OR review) | 1950-01-01 |

   Además: búsqueda dirigida por título de 32 obras canónicas y estudios clave, y búsqueda de las frases exactas "augmented systems thinking", "AI-augmented systems thinking" y "pensamiento sistémico aumentado" con el filtro `title_and_abstract.search`.

4. **Criterios.** Inclusión: trata pensamiento sistémico, aumento o extensión de la cognición, IA generativa en trabajo de conocimiento, modelado sistémico con modelos de lenguaje o riesgos cognitivos de la IA. Exclusión: aplicaciones sectoriales sin relación con integración ni pensamiento sistémico (educación escolar, medicina clínica, marketing y similares) y textos sin autoría ni resumen verificables.

5. **Atajos y su efecto.**
   - Una sola base. Se pierden literatura gris (UNDRR, OCDE) y la producción colombiana sobre gestión del riesgo.
   - Se revisaron por título solo los 25 primeros resultados de cada cadena. La búsqueda de OpenAlex no es booleana estricta e incluye coincidencias parciales, así que los totales (653 535) no miden la literatura pertinente.
   - Un solo revisor y sin lectura de texto completo: las cifras se citan desde los resúmenes.

**Embudo:** 653 535 coincidencias en 12 cadenas → 300 revisados por título (287 únicos) → 20 incluidos de las cadenas. Más 26 de la búsqueda dirigida. **Total incluidos: 46.**
