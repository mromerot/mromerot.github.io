# Sistema de conocimiento

Libro MyST (book-theme) que sirve de puerta de entrada al sistema personal de conocimiento: un panal de inicio con las ocho secciones y los perfiles, y en cada sección tarjetas que llevan a las páginas de [MR-Web](https://mromerot.github.io/web/) y a los productos (libros, tableros, cuadernos). Estilo minimalista papel/tinta inspirado en el sitio de SANROK Studio.

## Construir y ver

```bash
scripts/compilar.sh            # construir.py + myst build --html + inyectar_js.py
python3 scripts/verificar.py  # antes de publicar (--sin-red para omitir los enlaces externos)
python3 -m http.server 8766 -d _build/html
```

- `scripts/construir.py` regenera las páginas de sección (<id>.md en la raíz), los bloques auto: de index.md y cambios.md, `estilo/sistema.css` y `js/sidebar-animado.js`.
- `scripts/verificar.py` comprueba que regenerar no cambie nada, que cada sección tenga tarjetas sin repetir, que las páginas de MR-Web existan, que los enlaces respondan y que el sitio compilado lleve sus scripts; sale con error si algo falla.
- `scripts/inyectar_js.py` añade el sidebar animado, el filtro por tipo y la traducción de la interfaz al HTML compilado (book-theme no admite scripts propios). Para publicar bajo una ruta: `BASE_URL=/ruta`.
- Con `myst start` no hay sidebar animado (queda el ícono estático).

## Qué se edita a mano

- `datos/secciones.yml`: secciones (título, ícono, animación, introducción, fuentes en MR-Web), perfiles, productos, subsecciones que se resumen en una tarjeta y tipos forzados.
- `datos/secciones.yml` → `iconos_tarjetas`: ícono de cada tarjeta (reglas por palabras, por tipo y por defecto). `scripts/traer_iconos.py` copia de lucide-static los íconos nombrados que falten en `estilo/iconos/`.
- `estilo/fuente.css`: paleta y estilos. No edites `estilo/sistema.css` (lo escribe el script).
- `index.md`, `cambios.md`, `acerca.md`: fuera de los marcadores `<!-- auto:… -->`.

## De dónde sale cada cosa

- **Tarjetas:** sidebar de `../MR-Web/_quarto.yml` y front matter de cada página (`title`, `subtitle`, `date-modified`, `kn.tipo`, `kn.estado`). El tag de tipo es `KN-REV/MTH/CS` cuando existe `kn.tipo`; si no, se asigna por reglas (ficha de amenaza, glosario, índice, curso, traducción, cuaderno, diapositivas) o por `tipos_forzados`.
- **Cambios:** `git log` local de MR-Web y de los repos de productos.
- **Barra de grupos:** enlaces a cada grupo (`#g-<grupo>`) con el aspecto de los botones de eje del tablero PND. Cada tarjeta está una sola vez en la página; `js/filtro-tags.js` muestra solo el grupo elegido (sin JS, el botón lleva al grupo). Se puede enlazar un grupo directamente: `secciones/desastres#g-politica-publica`.
- **Filtro por tipo:** `js/filtro-tags.js` (clic en un tag de la leyenda; enlace directo `?tipo=kn-rev`); las reglas que ocultan tarjetas las genera `construir.py`.
- **Interfaz en español:** `js/espanol.js` traduce los textos del tema (buscador, índice «Contenido», etiquetas de accesibilidad) y pone `lang="es"`. Solo frases exactas del tema; las palabras sueltas como «Tags» no se tocan porque pueden estar en el contenido.
- **Sidebar animado:** `js/sidebar-animado.plantilla.js`, adaptado de cuadernos-reproducibles-landing (SVG reales animados por partes en el sidebar, el panal y la introducción de cada sección; resaltado deslizante, modo riel con Ctrl/Cmd+B).
- **Íconos:** [Lucide](https://lucide.dev) (ISC) en `estilo/iconos/`, incrustados como máscaras CSS y animados con CSS al pasar el cursor (MyST quita el SVG en línea, así que no se usan los componentes React de animate-ui). La X es un trazo propio.


## Publicar (GitHub Actions, opción A)

Las tarjetas, el panal y los cambios se generan **en local** (`construir.py` lee `../MR-Web` y el historial de git de los repos vecinos, que no existen en GitHub Actions) y se guardan en el repo. El workflow `.github/workflows/publicar.yml` solo compila MyST (mystmd 1.15.0), inyecta los dos scripts y publica en Pages.

1. `scripts/compilar.sh` y `python3 scripts/verificar.py`.
2. Commit de todo lo generado y push a `main`.
3. Una sola vez, antes del primer push: Settings → Pages → Source = «GitHub Actions» (hoy publica desde la rama `main`).

Si cambias algo en MR-Web o en un producto, el portal no se entera hasta que vuelvas a hacer el paso 1 y el push.
