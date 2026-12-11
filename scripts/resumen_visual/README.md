# Resúmenes visuales y cheat sheets de los artículos

Vinieron de MR-Web (`_resumen-visual/`) el 2026-12-11.

- `crc_base.py`: CSS y JavaScript comunes de los tableros (copiados una vez del tablero de referencia de la serie de cuadernos CRC; el portal ya no lee nada de otros repos).
- `kn_rv.py`: constructor común de los resúmenes visuales KN. Pone la insignia del tipo, la etiqueta de estatus epistémico y el enlace a la sección en cada caja, y la fila de acción. Admite de 4 a 8 cajas: si son impares, la última ocupa todo el ancho. Necesita una función `drawFlow()`. No lleva fila de contadores salvo que la especificación traiga `kp_js` (decisión del autor, 2026-11-30).
- `kn_cs.py`: constructor común de las hojas de referencia rápida. Una especificación produce el fragmento HTML y, si se quiere, el PDF con Typst. Los ejemplos con resultado se compilan o ejecutan; nunca se escriben a mano.

Cada artículo tiene su generador junto a sus datos: `<sección>/data/<tema>/resumen_visual/construir_<tema>.py` o `…/cheatsheet/construir_cheatsheet.py`. El generador recibe `crc_base.py` y la ruta del fragmento.

## Regenerar

```bash
python3 scripts/generar_html.py            # todos (menos los que consultan la red)
python3 scripts/generar_html.py dofa pnd   # solo los que contienen ese texto
python3 scripts/generar_html.py --comprobar
```

Los generadores y sus salidas están en `datos/generadores.yml`. Un artículo nuevo con resumen visual necesita:

1. su generador;
2. una entrada en ese registro, con destino `<sección>/_<slug>-resumen-visual.html`;
3. `<div class="rv-lugar rv-src-<slug>"></div>` en el artículo.

`verificar.py` falla si algún archivo no coincide con lo que produce su generador. Antes de publicar, prueba en Chrome a 1280 y 390 px: sin desborde y sin errores de JavaScript.
