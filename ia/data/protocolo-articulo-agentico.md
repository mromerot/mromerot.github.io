# Protocolo de búsqueda: Del artículo estático al artículo vivo y agéntico

Ejecutado el 2026-12-09. Revisión narrativa con búsqueda documentada. Un solo revisor, con apoyo de IA.

1. **Pregunta central.** ¿Qué propuestas existen para que el artículo científico pase de documento fijo a sistema mantenido, como artículo vivo y como agente, qué evidencia las respalda y qué condiciones de rigor, versión y responsabilidad exigen?
   - Subpreguntas: ¿de dónde vienen las ideas de artículo ejecutable, vivo y agéntico? ¿Qué evidencia hay sobre revisiones sistemáticas vivas y sobre artículos convertidos en agentes? ¿Qué críticas y riesgos se documentan?

2. **Fuentes.**
   - Cinco referencias aportadas por el autor:
     - Miao et al. (2026), texto completo por PMC13716825.
     - Resumen de investigación de Nature (2026), PDF aportado por el autor.
     - Oettl et al. (2026), texto completo por Europe PMC y PDF aportado por el autor.
     - Gorbunov-Possadov (arXiv 2103.10761; versión publicada en 2023), texto completo del PDF de arXiv.
     - Lansky y Wethington (2020): solo metadatos; no hay texto abierto en PMC.
   - OpenAlex, con las palabras clave del autor. Por decisión del autor no se consultaron Scopus, Zotero, la hoja Vigilancia-CTeI ni la base RAG-GRD.

3. **Cadenas** (parámetro `search` de OpenAlex, por relevancia; tipos: artículo, revisión, libro, capítulo, preprint):

| Id | Cadena | Desde |
|---|---|---|
| k01 | "living papers" AND ("scientific publishing" OR publication OR article) | 2000 |
| k02 | ("living publication" OR "living publications" OR "living paper") AND ("AI agent" OR "AI agents" OR "large language model") | 2020 |
| k03 | "continuously updated" AND ("research article" OR "scientific article" OR publication) AND ("artificial intelligence" OR "large language model") | 2020 |
| k04 | "agent-native" AND (research OR science OR artifact) | 2022 |
| k05 | "Paper2Agent" | 2024 |
| k06 | ("living evidence" OR "living systematic review") AND ("artificial intelligence" OR automation OR "machine learning" OR "large language model") | 2014 |
| k07 | ("autonomous research agent" OR "AI scientist" OR "autonomous research agents") AND (publishing OR "scientific publishing" OR "peer review") | 2022 |
| k08 | reproducibility AND ("AI agents" OR "LLM agents") AND ("living paper" OR "living papers" OR "executable paper" OR "executable article") | 2018 |
| k09 | ("executable paper" OR "executable article" OR "executable research article") | 2010 |
| k10 | "living systematic review" AND (definition OR guidance OR methods) | 2014 |
| k11 | "nanopublication" OR "micropublication" OR "research object" AND (FAIR OR provenance) | 2010 |
| k12 | ("AI co-scientist" OR "agents for science" OR "scientific agents") AND (survey OR review OR perspective) | 2023 |

4. **Criterios.**
   - Inclusión: trata la forma del artículo científico (ejecutable, vivo, agéntico, nativo para agentes), las revisiones sistemáticas vivas y su automatización, los científicos de IA en relación con la publicación, o la reproducibilidad de artefactos.
   - Exclusión: homonimia de «living» (vida diaria, donantes vivos), aplicaciones clínicas o sectoriales sin relación con la forma del artículo, y textos sin resumen ni autoría verificables.

5. **Atajos y su efecto.**
   - Una sola base, más las referencias del autor. Se pierde literatura gris (Cochrane, editoriales) y producción en español.
   - Solo los 25 primeros resultados de cada cadena. La búsqueda de OpenAlex no es booleana estricta, así que los totales no miden la literatura pertinente.
   - Muchas fuentes sobre agentes son preprints de 2026 sin revisión por pares (nivel C); se advierte en el texto.
   - Las cifras de las fuentes de OpenAlex se tomaron de sus resúmenes; las de Paper2Agent, del texto completo.

**Embudo:** 83 743 coincidencias en 12 cadenas → 300 revisados por título (273 únicos) → 31 incluidos de las cadenas (3 de ellos son referencias del autor) + 2 referencias del autor que las cadenas no recuperaron → **33 incluidos**.
