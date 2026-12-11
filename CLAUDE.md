# Sistema de conocimiento (mromerot.github.io)

Portal personal en MyST (book-theme), publicado en https://mromerot.github.io/ con GitHub Actions.

## Cómo publicar cambios

1. `scripts/compilar.sh`: corre `construir.py`, `myst build --html` e `inyectar_js.py`.
2. `python3 scripts/verificar.py`: debe terminar en «Todo bien». Con `--sin-red` omite los enlaces externos.
3. Commit de todo lo generado y push a `main`. El workflow `.github/workflows/publicar.yml` compila y publica.
4. Comprobar que la ejecución en Actions termine bien y que la página cargue.

**Si cambias un artículo en MR-Web o un producto (libros, tableros, cuadernos), el portal no se entera hasta que repitas los pasos 1 a 3.**

El workflow no regenera nada: es la opción A. `construir.py` lee `../MR-Web` y el historial de git de los repos vecinos, que no existen en GitHub Actions, así que lo generado se guarda en el repo:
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

## Artículos propios y objetos virtuales de aprendizaje

- Los artículos propios del portal van en la carpeta con el id de su sección (`ia/<slug>.md`, `educacion/<slug>.md`) y en el toc como hijos de la página de sección (`- file: ia.md` con `children:`). La dirección sigue la carpeta: `/educacion/<slug>`. `construir.py` les hace tarjeta en el grupo «Artículos del portal» de su sección, con título, subtítulo, `kn`, `date-modified` e `icono:` del front matter. El ícono del menú se añade en `fijos` de `construir.py`. IA es una sección sin MR-Web: solo tiene artículos propios.
- Resumen visual: `<sección>/_<slug>-resumen-visual.html` → `/rv/<slug>.html`, en el artículo `<div class="rv-lugar rv-src-<slug>"></div>`.
- Objeto virtual de aprendizaje (HTML, CSS y JS puros, sin servidor): `<sección>/_<slug>-ova.html` → `/ova/<slug>.html` (lo copia `inyectar_js.py`), en el artículo `<div class="ova-lugar ova-src-<slug>"></div>`. `js/resumen-visual.js` lo monta como iframe visible; el OVA ajusta su alto y pide ir a una sección con los mismos mensajes que el resumen visual (`rvAlto`, `rvIr`, `rvTema`).

## Pódcast de un artículo propio

`scripts/podcast.py` (API de Gemini; clave en `~/.config/gemini/api_key`; requiere ffmpeg):
1. `python3 scripts/podcast.py guion <sección>/<slug>.md` → borrador `audio/<slug>-guion.md` junto al artículo. **Revisarlo contra el artículo** (cifras, estatus de la evidencia) antes de grabar.
2. `python3 scripts/podcast.py audio <sección>/<slug>.md` → `audio/<slug>.mp3` (64 kbps; los tramos quedan en caché en `~/.cache/podcast-portal/`, solo se regraba lo que cambie).
3. En el artículo, al inicio: `<div class="pod-lugar pod-src-<slug>"></div>`. `inyectar_js.py` copia el MP3 a `/audio/` y `js/resumen-visual.js` monta el reproductor.
Tramos de 2800 caracteres (≈2,5 min; un episodio de 12 min ≈ 5-6 peticiones). Los guiones con «# tramo: 1400» conservan el tramo con que se grabaron, para reutilizar la caché. El nivel gratuito permite 10 peticiones de voz al día por modelo y no permite los modelos «pro» de voz; `gemini-3.8-flash-tts` exige el hablante por parte (`speechMetadata`) y no acepta instrucción de sistema.
