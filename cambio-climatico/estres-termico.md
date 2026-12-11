---
title: Estrés térmico
subtitle: Más allá de la temperatura media, máxima y mínima
lang: es
---

<!-- Migrado de MR-Web: gcc/estres-termico.qmd → cambio-climatico/estres-termico.md (scripts/qmd_a_myst.py) -->

(por-que-la-temperatura-no-basta)=
# Por qué la temperatura no basta

La temperatura media, máxima o mínima del aire describe cuánto se calienta la atmósfera, pero no cuánto sufren las personas, los cultivos, el ganado o los arrecifes. Tres razones lo explican:

1.  **El cuerpo no responde solo al aire.** La humedad, el viento y la radiación cambian cuánto calor puede disipar una persona. Durante la ola de calor europea de mayo de 2026, el índice UTCI llegó a superar en hasta 4 °C la temperatura del aire en el pico diurno.
2.  **Importa la duración y la acumulación.** Un día de 38 °C aislado no equivale a cinco días seguidos, y un cuerpo o un coral expuesto a calor acumulado tiene menos margen de recuperación.
3.  **Importa la noche.** Las noches cálidas impiden la recuperación fisiológica (véase la sección sobre estrés diurno y nocturno).

Por eso la ciencia del clima y la gestión del riesgo usan **indicadores de estrés térmico**: variables que combinan intensidad, duración, umbrales locales y, en algunos casos, humedad, viento, radiación o aclimatación.

:::{note}

(nota-sobre-las-fuentes)=
## Nota sobre las fuentes
Las cifras de Emerton et al. (2026) se contrastaron con el texto del artículo en *Nature Climate Change* (noviembre de 2026). Las fórmulas de EHF, HWMId y DHW se presentan según las publicaciones originales y la documentación oficial citada; confirme en cada fuente los parámetros exactos antes de usarlas en un cálculo.
:::

(familias-de-indicadores)=
# Familias de indicadores

Los indicadores se agrupan según la pregunta que responden y las variables que incorporan.

(basados-en-temperatura-del-aire)=
## Basados en temperatura del aire

| Indicador | Qué mide | Uso típico |
|------------------|----------------------------------|------------------|
| **Días/noches sobre un umbral** (p. ej., días \> 30 °C, "noches tropicales" con mínima ≥ 20 °C) | Frecuencia de calor fuerte de día o de noche | Salud pública, estadísticas climáticas |
| **Percentiles locales** (p. ej., TX90p, TN90p) | Días o noches por encima del percentil 90 de la climatología local | Detección de anomalías relativas al clima del sitio |
| **Duración de olas de calor** (WSDI, HWF, HWD) | Número y largo de eventos con calor persistente | Planificación sectorial |
| **Calor acumulado** (grados-día sobre un umbral) | Suma de los excesos de temperatura sobre un umbral durante un periodo | Agricultura, energía, ecología |
| **EHF** | Calor extremo frente al percentil local y frente a los 30 días previos | Alerta temprana y salud |
| **HWMId** | Magnitud de una ola de calor combinando intensidad y duración | Comparación de eventos y proyecciones |

(con-humedad-viento-o-radiacion)=
## Con humedad, viento o radiación

| Indicador | Qué incorpora | Observación |
|------------------|----------------------------------|------------------|
| **Índice de calor / temperatura aparente** | Temperatura y humedad | Muy usado en servicios meteorológicos |
| **Temperatura de bulbo húmedo (Tw)** | Temperatura y humedad (límite de enfriamiento por sudor) | Referente para límites fisiológicos del calor húmedo |
| **WBGT** (temperatura de globo de bulbo húmedo) | Temperatura, humedad, viento y radiación | Estándar en salud ocupacional y deporte |
| **UTCI** (Universal Thermal Climate Index) | Temperatura, humedad, viento y radiación en un modelo fisiológico | Usado en Emerton et al. (2026); disponible en ERA5-HEAT |
| **THI** (Temperature-Humidity Index) | Temperatura y humedad | Estándar en ganadería |

(para-ecosistemas)=
## Para ecosistemas

| Indicador | Ámbito | Observación |
|------------------|-----------------|------------------------------------------|
| **Degree Heating Weeks (DHW)** | Corales, océano | Calor acumulado sobre el umbral de blanqueamiento |
| **Olas de calor marinas** (Hobday et al.) | Océano | Periodos de agua anormalmente cálida para la época del año |
| **Oxígeno disuelto y temperatura del agua** | Pesquerías y acuicultura | El calor reduce el oxígeno disuelto |
| **Umbrales fisiológicos de cultivos y ganado** | Agricultura | Véase la sección de impactos sectoriales |

(estres-diurno-y-nocturno)=
# Estrés diurno y nocturno

La evidencia global más reciente muestra que el calor nocturno crece al menos tan rápido como el diurno. Emerton et al. (2026), *Global heat stress intensification and its expanding footprint on the human population*, usan el reanálisis **ERA5-HEAT** (1950–2024) y el índice **UTCI**, y comparan la década 2015–2024 con los años setenta.

**Categorías UTCI utilizadas**

| Categoría  | UTCI    |
|------------|---------|
| Moderado   | ≥ 26 °C |
| Fuerte     | ≥ 32 °C |
| Muy fuerte | ≥ 38 °C |
| Extremo    | ≥ 46 °C |

**Hallazgos principales**

-   Las diez noches más cálidas del año se calientan a ≈0,32 °C por década, frente a ≈0,27 °C por década de los diez días más cálidos.
-   En las diez jornadas más cálidas del año, el UTCI máximo es hasta 4 °C mayor (localmente 5 °C) que en los setenta en Europa, el norte de África y la península arábiga; en el resto del mundo predominan aumentos de 2–3 °C.
-   Las regiones subtropicales (sur de Norteamérica, sur de Europa, África y Suramérica) suman hasta 50 días más al año con estrés térmico al menos fuerte.
-   El estrés térmico extremo es ≈2,5 veces más frecuente en Europa y Suramérica, el doble en Norteamérica y 1,8, 1,7 y 1,2 veces en África, Oceanía y Asia.
-   Es el primer análisis global que trata **juntos** los eventos diurnos y nocturnos (eventos compuestos), cada vez más frecuentes, severos y duraderos.
-   La proporción de población expuesta al menos un día de estrés extremo pasó de 16 % a 22 %, lo que equivale a unos 1000 millones de personas más al año que en los setenta, descontado el crecimiento poblacional.

**Limitaciones señaladas:** el UTCI modela un individuo de referencia estandarizado y no considera edad, composición corporal ni aclimatación. Además, ERA5-HEAT captura mal los extremos y los microclimas como las islas de calor urbanas, por lo que los autores consideran conservadoras sus estimaciones, sobre todo para ciudades.

**Lectura para este sitio.** El mismo valor de temperatura del aire puede corresponder a estrés muy distinto según la humedad, el viento y la radiación, y la noche es una dimensión del riesgo, no un detalle.

(calor-acumulado-y-severidad-de-eventos)=
# Calor acumulado y severidad de eventos

Dos preguntas distintas exigen indicadores distintos: cuánto calor se acumuló en un periodo (dosis) y qué tan severo fue un evento frente al clima local (magnitud). La tabla compara los cuatro indicadores más usados.

| Criterio | Calor acumulado (*cumulative heat*) | EHF | HWMId | DHW |
|------------|------------|------------|------------|------------|
| Qué cuantifica | Dosis térmica integrada durante un periodo | Exceso de calor y aclimatación reciente | Magnitud normalizada de olas de calor | Estrés térmico acumulado en arrecifes |
| Variable típica | Temperatura y umbral de referencia | Temperatura media diaria | Temperatura máxima diaria | Temperatura superficial del mar |
| Duración considerada | Definida por el estudio | Ventanas de 3 y 30 días | Días consecutivos del evento | Ventana móvil de 84 días |
| Unidades habituales | °C·día u otra unidad según definición | °C² | Índice adimensional | °C·semana |
| Umbral biológico específico | Solo si se define y valida | No es universal | No es universal | Calibrado para estrés de blanqueamiento coralino |
| Uso principal | Exposición acumulada | Severidad de olas de calor con relevancia sanitaria | Comparación de extremos térmicos | Blanqueamiento y mortalidad coralina |

(calor-acumulado)=
## Calor acumulado

**Idea.** Sumar, durante una ventana de tiempo, cuánto excede la temperatura (o un índice térmico) un umbral:

$$
CH = \sum_{t=1}^{N} \max\left(0,\; T_t - T_{umbral}\right)
$$

Es la lógica de los grados-día (de crecimiento, de enfriamiento) y la base conceptual de DHW.

-   **Utilidad:** captura intensidad y duración en un solo número; permite comparar temporadas; se adapta a distintos sectores cambiando el umbral y la variable (temperatura, UTCI, WBGT).
-   **Limitaciones:** el umbral decide el resultado y debe justificarse biológicamente; trata igual diez días leves que un día muy intenso; no incorpora aclimatación ni recuperación nocturna a menos que se calcule con variables nocturnas o compuestas.

**Explora los parámetros.** Mueva el umbral y la ola de calor, y observe cómo cambia el exceso y la dosis acumulada. Con una ola corta e intensa y una larga y suave se puede obtener un valor de CH similar, lo que ilustra la limitación anterior. La serie es sintética (ruido con semilla fija más una ola de calor).

<div class="bloque-html bloque-src-cambio-climatico-estres-termico-1"></div>

(excess-heat-factor-ehf)=
## Excess Heat Factor (EHF)

Propuesto por Nairn y Fawcett (2015) y usado en el servicio de olas de calor de Australia. Es el producto de dos índices:

$$
EHF = \max(0, EHI_{sig}) \times \max(1, EHI_{accl})
$$

-   $EHI_{sig}$: media de tres días de temperatura menos un percentil alto de la climatología local (el percentil depende de la versión del índice; la literatura cita T95 y otros).
-   $EHI_{accl}$: la misma media de tres días menos la media de los 30 días previos (aclimatación).
-   Hay ola de calor cuando EHF \> 0. La **severidad** se expresa como EHF dividido por el percentil 85 de los valores positivos de EHF en el periodo de referencia, lo que permite clasificar eventos como de baja intensidad, severos o extremos.

**Utilidad:** combina umbral local con un término de adaptación a los días recientes; se ha usado como métrica asociada a efectos en salud y es útil para alerta temprana. **Limitaciones:** usa solo temperatura (no humedad ni viento) y se diseñó en clima extratropical; las unidades (°C²) dificultan la comunicación; en el trópico, con baja variabilidad térmica, los percentiles se vuelven muy estrechos y probablemente requiere calibración local (consideración del autor, no verificada en las fuentes).

**Explora los parámetros.** Cambie el percentil del umbral, la intensidad y la duración de la ola, y active o desactive el término de aclimatación para ver cómo el factor $\max(1, EHI_{accl})$ amplifica los eventos que llegan tras días frescos. *Simplificación didáctica:* el percentil se calcula sobre la propia serie sintética de un año, no sobre una climatología de referencia de varias décadas.

<div class="bloque-html bloque-src-cambio-climatico-estres-termico-2"></div>

(hwmid-heat-wave-magnitude-index-daily)=
## HWMId (Heat Wave Magnitude Index daily)

Propuesto por Russo et al. (2015). Una ola de calor es una racha de al menos tres días con temperatura máxima por encima del percentil 90 de una ventana de 31 días centrada en cada día, según una climatología (p. ej., 1981–2010). A cada día se le asigna una magnitud diaria según qué tan alta es la temperatura respecto del rango intercuartil de los máximos anuales de un periodo de referencia, y el índice del evento es la suma de las magnitudes diarias. Conceptualmente:

$$
HWMId = \max_{\text{eventos}} \sum_{d \in evento} M_d
$$

**Utilidad:** integra intensidad y duración, **no se satura** al superar el máximo histórico, es comparable entre sitios y sirvió para proyectar la ocurrencia de olas extremas. **Limitaciones:** exige series diarias largas y homogéneas; se basa en temperatura máxima y no en humedad ni noche; y su sensibilidad depende de la normalización con el rango intercuartil, lo que debe revisarse en regiones de baja variabilidad.

**Explora los parámetros.** La serie sintética tiene 31 años de temperatura máxima diaria; los 30 primeros son la climatología de referencia y el año 31 contiene una ola de calor. Cambie el percentil, la duración mínima, la tendencia y la ola, y observe cómo cambian los eventos detectados y su magnitud. Un evento puede superar el umbral de percentil y tener magnitud 0 si su temperatura no supera el cuartil inferior de los máximos anuales. *Simplificación didáctica:* el ruido es un proceso autorregresivo sintético y se ignoran los años bisiestos.

<div class="bloque-html bloque-src-cambio-climatico-estres-termico-3"></div>

(degree-heating-weeks-dhw)=
## Degree Heating Weeks (DHW)

NOAA Coral Reef Watch define DHW como la **acumulación de estrés térmico sobre los corales** durante las 12 semanas previas:

-   **MMM:** media mensual máxima de la temperatura superficial del mar (TSM) en el sitio.
-   **HotSpot:** TSM menos MMM. Solo cuenta cuando HotSpot ≥ 1 °C.
-   **DHW:** suma de los HotSpot ≥ 1 °C en una ventana móvil de 12 semanas. Se expresa en °C-semanas.

**Umbrales operativos de NOAA:** 4 °C-semanas, blanqueamiento esperado en el arrecife; 8 °C-semanas o más, blanqueamiento con mortalidad probable de corales sensibles. En diciembre de 2023 se añadieron los niveles de alerta 3 a 5 tras el calor extremo de 2023.

**Utilidad:** es el mejor ejemplo de un indicador acumulado con umbral biológicamente anclado (MMM + 1 °C) y validado frente a eventos reales de blanqueamiento. **Limitaciones:** el umbral depende de la climatología histórica de cada píxel, de modo que no captura la aclimatación ni la adaptación de los corales; una ventana de 12 semanas puede subestimar eventos largos y modestos o eventos cortos e intensos; no describe efectos en otros organismos marinos, para los cuales se usan las olas de calor marinas y el oxígeno disuelto.

**Explora los parámetros.** Cambie el MMM, la anomalía y su duración, el HotSpot mínimo y la ventana de acumulación. Con una anomalía larga y modesta el DHW puede superar el umbral de 4 °C-semanas aunque ningún día sea extremo, y una ventana corta puede perder eventos prolongados. *Simplificación didáctica:* la climatología es una curva sinusoidal cuyo máximo diario es el MMM, y se acumulan valores diarios divididos entre 7.

<div class="bloque-html bloque-src-cambio-climatico-estres-termico-4"></div>

(impactos-por-sector)=
# Impactos por sector

(salud-humana-y-trabajo)=
## Salud humana y trabajo

El IPCC (AR6, GTII, cap. 7) concluye que el calor es un riesgo creciente para la salud, con **confianza muy alta**, debido a urbanización, aumento de extremos de alta temperatura y envejecimiento poblacional. También reporta, con confianza alta, que las horas potenciales de trabajo perdidas por calor aumentaron de forma significativa en las últimas dos décadas y que algunas regiones ya enfrentan condiciones de estrés térmico cercanas al límite de productividad laboral. El AR6 define como las condiciones en que un organismo absorbe calor en exceso por exposición a altas temperaturas del aire o del agua, o a radiación térmica; en mamíferos y aves, la combinación de calor, humedad alta y poco viento hace fallar la termorregulación (definición del glosario del GTI, citada por fuentes secundarias). La literatura asociada sobre calor húmedo (Tw, WBGT, índice de calor) muestra que la elección del índice cambia la magnitud del peligro estimado.

En el trabajo, el informe FAO-OMM (2026) estima que los días demasiado calurosos para trabajar podrían llegar a 250 al año en buena parte del sur de Asia, el África subsahariana tropical y partes de Centroamérica y Suramérica.

(agricultura-y-ganaderia)=
## Agricultura y ganadería

El informe conjunto *Extreme heat and agriculture* (FAO-OMM, abril de 2026) reporta:

-   **Ganadería:** el estrés comienza por encima de 25 °C en la mayoría de las especies comunes, y algo por debajo en aves y cerdos, que no se enfrían sudando.
-   **Cultivos:** las caídas de rendimiento comienzan por encima de 30 °C en la mayoría de los cultivos principales, y antes en papa y cebada.
-   **Recomendaciones:** selección de variedades y razas, ajuste de calendarios de siembra, sistemas de alerta temprana y servicios climáticos, protección financiera y protección social reactiva a choques.

El enfoque de la FAO es **sectorial y basado en umbrales fisiológicos**, no en un único índice. La nota de prensa consultada no menciona THI ni WBGT; el THI y sus rangos habituales (por debajo de 72 sin estrés, 72–79 leve, 80–89 moderado y más de 89 severo) provienen de guías de extensión universitaria (Texas A&M) y no de la FAO.

(oceanos-pesquerias-y-arrecifes)=
## Océanos, pesquerías y arrecifes

-   **Pesca:** el calor extremo reduce el oxígeno disuelto y puede causar fallo cardiaco en peces; más del 90 % del océano global sufrió al menos una ola de calor marina en 2025 (FAO-OMM, 2026).
-   **Olas de calor marinas:** según el IPCC (AR6, GTI, cap. 9), aumentaron en frecuencia durante el siglo XX (confianza alta), con un aumento aproximado al doble entre 1982 y 2016, y se volvieron más intensas y largas desde los años ochenta (confianza media). El capítulo retoma la evaluación del SROCC según la cual entre el 84 % y el 90 % de las ocurridas entre 2006 y 2015 se deben muy probablemente al calentamiento de origen humano.
-   **Arrecifes:** el indicador de referencia es DHW (véase la sección anterior).

(bosques-y-biodiversidad)=
## Bosques y biodiversidad

Para bosques y biodiversidad no hay un indicador único consolidado. Se combinan extremos térmicos, calor acumulado, déficit de presión de vapor (VPD), sequía y umbrales de tolerancia de las especies, para estimar daño fisiológico, mortalidad y alteraciones ecológicas.

La evidencia de mortalidad es más sólida para el efecto combinado de sequía y calor que para el calor aislado. Allen et al. (2010) hicieron la primera evaluación global de mortalidad de árboles atribuida a sequía y estrés térmico y advirtieron que los bosques pueden volverse vulnerables incluso en ambientes que no se consideran limitados por agua. El IPCC (AR6, GTII, cap. 2) concluye, con confianza alta, que el cambio climático de origen humano causó mortalidad de árboles inducida por sequía de hasta el 20 % entre 1945 y 2007 en el oeste de Norteamérica, el Sahel africano y el norte de África, y contribuyó a más de cien casos adicionales en África, Asia, Australia, Europa y América. Esa mortalidad se asocia con aumentos de temperatura, aridez y frecuencia de sequías, no con un índice térmico único. El AR6 también señala, con confianza alta, que las olas de calor y las sequías concurrentes se han vuelto más frecuentes (GTI, cap. 11), lo que respalda tratar el calor y la sequía como eventos compuestos.

:::{note}

(verificacion-de-fuentes-del-ipcc)=
## Verificación de fuentes del IPCC
Se contrastaron con el texto de los capítulos: GTII cap. 7 (salud), GTII cap. 2 (ecosistemas terrestres), GTI cap. 9 (olas de calor marinas) y GTI cap. 11 (eventos extremos). Siguen sin verificarse en el original la definición de «estrés térmico» del glosario del GTII y las afirmaciones sobre agricultura, que corresponderían al cap. 5 del GTII; la sección agrícola se apoya en el informe FAO-OMM. El VPD no apareció en el cap. 2 del GTII, por lo que su inclusión como indicador proviene de la literatura ecofisiológica y no del IPCC.
:::

(del-peligro-al-riesgo)=
# Del peligro al riesgo

Los indicadores describen el **peligro**. El riesgo requiere además **exposición** (personas, cultivos, activos, ecosistemas) y **vulnerabilidad** (edad, trabajo al aire libre, vivienda, isla de calor urbana, capacidad de adaptación). Dos marcos de código abierto ilustran cómo operacionalizar esa lógica.

-   **Evaluación probabilista (CLIMADA, ETH Zúrich).** Combina peligro × exposición × vulnerabilidad mediante funciones de impacto. Según la documentación consultada, sus módulos de peligro incluyen ciclones tropicales, tormentas invernales europeas, incendios y marejada, **sin un módulo específico para calor**. Aun así, permite construir un peligro a partir de ráster o xarray, de modo que un indicador (UTCI, EHF, DHW, días sobre umbral) puede cargarse como intensidad y asociarse a una función de impacto, por ejemplo mortalidad o pérdida de productividad. Su aporte es forzar a explicitar y calibrar esa función, que es el punto débil de los índices de calor. Queda pendiente verificar si hay desarrollos recientes de calor en el repositorio.
-   **Evaluación regional con cuadernos reproducibles (CLIMAAX).** Su flujo de olas de calor urbanas define el peligro con umbrales de temperatura máxima y mínima durante una duración mínima (EuroHEAT, con percentil 90 mensual durante al menos dos días y climatología 1971–2000, o `xclim`, con umbrales absolutos definidos por el usuario). La exposición se mide con la temperatura superficial terrestre de Landsat 8 a 30 m, y la vulnerabilidad con la población menor de 5 y mayor de 65 años (WorldPop, 100 m). El riesgo resulta de una matriz de 10 × 10 que expresa diferencias **relativas** entre zonas, no riesgo absoluto.

La diferencia práctica es que CLIMAAX prioriza flujos replicables con datos abiertos y solo usa frecuencia y duración de olas de calor, mientras que los indicadores fisiológicos más ricos (UTCI, WBGT) exigen variables adicionales de humedad, viento y radiación.

(que-conjunto-de-indicadores-recomendar)=
# Qué conjunto de indicadores recomendar

Para una evaluación que abarque salud humana, agricultura y ecosistemas no conviene elegir un único indicador. Una estructura modular permite comparar tendencias climáticas sin confundir la exposición con el impacto.

| Objetivo de evaluación | Indicadores principales | Resultado que interesa obtener |
|------------------|----------------------------|--------------------------|
| Salud humana | UTCI, WBGT o temperatura de bulbo húmedo; EHF como complemento | Intensidad, duración y frecuencia del estrés térmico |
| Olas de calor y cambio climático | HWMId, EHF, días por encima de umbrales y duración máxima | Evolución de la magnitud y persistencia de los eventos |
| Exposición acumulada | Calor acumulado, grados-hora o grados-día sobre umbral | Dosis térmica integrada en un periodo definido |
| Cultivos | Horas sobre umbral fisiológico, grados-día de calor, temperatura del dosel | Estrés en fases críticas y posibles pérdidas productivas |
| Ganadería | THI y duración de la exposición por encima de umbrales | Estrés térmico animal y efectos productivos |
| Arrecifes coralinos | DHW, anomalías de TSM y duración de olas de calor marinas | Riesgo de blanqueamiento y mortalidad |
| Bosques y biodiversidad | Extremos térmicos, calor acumulado, VPD, sequía y umbrales de tolerancia | Daño fisiológico, mortalidad y alteraciones ecológicas |
| Riesgo territorial | Indicador de peligro adecuado + exposición + vulnerabilidad | Distribución espacial de las consecuencias potenciales |

(consideraciones-para-colombia)=
# Consideraciones para Colombia

1.  **Combinar indicadores según el sector:** uno fisiológico (UTCI o WBGT), uno de severidad (EHF o HWMId) y uno acumulado (grados-día).
2.  **Incluir la noche.** Los eventos compuestos día-noche son el aporte más novedoso de Emerton et al. (2026).
3.  **Calibrar umbrales localmente.** Los umbrales de EHF y HWMId basados en percentiles se diseñaron en climas con fuerte estacionalidad; en el trópico andino y caribeño la variabilidad es pequeña y los percentiles pueden dar falsas alarmas o falsos silencios. Es necesario validar con datos de mortalidad, morbilidad o productividad.
4.  **Separar peligro de riesgo,** con exposición y vulnerabilidad explícitas.
5.  **Costas y océanos:** DHW para arrecifes y olas de calor marinas para el resto del ecosistema; son relevantes para el Caribe y el Pacífico colombianos.

(referencias)=
# Referencias

-   Emerton, R., Nicolas, J., Lombardi, A., Di Napoli, C., et al. (2026). Global heat stress intensification and its expanding footprint on the human population. *Nature Climate Change*, 16, 989–996. <https://www.nature.com/articles/s41558-026-02670-5>
-   ECMWF (2026). More people at risk from hazardous heat as global heat stress intensifies. <https://www.ecmwf.int/en/about/media-centre/2026/global-heat-stress-intensifies>
-   FAO y OMM (2026). *Extreme heat and agriculture*. Resumen en OMM: <https://www.wmo.int/news/media-centre/extreme-heat-pushes-agrifood-systems-brink>; informe: <https://library.wmo.int/idurl/4/69845>
-   NOAA Coral Reef Watch. Degree Heating Week product. <https://coralreefwatch.noaa.gov/product/5km/tutorial/crw10a_dhw_product.php>
-   Nairn, J. y Fawcett, R. (2015). The Excess Heat Factor: a metric for heatwave intensity and its use in classifying heatwave severity. *International Journal of Environmental Research and Public Health*, 12(1), 227–253. Ver también la guía de `thermofeel`: <https://thermofeel.readthedocs.io/en/2.3.0/guide/excessheat/>
-   Russo, S., Sillmann, J. y Fischer, E. M. (2015). Top ten European heatwaves since 1950 and their occurrence in the coming decades. *Environmental Research Letters*, 10, 124003. Ver también Russo et al. (2014), *Journal of Geophysical Research: Atmospheres*.
-   Allen, C. D., Macalady, A. K., Chenchouni, H., Bachelet, D., McDowell, N., Vennetier, M., et al. (2010). A global overview of drought and heat-induced tree mortality reveals emerging climate change risks for forests. *Forest Ecology and Management*, 259(4), 660–684. <https://doi.org/10.1016/j.foreco.2009.09.001>
-   IPCC (2021). *Climate Change 2021: The Physical Science Basis*. Grupo de Trabajo I, cap. 9 (<https://www.ipcc.ch/report/ar6/wg1/chapter/chapter-9/>) y cap. 11 (<https://www.ipcc.ch/report/ar6/wg1/chapter/chapter-11/>).
-   IPCC (2022). *Climate Change 2022: Impacts, Adaptation and Vulnerability*. Grupo de Trabajo II, cap. 2 (<https://www.ipcc.ch/report/ar6/wg2/chapter/chapter-2/>) y cap. 7 (<https://www.ipcc.ch/report/ar6/wg2/chapter/chapter-7/>). Síntesis divulgativa de mensajes de calor y salud: <https://heathealth.info/news/10-key-heat-health-messages-from-the-ipcc-ar6-report/>
-   CLIMADA. <https://climada-python.readthedocs.io/> y CLIMADA Petals <https://climada-petals.readthedocs.io/>
-   CLIMAAX Handbook. <https://handbook.climaax.eu/intro.html>; flujo de olas de calor urbanas: <https://handbook.climaax.eu/notebooks/workflows/heatwaves.html>
