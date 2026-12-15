# Fuentes Quarto de las páginas con código

Las páginas del portal que muestran resultados de Python o R son notebooks con las salidas guardadas
(`ciencia-tecnologia/tecnologia-innovacion/github-innovacion-grd.ipynb`, `ciencia-datos/graficas-python-r.ipynb`). MyST no ejecuta código,
así que su fuente es un `.qmd` que se ejecuta aquí y se convierte con:

    python3 scripts/qmd_a_notebook.py cyt/github-innovacion-grd.qmd ciencia-tecnologia/tecnologia-innovacion/github-innovacion-grd.ipynb --forzar
    python3 scripts/qmd_a_notebook.py datascience/graficas-python-r.qmd ciencia-datos/graficas-python-r.ipynb --forzar

Las rutas conservan la estructura de MR-Web (de donde vinieron el 2026-12-11) para que sigan valiendo sus enlaces
relativos y `datos/migradas.yml`. `cyt/data` es un enlace simbólico a `ciencia-tecnologia/data`: los datos están una
sola vez. Edita el `.qmd` de aquí, no el notebook. MyST no lee esta carpeta (no está en el índice).
