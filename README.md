# Josavil — portfolio personal

Portfolio personal de Jorge Sánchez Villanueva, publicado con GitHub Pages en [josavil.github.io](https://josavil.github.io/). Combina una presentación profesional con un pequeño espacio personal, inspirado en la web de principios de los 2010.

## Qué encontrarás

- **Inicio:** presentación, proyectos, experiencia, formación y enlaces.
- **Juegos:** un Sudoku con tableros generados y pistas, y una prueba de reflejos que calcula clics por minuto.
- **Taller de estilos:** paletas listas para usar y controles para probar colores personalizados. La elección se guarda localmente en el navegador.
- **Fotos:** una página de galería preparada para añadir fotos propias desde `images/gallery/`.

## Tecnologías

HTML, CSS y JavaScript, sin frameworks ni dependencias de compilación. Se puede publicar directamente como sitio estático de GitHub Pages.
- `index.html`, `games.html`, `sudoku.html`, `rpm.html` y `gallery.html` contienen las páginas.
- `css/site.css` define el tema compartido; cada página tiene además su propia hoja de estilos.
- `js/theme-tools.js` inserta el panel compartido del taller; `js/theme.js` (cargado en `<head>` para evitar el parpadeo de color) gestiona las paletas, la personalización de colores y su persistencia local.

## Currículum y capturas de proyectos

- **CV:** copia tu PDF como `cv/Jorge-Sanchez-Villanueva-CV.pdf`; el botón «Descargar mi CV» de Inicio apunta ahí (ver `cv/README.md`).
- **Capturas de EntabApp:** deja las imágenes en `images/entabapp/` y añádelas a `images/entabapp/manifest.json` (ver el README de esa carpeta). Si la lista está vacía no se muestra nada.

## Idiomas (ES / EN)

El español está en la raíz y el inglés en `en/` (mismas páginas, con enlace «English»/«Español» arriba a la derecha). Los textos que genera JavaScript están en `js/i18n.js`. Si cambias un texto de una página, cámbialo también en su versión de `en/`.

## SEO

Cada página tiene `canonical`, `hreflang` y Open Graph; además hay `sitemap.xml` (lo genera `scripts/build-bitacora.py`), `robots.txt`, `404.html` y datos estructurados `Person` en Inicio.

## Bitácora

Notas sobre Derecho y tecnología en Markdown: español en `bitacora/`, inglés en `bitacora/en/` (ver `bitacora/README.md`). `python3 scripts/build-bitacora.py` genera los listados, las páginas de cada entrada, los `feed.xml` y `sitemap.xml`.

## Calidad

GitHub Actions (`.github/workflows/ci.yml`) comprueba la sintaxis de los scripts, los manifiestos JSON, el HTML y los enlaces locales en cada push.

## Añadir fotos a la galería

Añade las fotos originales a `images/gallery/originals/` (esa carpeta está en `.gitignore`: los originales no se publican, para no subir archivos pesados ni metadatos privados) y ejecuta:

```sh
python3 scripts/build-gallery.py
```

El script genera WebP optimizados (máximo 1800 px), miniaturas (480 × 360 px) y actualiza `images/gallery/manifest.json`. La página y la vista previa de Inicio leen ese índice automáticamente; no hace falta editar el HTML ni anotar cada foto. Sube al repositorio solo los archivos generados (`optimized/`, `thumbnails/` y `manifest.json`). Requiere ImageMagick (`magick`). Usa nombres descriptivos, porque el nombre se muestra como pie de foto y texto alternativo. Para previsualizar localmente, sirve el sitio con un servidor HTTP (por ejemplo, `python3 -m http.server`) en lugar de abrir la página como `file://`.
