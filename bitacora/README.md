# Bitácora

Español: `bitacora/`. Inglés: `bitacora/en/` (plantilla `_template.md`). Si una entrada existe en ambos idiomas, usa el **mismo nombre de archivo** y el sitio las enlaza entre sí.

1. Copia `_plantilla.md` a `bitacora/<slug>.md` (por ejemplo `rgpd-y-bases-de-datos.md`) y quita `draft: true`.
2. Ejecuta `python3 scripts/build-bitacora.py`.
3. Sube los `.md` y lo generado (`bitacora.html`, `bitacora/*.html`, `feed.xml`).

Formato admitido: títulos `##`/`###`, párrafos, listas, citas `>`, bloques de código, **negrita**, *cursiva*, `código` y enlaces.
Pon tu email en `config.json` (`"email"`) para que cada entrada invite a escribirte; si está vacío no se muestra.
