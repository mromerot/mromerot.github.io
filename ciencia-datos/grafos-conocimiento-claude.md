---
title: Grafos de conocimiento con Claude
subtitle: 'De documentos a evidencia conectada: una guía visual en seis pasos, con su prompt de implementación'
author: Mauricio Romero Torres
date: 2026-11-26
date-modified: 2026-11-26
lang: es
resources:
- demos/grafos-conocimiento-claude.html
tags:
- inteligencia artificial
- grafos de conocimiento
- Claude
---

<!-- Migrado de MR-Web: datascience/grafos-conocimiento-claude.qmd → ciencia-datos/grafos-conocimiento-claude.md (scripts/qmd_a_myst.py) -->

<div class="bloque-html bloque-src-ciencia-datos-grafos-conocimiento-claude-1"></div>

(que-es-un-grafo-de-conocimiento-trazable)=
## Qué es un grafo de conocimiento trazable

Un grafo de conocimiento guarda lo que dicen muchos documentos como una red de **entidades tipadas** (personas, organizaciones, lugares, eventos, artefactos) unidas por **relaciones dirigidas** ("el Incidente 42 *afectó* al Sensor X"). Lo que lo vuelve útil para el trabajo técnico e institucional es que cada arista conserva el **ID del documento** que la sustenta. Así, cuando se le hace una pregunta al grafo, la respuesta llega con la ruta de evidencia que la respalda y no como una afirmación suelta.

Un modelo de lenguaje como Claude puede leer un corpus y proponer esas entidades y tripletas, pero el valor está en el proceso que lo rodea: un esquema definido antes de extraer, la resolución de identidades duplicadas, la verificación de cada hecho contra su fuente y una evaluación contra un conjunto de referencia. Esta entrada recrea, traducida al español, la guía visual del *Claude Cookbook* sobre construcción de grafos de conocimiento.

(la-guia-animada)=
## La guía animada

La animación recorre los seis pasos y resalta, en cada uno, la parte del grafo, la tarjeta y el bloque del prompt que le corresponden. Puede pausarse o elegirse un paso con las pestañas. El botón **Copiar como un solo prompt** copia las seis instrucciones listas para pegar.

<div class="bloque-html bloque-src-ciencia-datos-grafos-conocimiento-claude-2"></div>

[Abrir la guía en pantalla completa](demos/grafos-conocimiento-claude.html){target="_blank"}

(los-seis-pasos)=
## Los seis pasos

| Paso | Qué hace | Qué se verifica |
|------|----------|-----------------|
| 01 Extraer | Define tipos de entidad y un esquema JSON; extrae nombres, descripciones y tripletas con su fragmento de evidencia. | Que cada hecho esté respaldado por el texto, no solo que encaje en el esquema. |
| 02 Resolver | Une alias ("Sensor-X", "sensor x") en un ID canónico usando las descripciones. | Fusiones falsas; los nombres sin pareja se conservan como entidades únicas. |
| 03 Construir | Arma un multigrafo dirigido con nodos tipados y reescribe las relaciones con los IDs canónicos. | Extremos faltantes y evidencia duplicada; cada arista con predicado e ID de fuente. |
| 04 Perfilar | Para un nodo, reúne extractos y vecindario y redacta hechos clave anclados a la fuente. | Evidencia contradictoria y fechas inciertas, que se preservan en lugar de ocultarse. |
| 05 Consultar | Toma un vecindario acotado para la pregunta, serializa sus tripletas y responde desde ahí. | Que la respuesta cite la ruta (por ejemplo, Jon → Incidente 42 → Sensor X, fuentes C + D) y que diga cuándo el grafo no alcanza. |
| 06 Evaluar | Compara con un conjunto de referencia etiquetado y reporta precisión, exhaustividad y F1. | Entidades y relaciones por separado; hechos falsos (FP) y omitidos (FN). |

Las métricas del paso 6 son las habituales en extracción de información:

$$
P = \frac{VP}{VP + FP} \qquad R = \frac{VP}{VP + FN} \qquad F_1 = \frac{2PR}{P + R}
$$

(por-que-interesa-en-gestion-del-riesgo)=
## Por qué interesa en gestión del riesgo

Buena parte del conocimiento del riesgo vive disperso en informes de emergencia, actas de comités, evaluaciones de daños, boletines técnicos y bases de datos de eventos. Un grafo trazable permite preguntar, por ejemplo, qué instituciones intervinieron en eventos que afectaron a un mismo municipio o qué estudios sustentan un escenario de amenaza, y obtener la respuesta con los documentos de origen. La resolución de identidades es especialmente importante aquí: un mismo municipio, río o entidad aparece escrito de muchas formas en los reportes.

(recomendaciones-de-uso)=
## Recomendaciones de uso

- Empezar en local, con un corpus pequeño y un esquema cerrado, y ampliar solo cuando la evaluación lo justifique.
- Tratar la salida del modelo como una propuesta que se revisa: guardar la tabla de alias y la evidencia de cada fusión.
- Construir un conjunto de referencia, aunque sea modesto (50 a 100 hechos etiquetados a mano), antes de afirmar resultados.
- Reportar el uso real (tokens, tiempo, costo) y las limitaciones conocidas junto con los artefactos.

(fuente)=
## Fuente

Adaptación visual independiente de la guía *Knowledge Graph Construction with Claude* del Claude Cookbook: <https://platform.claude.com/cookbook/capabilities-knowledge-graph-guide>. El corpus del ejemplo es ficticio y no se ejecutó extracción con la API.
