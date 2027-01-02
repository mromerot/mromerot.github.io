# Sistema de conocimiento (mromerot.github.io)

Portal personal en MyST (book-theme), publicado en https://mromerot.github.io/ con GitHub Actions.

## Cómo publicar cambios

1. `scripts/compilar.sh`: corre `construir.py`, `myst build --html` e `inyectar_js.py`.
2. `python3 scripts/verificar.py`: debe terminar en «Todo bien». Con `--sin-red` omite los enlaces externos.
3. Commit de todo lo generado y push a `main`. El workflow `.github/workflows/publicar.yml` compila y publica.
4. Comprobar que la ejecución en Actions termine bien y que la página cargue.

**Si cambias un artículo en MR-Web o un producto (libros, tableros, cuadernos), el portal no se entera hasta que repitas los pasos 1 a 3.**

El workflow no regenera nada: es la opción A. `construir.py` lee `../mis-sitios/MR-Web` y el historial de git de los repos vecinos, que no existen en GitHub Actions, así que lo generado se guarda en el repo:
- `datos/cache-myst/`: metadatos de los DOI y copias de las imágenes externas (`scripts/cache_myst.py`; `compilar.sh` la guarda y el workflow la restaura). Sin ella el despliegue puede tardar unos 10 min y las citas que doi.org no responde salen sin datos. Va en el commit; las imágenes son de terceros (no las cubre la licencia del repo)
- las páginas de sección `<id>.md` de la raíz (una por sección de `datos/secciones.yml`)
- los bloques `auto:` de `index.md` y `cambios.md`
- `estilo/sistema.css`
- `js/sidebar-animado.js`

## Reglas

- No hacer commit, push ni despliegue sin orden explícita del usuario. «Despliega los cambios» = los pasos 1 a 4.
- La cuenta de `gh` debe estar activa como **mromerot**. Si no, `gh auth switch --user mromerot && gh auth setup-git`. No volver a cambiarla a scr-ungrd.
- No mezclar repos ni productos de scr-ungrd en este portal.
- No editar a mano las páginas de sección de la raíz, `estilo/sistema.css` ni `js/sidebar-animado.js`: se generan.
  - Los cambios a las secciones se hacen en `datos/secciones.yml`.
  - Los estilos, en `estilo/fuente.css`.
  - El script del sidebar, en `js/sidebar-animado.plantilla.js`.
- Toda tarjeta lleva un ícono Lucide arriba a la izquierda (estilo vercel.com/docs). Se elige solo con `iconos_tarjetas` de `datos/secciones.yml` (ícono propio del producto o `icono:` en el front matter de MR-Web → `paginas` → `reglas` por palabras → `por_tipo` → `defecto`). Al añadir tarjetas, revisa el aviso «Tarjetas con ícono genérico» de `construir.py` y dales una regla; si nombras un ícono que no está en `estilo/iconos/`, corre `python3 scripts/traer_iconos.py`.
- El sidebar lleva solo íconos estáticos (máscaras CSS); los SVG animados del sidebar se quitaron porque en el celular salían duplicados.
- mystmd está fijado en 1.15.0, igual en local que en el workflow. El workflow usa Node 24 y acciones con Node 24 (checkout, setup-node y setup-python v7; upload-pages-artifact y deploy-pages v5). Los scripts inyectados (`sidebar-animado.js`, `filtro-tags.js`, `espanol.js`) dependen de clases y textos internos del tema: al subir de versión, revisar el sidebar y el filtro.
- Pages está configurado con fuente «GitHub Actions» (`build_type: workflow`).
- **Enlaces a una sección del mismo artículo:** MyST resuelve `[x](#rótulo)` en todo el proyecto y, si el rótulo se repite en otra página (las 10 secciones KN se llaman igual en todos los artículos), puede llevar a la otra página. Dale a la sección enlazada un rótulo con prefijo del artículo (`(sbn-estado-del-conocimiento)=`) y enlaza a ese. `verificar.py` (sección 7) falla si algún enlace cae en otra página. Los resúmenes visuales pueden seguir pidiendo el id sin prefijo: `js/resumen-visual.js` busca también `[id$="-<id>"]`.
- Los scripts inyectados arrancan cuando React ya enganchó la página (marca `__reactFiber` en `article`, carga completa y un momento libre); si cambian el HTML antes, React da el error #418.

## Artículos propios y objetos virtuales de aprendizaje

- Los artículos propios del portal van en la carpeta con el id de su sección (`ia/<slug>.md`, `educacion/<slug>.md`) y en el toc como hijos de la página de sección (`- file: ia.md` con `children:`). La dirección sigue la carpeta: `/educacion/<slug>`. `construir.py` les hace tarjeta en el grupo «Artículos del portal» de su sección, con título, subtítulo, `kn`, `date-modified` e `icono:` del front matter. El ícono del menú se añade en `fijos` de `construir.py`. IA es una sección sin MR-Web: solo tiene artículos propios.
- Una página migrada que se reescribe como artículo propio (p. ej. `educacion/ova.md`) pasa a «Artículos del portal» con dos líneas en `datos/secciones.yml`: su ruta del portal en `promovidos` y su ruta de MR-Web en `excluir`. Sigue en `datos/migradas.yml` para que la dirección vieja redirija.
- Resumen visual: `<sección>/_<slug>-resumen-visual.html` → `/rv/<slug>.html`, en el artículo `<div class="rv-lugar rv-src-<slug>"></div>`.
- Objeto virtual de aprendizaje (HTML, CSS y JS puros, sin servidor): `<sección>/_<slug>-ova.html` → `/ova/<slug>.html` (lo copia `inyectar_js.py`), en el artículo `<div class="ova-lugar ova-src-<slug>"></div>`. `js/resumen-visual.js` lo monta como iframe visible; el OVA ajusta su alto y pide ir a una sección con los mismos mensajes que el resumen visual (`rvAlto`, `rvIr`, `rvTema`).

## Páginas migradas desde MR-Web

- `python3 scripts/qmd_a_myst.py <ruta MR-Web> <ruta portal> --toc [--padre <archivo.md>]` convierte una página de Quarto a MyST, copia sus imágenes (las de otras carpetas a `recursos-mrweb/`), la registra en `datos/migradas.yml` y la agrega al menú. Sale con código 2 si dejó algo marcado `<!-- MIGRAR -->`. `--indice` solo registra un índice de MR-Web que reemplaza una página de sección (p. ej. `grd/index.qmd → desastres.md`).
- **Una vez migrada, la página del portal es la fuente:** se edita aquí, no en MR-Web. No reconvertir con `--forzar` una página que ya tenga cambios a mano (`vida-laboral/herramientas.md`, `vidalaboral.md`: títulos; `desastres/gestiondelriesgo.md`: DOI en español de la OCDE por `hdl.handle.net`, porque MyST cambia los DOI de doi.org por los que da su metadato).
- `construir.py` lee el archivo del portal para las tarjetas de páginas migradas y enlaza a `/sección/…`.
- **HTML a medida de MR-Web** (bloques ```` ```{=html} ```` e `{{< include x.html >}}`): lo simple (sin `<style>`, `<svg>`, `<script>`, clases ni rutas locales) pasa tal cual, porque MyST conserva `div`, tablas, `details` e `iframe`. Lo demás va a `bloques-html/<página>-<n>.html`, un documento completo que `inyectar_js.py` copia a `/bloque/` y `js/resumen-visual.js` monta como iframe visible con `<div class="bloque-html bloque-src-<id>">`. Sus archivos van a `bloques-html/recursos/`. `bloques-html/` lo genera el conversor: no editarlo a mano.
- **Resúmenes visuales de MR-Web:** el conversor quita su `<details>` y les agrega el contrato del portal (alto, tema, «ir a la sección»): `_<slug>-resumen-visual.html` junto a la página. Si el texto del `rv-lugar` no está vacío, es el título del desplegable (Plan Nacional de Desarrollo tiene 8). En los iframes, los manejadores de `resize` solo corren cuando cambia el ancho, porque si no el contenido que se redibuja con el alto crece sin fin.
- También convierte `<details><summary>` en `{dropdown}` (MyST no lee el Markdown dentro de HTML), Tableau Public en iframe directo y `.bib` con citas `[@clave]`. Los notebooks (`.ipynb`, con salidas guardadas) se copian tal cual y MyST los muestra sin ejecutarlos.
- **Páginas con código** (el portal no ejecuta nada):
  - Python o R → `python3 scripts/qmd_a_notebook.py <ruta en fuentes/> <ruta portal .ipynb> --toc [--padre …]`: convierte la fuente Quarto de `fuentes/`, ejecuta sus bloques con Jupyter junto a sus datos (kernel `python3` o `ir`), resuelve las expresiones en línea `` `{python} …` `` y guarda un notebook con las salidas (Plotly queda interactivo). `echo: false` → `remove-input`. Las tablas en Markdown de las salidas se pasan a HTML (MyST las mostraría como texto).
  - OJS → `qmd_a_myst.py` los pasa a bloques HTML que corren el motor de Observable (runtime 5 y parser 5 desde jsDelivr); cada grupo de bloques seguidos es un iframe con todas las celdas de la página y muestra solo las suyas (no las de datos intermedios).
- **Se quedan en Quarto:** el curso de R, ahora libro propio (`../libros-quarto-myst/curso-de-r`, mromerot/curso-de-r), y `acerca/index.qmd` de MR-Web.
- `python3 scripts/ordenar_toc.py` reordena las páginas migradas de cada sección según el menú de MR-Web (los artículos propios quedan primero). Úsalo después de `--toc`, que agrega al final.
- MyST pone en inglés el rótulo de los pies numerados («Figure 1:») sin opción para cambiarlo: `js/espanol.js` lo traduce; `numbering` de `myst.yml` cubre las referencias.
- **MR-Web retirado (2026-12-11):** sus fuentes están en `../mis-sitios/MR-Web/_archivo/`; su `docs/` solo redirige. `construir.py` ya no lee MR-Web:
  - el menú, las fechas de las páginas y sus días del registro de cambios quedaron en `datos/mrweb-congelado.yml` (`scripts/congelar_mrweb.py`, corrido una vez; no volver a correrlo);
  - una página migrada editada después del corte toma la fecha de su último commit en este repo;
  - las páginas que pasaron a otro repo (el curso de R) van en `reubicadas` de `datos/secciones.yml`: repo local, archivo, dirección y etiqueta del pie;
  - `scripts/redirecciones_web.py` también escribe allá `_reubicadas.yml`.
- **Generadores, datos y fuentes ya no dependen de MR-Web** (desde 2026-12-11):
  - los datos y generadores de cada artículo están en `<sección>/data/<tema>/`; los constructores comunes, en `scripts/resumen_visual/` (`kn_rv.py`, `kn_cs.py` y `crc_base.py`, que es la base CSS/JS congelada; ver su README);
  - `python3 scripts/generar_html.py [filtro] [--comprobar] [--red]` corre los generadores registrados en `datos/generadores.yml` y adapta su HTML al portal: `_<slug>-resumen-visual.html` y `bloques-html/<id>.html`;
  - la matriz de Procesos GRD-CTeI consulta la red y reescribe datos fechados: solo corre con `--red`;
  - los cheat sheets reescriben su PDF junto a la página.
- **Plan Nacional de Desarrollo:** el `.md` es la fuente. `desastres/data/pnd/construir_articulo_pnd.py` reescribe solo lo que está entre `<!-- auto:pnd-… -->` y `<!-- /auto:… -->` (ejes y tablas de menciones), desde `pnd_estructura.json`.
- **Escritura y Prospectiva:** sus resúmenes visuales leen el `.md` del portal. Tras editar la página, corre `generar_html.py`.
- **Subgrupos de una sección** (p. ej. «Escritura y publicación académica», «Prospectiva» en Ciencia y tecnología): salen de un `section:` con `contents:` en el menú congelado (`datos/mrweb-congelado.yml`). Prospectiva (2026-12-14) no existía en MR-Web: su índice `ciencia-tecnologia/prospectiva.md` va como `cyt/prospectiva/index.qmd` en el menú congelado y en `datos/migradas.yml`.
- **Categorías de una sección** (`categorias` en `datos/secciones.yml`; hoy, Desastres, Gestión de proyectos y Ciencia y tecnología): agrupan por tema las tarjetas y el menú sin mover archivos ni cambiar direcciones. Una categoría puede dividirse en familias (Amenazas), que salen como subtítulos en la página; `producto:<id>` es solo tarjeta y `menu:<archivo>` es solo menú. Un artículo nuevo de esa sección se añade a su categoría y luego se corre `python3 scripts/ordenar_toc.py`, que reescribe el menú. Si falta, `construir.py` avisa y lo deja en «Otras».
- **Mover páginas dentro del portal:** `git mv`, actualizar `myst.yml`, `datos/migradas.yml`, `datos/generadores.yml` y los enlaces `/sección/…`, y añadir el prefijo viejo → nuevo a `MUDANZAS` de `scripts/inyectar_js.py`, que deja una redirección en cada dirección vieja.
- **Aprender ciencia de datos:** su `construir_articulo.py` es histórico y no se vuelve a correr.
- **Notebooks con salidas** (`ciencia-tecnologia/tecnologia-innovacion/github-innovacion-grd.ipynb`, `ciencia-datos/graficas-python-r.ipynb`):
  - la fuente es `fuentes/<ruta de MR-Web>.qmd` (ver `fuentes/README.md`; `fuentes/cyt/data` es un enlace simbólico a `ciencia-tecnologia/data`);
  - se regeneran con `qmd_a_notebook.py … --forzar`;
  - el notebook no se edita a mano.
- `verificar.py` (sección 6) falla si algún HTML generado o el PND no coincide con su generador. `html_mrweb.py` quedó en `_archivo/scripts/`.
- **Enlaces a código y Colab:** apuntan a este repo (`github.com/mromerot/mromerot.github.io/…`); el cuaderno de Colab de Hugging Face está en `ciencia-datos/_colab/`.
- `python3 scripts/redirecciones_web.py` copia `datos/migradas.yml` a `../mis-sitios/MR-Web/_migradas.yml` y reescribe allí `docs/<página>.html` como redirección al portal. Después, commit y push en los dos repos.

## Figuras en HTML puro (SVG + CSS + JS, sin librerías)

- `scripts/figuras/construir_figuras.py` genera las figuras de 27 artículos (`bloques-html/<id>.html`), registradas en `datos/generadores.yml`. En el `.md` va `<div class="bloque-html bloque-src-<id>"></div>`. Se regeneran con `python3 scripts/generar_html.py figuras`.
- Las figuras de datos leen las tablas del `.md`: tras editar una de esas tablas, regenerarlas. Si el dato deja de sostener el título, el generador falla con un `assert`: cambiar el título.
- Los fenómenos físicos están en `scripts/figuras/escenas.py` y siguen `ciencia-datos/ilustraciones.md`: corte, estructura en grises, color solo para lo invisible o activo, pasos con una frase, un solo modelo para dibujo y cifras, `#step=N`. Toda ilustración nueva sigue esa guía.
- Cada figura dice su fuente y si es un esquema sin escala.

## Pódcast de un artículo propio

`scripts/podcast.py` (API de Gemini; clave en `~/.config/gemini/api_key`; requiere ffmpeg):
1. `python3 scripts/podcast.py guion <sección>/<slug>.md` → borrador `audio/<slug>-guion.md` junto al artículo. **Revisarlo contra el artículo** (cifras, estatus de la evidencia) antes de grabar.
2. `python3 scripts/podcast.py audio <sección>/<slug>.md` → `audio/<slug>.mp3` (64 kbps; los tramos quedan en caché en `~/.cache/podcast-portal/`, solo se regraba lo que cambie).
3. En el artículo, al inicio: `<div class="pod-lugar pod-src-<slug>"></div>`. `inyectar_js.py` copia el MP3 a `/audio/` y `js/resumen-visual.js` monta el reproductor.
4. **Todo pódcast nuevo va también en la página Podcast** (`/podcast`, hexágono del panal, oculta en el sidebar). `scripts/compilar.sh` la regenera con todos los `<sección>/audio/*.mp3`, en orden alfabético por título del artículo y con el mismo `/audio/<slug>.mp3` (no se copia el audio). No editar `podcast.md` a mano; comprobar que el episodio nuevo quedó en ella. También sirve en subsecciones (`<sección>/<subsección>/audio/<slug>.mp3`, p. ej. `transferencia`).
Tramos de 2800 caracteres (≈2,5 min; un episodio de 12 min ≈ 5-6 peticiones). Los guiones con «# tramo: 1400» conservan el tramo con que se grabaron, para reutilizar la caché. El nivel gratuito permite 10 peticiones de voz al día por modelo y no permite los modelos «pro» de voz; `gemini-3.8-flash-tts` exige el hablante por parte (`speechMetadata`) y no acepta instrucción de sistema.
