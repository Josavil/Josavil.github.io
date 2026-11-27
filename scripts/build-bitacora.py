#!/usr/bin/env python3
"""Builds the bitácora (blog) from Markdown files in bitacora/ using only the stdlib."""
import html
import json
import re
from datetime import date, datetime, timezone
from email.utils import format_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "bitacora"
CONFIG = json.loads((DIR / "config.json").read_text(encoding="utf-8"))
LANGS = {
    "es": {
        "dir": DIR, "out": ROOT, "prefix": "", "locale": "es",
        "title": CONFIG["title"], "subtitle": CONFIG["subtitle"],
        "disclaimer": ("Notas personales de estudio y aprendizaje. No constituyen asesoramiento jurídico "
                       "ni sustituyen la consulta a un profesional."),
        "back_blog": "« Volver a la bitácora", "back_home": "« Volver al portfolio",
        "soon": "La primera entrada llegará pronto.", "tags": "Etiquetas",
        "contact": "¿Quieres comentar algo? Escríbeme a", "date_fmt": "%d/%m/%Y",
        "switch": "English", "switch_lang": "en", "site_name": "Josavil",
    },
    "en": {
        "dir": DIR / "en", "out": ROOT / "en", "prefix": "en/", "locale": "en",
        "title": CONFIG.get("title_en", "Logbook"),
        "subtitle": CONFIG.get("subtitle_en", "Notes on Law and technology, written while I learn."),
        "disclaimer": ("Personal study and learning notes. They are not legal advice and do not replace "
                       "consulting a professional."),
        "back_blog": "« Back to the logbook", "back_home": "« Back to the portfolio",
        "soon": "The first entry is coming soon.", "tags": "Tags",
        "contact": "Want to comment on something? Write to me at", "date_fmt": "%Y-%m-%d",
        "switch": "Español", "switch_lang": "es", "site_name": "Josavil",
    },
}


def parse(path):
    text = path.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not match:
        raise SystemExit(f"{path.name}: falta el bloque de cabecera (---).")
    meta = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            meta[key.strip()] = value.strip()
    for key in ("title", "date", "summary"):
        if not meta.get(key):
            raise SystemExit(f"{path.name}: falta '{key}' en la cabecera.")
    meta["date"] = date.fromisoformat(meta["date"])
    meta["tags"] = [t.strip() for t in meta.get("tags", "").split(",") if t.strip()]
    meta["draft"] = meta.get("draft", "").lower() == "true"
    meta["slug"] = path.stem
    meta["body"] = match.group(2).strip()
    return meta


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<em>\1</em>", text)

    def link(m):
        url = m.group(2)
        if not re.match(r"(https?://|mailto:|#|/|[\w./-]+$)", url):
            return m.group(0)
        external = ' rel="noopener noreferrer"' if url.startswith("http") else ""
        return f'<a href="{url}"{external}>{m.group(1)}</a>'

    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, text)


def markdown(body):
    out, lines, i = [], body.splitlines(), 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            code = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                code.append(lines[i])
                i += 1
            i += 1
            out.append("<pre><code>" + html.escape("\n".join(code)) + "</code></pre>")
        elif m := re.match(r"(#{2,3}) (.+)", line):
            level = len(m.group(1))
            out.append(f"<h{level}>{inline(m.group(2))}</h{level}>")
            i += 1
        elif line.startswith("> "):
            quote = []
            while i < len(lines) and lines[i].startswith("> "):
                quote.append(lines[i][2:])
                i += 1
            out.append("<blockquote><p>" + inline(" ".join(quote)) + "</p></blockquote>")
        elif re.match(r"[-*] ", line) or re.match(r"\d+\. ", line):
            ordered = bool(re.match(r"\d+\. ", line))
            pattern = r"\d+\. " if ordered else r"[-*] "
            items = []
            while i < len(lines) and re.match(pattern, lines[i]):
                items.append("<li>" + inline(re.sub(pattern, "", lines[i], count=1)) + "</li>")
                i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(items) + f"</{tag}>")
        elif not line.strip():
            i += 1
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not re.match(r"(#{2,3} |> |```|[-*] |\d+\. )", lines[i]):
                para.append(lines[i])
                i += 1
            out.append("<p>" + inline(" ".join(para)) + "</p>")
    return "\n".join(out)


def page(L, title, description, header, main, rel_path, depth, alt_rel):
    """rel_path: path of this page from the site root (e.g. 'en/bitacora/x.html').
    depth: how many folders deep the page is. alt_rel: path of the other-language counterpart or None."""
    base = "../" * depth
    site = CONFIG["site_url"]
    other = "es" if L["locale"] == "en" else "en"
    alternates = ""
    if alt_rel:
        es_rel, en_rel = (alt_rel, rel_path) if L["locale"] == "en" else (rel_path, alt_rel)
        alternates = (f'  <link rel="alternate" hreflang="es" href="{site}/{es_rel}">\n'
                      f'  <link rel="alternate" hreflang="en" href="{site}/{en_rel}">\n'
                      f'  <link rel="alternate" hreflang="x-default" href="{site}/{es_rel}">\n')
    feed = f'{base}{L["prefix"]}feed.xml'
    return f"""<!doctype html>
<html lang="{L['locale']}" data-root="{base}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#176a9b">
  <meta name="description" content="{html.escape(description, quote=True)}">
  <link rel="canonical" href="{site}/{rel_path}">
{alternates}  <meta property="og:type" content="article">
  <meta property="og:locale" content="{'en_GB' if L['locale'] == 'en' else 'es_ES'}">
  <meta property="og:title" content="{html.escape(title, quote=True)}">
  <meta property="og:description" content="{html.escape(description, quote=True)}">
  <meta property="og:url" content="{site}/{rel_path}">
  <meta property="og:image" content="{site}/images/share-card.png">
  <link rel="alternate" type="application/rss+xml" title="{html.escape(L['title'])}" href="{feed}">
  <title>{html.escape(title)} — {L['site_name']}</title>
  <link rel="icon" href="{base}favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{base}css/site.css">
  <link rel="stylesheet" href="{base}css/bitacora.css">
  <script src="{base}js/i18n.js"></script>
  <script src="{base}js/theme-tools.js" defer></script>
  <script src="{base}js/theme.js"></script>
</head>
<body>
  <div class="site-shell">
{header}
    <main class="page-main">
{main}
    </main>

    <footer class="site-footer">
      {html.escape(L['disclaimer'])}
    </footer>
  </div>
</body>
</html>
"""


def contact_block(L):
    email = CONFIG.get("email", "").strip()
    if not email:
        return ""
    return (f'<p class="post-contact">{L["contact"]} '
            f'<a href="mailto:{html.escape(email)}">{html.escape(email)}</a>.</p>')


def tags_html(tags):
    return "".join(f"<li>{html.escape(t)}</li>" for t in tags)


def switch_link(L, href):
    return f'    <a class="lang-switch" href="{href}" hreflang="{L["switch_lang"]}" lang="{L["switch_lang"]}">{L["switch"]}</a>\n'


def build(code, other_posts):
    L = LANGS[code]
    src = L["dir"]
    posts = [p for p in (parse(f) for f in sorted(src.glob("*.md"))
                         if not f.name.startswith("_") and f.name != "README.md") if not p["draft"]]
    posts.sort(key=lambda p: p["date"], reverse=True)
    other_slugs = {p["slug"] for p in other_posts}
    out_posts = L["out"] / "bitacora"
    out_posts.mkdir(parents=True, exist_ok=True)
    for old in out_posts.glob("*.html"):
        old.unlink()
    other_prefix = LANGS["es" if code == "en" else "en"]["prefix"]
    other_blog = f"{other_prefix}bitacora.html"
    # the language switch of the listing/entries
    switch_up = "../" if code == "en" else ""  # listing page -> other listing

    for post in posts:
        has_twin = post["slug"] in other_slugs
        if code == "es":
            twin_href = f"../en/bitacora/{post['slug']}.html" if has_twin else "../en/bitacora.html"
        else:
            twin_href = f"../../bitacora/{post['slug']}.html" if has_twin else "../../bitacora.html"
        header = f"""    <header class="page-header">
{switch_link(L, twin_href)}      <a class="back-link" href="../bitacora.html">{L['back_blog']}</a>
      <h1>{html.escape(post['title'])}</h1>
      <p><time datetime="{post['date']}">{post['date'].strftime(L['date_fmt'])}</time></p>
    </header>"""
        main_html = f"""      <article class="post">
        <ul class="tag-list" aria-label="{L['tags']}">{tags_html(post['tags'])}</ul>
{markdown(post['body'])}
        <p class="post-disclaimer">{html.escape(L['disclaimer'])}</p>
        {contact_block(L)}
      </article>"""
        rel = f"{L['prefix']}bitacora/{post['slug']}.html"
        alt = f"{other_prefix}bitacora/{post['slug']}.html" if has_twin else None
        (out_posts / f"{post['slug']}.html").write_text(
            page(L, post["title"], post["summary"], header, main_html, rel, 2 if code == "en" else 1, alt),
            encoding="utf-8")

    if posts:
        items = "\n".join(f"""        <article class="project-card post-card">
          <h2><a href="bitacora/{p['slug']}.html">{html.escape(p['title'])}</a></h2>
          <p class="post-date"><time datetime="{p['date']}">{p['date'].strftime(L['date_fmt'])}</time></p>
          <p>{html.escape(p['summary'])}</p>
          <ul class="tag-list" aria-label="{L['tags']}">{tags_html(p['tags'])}</ul>
        </article>""" for p in posts)
        listing = f'      <div class="project-list">\n{items}\n      </div>'
    else:
        listing = f'      <p class="instructions">{L["soon"]}</p>'
    index_header = f"""    <header class="page-header">
{switch_link(L, '../bitacora.html' if code == 'en' else 'en/bitacora.html')}      <a class="back-link" href="index.html">{L['back_home']}</a>
      <h1>{html.escape(L['title'])}</h1>
      <p>{html.escape(L['subtitle'])}</p>
    </header>"""
    (L["out"] / "bitacora.html").write_text(
        page(L, L["title"], L["subtitle"], index_header, listing, f"{L['prefix']}bitacora.html",
             1 if code == "en" else 0, other_blog),
        encoding="utf-8")

    newest = max((p["date"] for p in posts), default=date(2026, 1, 1))
    now = format_datetime(datetime(newest.year, newest.month, newest.day, tzinfo=timezone.utc))
    site = CONFIG["site_url"]
    entries = "".join(f"""
    <item>
      <title>{html.escape(p['title'])}</title>
      <link>{site}/{L['prefix']}bitacora/{p['slug']}.html</link>
      <guid>{site}/{L['prefix']}bitacora/{p['slug']}.html</guid>
      <pubDate>{format_datetime(datetime(p['date'].year, p['date'].month, p['date'].day, tzinfo=timezone.utc))}</pubDate>
      <description>{html.escape(p['summary'])}</description>
    </item>""" for p in posts)
    (L["out"] / "feed.xml").write_text(f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>{html.escape(L['title'])} — Josavil</title>
    <link>{site}/{L['prefix']}bitacora.html</link>
    <description>{html.escape(L['subtitle'])}</description>
    <language>{L['locale']}</language>
    <lastBuildDate>{now}</lastBuildDate>{entries}
  </channel>
</rss>
""", encoding="utf-8")
    return posts


STATIC_PAGES = ["", "games.html", "sudoku.html", "rpm.html", "gallery.html", "bitacora.html"]


def write_sitemap(es_posts, en_posts):
    site = CONFIG["site_url"]
    es_slugs = {p["slug"] for p in es_posts}
    en_slugs = {p["slug"] for p in en_posts}
    pairs = [(page, f"en/{page}" if page else "en/") for page in STATIC_PAGES]
    pairs += [(f"bitacora/{p['slug']}.html", f"en/bitacora/{p['slug']}.html" if p["slug"] in en_slugs else None)
              for p in es_posts]
    pairs += [(None, f"en/bitacora/{p['slug']}.html") for p in en_posts if p["slug"] not in es_slugs]
    urls = []
    for es, en in pairs:
        links = ""
        if es is not None and en is not None:
            links = (f'\n    <xhtml:link rel="alternate" hreflang="es" href="{site}/{es}"/>'
                     f'\n    <xhtml:link rel="alternate" hreflang="en" href="{site}/{en}"/>')
        for loc in (es, en):
            if loc is not None:
                urls.append(f"  <url>\n    <loc>{site}/{loc}</loc>{links}\n  </url>")
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(urls) + "\n</urlset>\n", encoding="utf-8")


def main():
    (DIR / "en").mkdir(exist_ok=True)
    es_posts = [p for p in (parse(f) for f in sorted(DIR.glob("*.md"))
                            if not f.name.startswith("_") and f.name != "README.md") if not p["draft"]]
    en_posts = [p for p in (parse(f) for f in sorted((DIR / "en").glob("*.md"))
                            if not f.name.startswith("_") and f.name != "README.md") if not p["draft"]]
    es_built = build("es", en_posts)
    en_built = build("en", es_posts)
    write_sitemap(es_built, en_built)
    if not CONFIG.get("email", "").strip():
        print("Aviso: 'email' está vacío en bitacora/config.json; las entradas no mostrarán contacto.")
    print(f"Bitácora generada: {len(es_posts)} entrada(s) en español, {len(en_posts)} en inglés.")


if __name__ == "__main__":
    main()
