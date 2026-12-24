"""Generate NOROM | Dashboard from the reviewed guide catalog."""
from html import escape
from itertools import groupby
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "docs"
SITE_NAME = "NOROM | Dashboard"


def inline(value):
    def format_token(match):
        token = match.group()
        if token.startswith("`"):
            return f"<code>{escape(token[1:-1])}</code>"
        label, url = token[1:-1].split("](", 1)
        if urlsplit(url).scheme == "https":
            return f'<a href="{escape(url, quote=True)}">{escape(label)}</a>'
        return escape(token)

    pieces = re.split(r"(`[^`]+`|\[[^\]]+\]\([^)]+\))", value)
    pattern = re.compile(r".+", re.S)
    return "".join(
        format_token(pattern.fullmatch(piece)) if index % 2 else escape(piece)
        for index, piece in enumerate(pieces)
    )


def markdown(lines):
    output, paragraph = [], []
    state = None

    def close():
        nonlocal state
        if paragraph:
            output.append(f"<p>{inline(' '.join(paragraph))}</p>")
            paragraph.clear()
        if state in {"ol", "ul"}:
            output.append(f"</{state}>")
            state = None

    for line in lines:
        if state == "code":
            if line.startswith("```"):
                output.append("</code></pre>")
                state = None
            else:
                output.append(escape(line) + "\n")
            continue
        if line.startswith("```"):
            close()
            output.append('<pre tabindex="0"><code>')
            state = "code"
        elif heading := re.fullmatch(r"(#{2,4}) (.+)", line):
            close()
            level = len(heading[1])
            output.append(f"<h{level}>{inline(heading[2])}</h{level}>")
        elif item := re.fullmatch(r"(-|\d+\.) (.+)", line):
            tag = "ul" if item[1] == "-" else "ol"
            if state != tag:
                close()
                output.append(f"<{tag}>")
                state = tag
            output.append(f"<li>{inline(item[2])}</li>")
        elif line.strip():
            if state:
                close()
            paragraph.append(line.strip())
        else:
            close()
    if state == "code":
        raise ValueError("Bloco de código sem fechamento")
    close()
    return "".join(output)


def page(rows, current=None):
    prefix = "../../" if current else "./"
    home = prefix
    labels = sorted(rows, key=lambda row: (row["tema"], row["subtema"], row["titulo"]))
    tree = []
    for theme, group in groupby(labels, key=lambda row: row["tema"]):
        subtrees = []
        for sub, entries in groupby(group, key=lambda row: row["subtema"]):
            entries = list(entries)
            links = []
            for row in entries:
                active = ' aria-current="page"' if current == row else ""
                links.append(f'<a href="{prefix}guias/{row["slug"]}/"{active}>{escape(row["titulo"])}</a>')
            sub_open = " open" if current in entries else ""
            subtrees.append(f'<details{sub_open}><summary>{escape(sub)}</summary>{"".join(links)}</details>')
        theme_open = " open" if current and current["tema"] == theme else ""
        tree.append(f'<details{theme_open}><summary>{escape(theme)}</summary>{"".join(subtrees)}</details>')
    cards = []
    for row in rows:
        hay = escape(" ".join(row[key] for key in ("tema", "subtema", "titulo", "resumo")), quote=True)
        cards.append(f'<a class="card" data-search="{hay}" href="{prefix}guias/{row["slug"]}/">'
                     f'<span class="subject">{escape(row["tema"])} / {escape(row["subtema"])}</span>'
                     f'<h3>{escape(row["titulo"])}</h3><p>{escape(row["resumo"])}</p>'
                     '<span class="card-action">Ler guia <span aria-hidden="true">↗</span></span></a>')
    newest = rows[0]
    directory = f'<section class="results" id="catalogo"><h2>Todos os guias</h2><div class="cards">{"".join(cards)}</div><p id="empty" hidden role="status">Nenhum guia encontrado. Tente outro termo.</p></section>'
    if current:
        title = current["titulo"]
        body = (f'<article class="reader" id="reader"><p class="crumb"><a href="{home}">Biblioteca</a> / '
                f'{escape(current["tema"])} / {escape(current["subtema"])}</p><h1>{escape(title)}</h1>{current["html"]}</article>'
                f'<div id="search-results" hidden>{directory}</div>')
    else:
        title = SITE_NAME
        body = (f'<section class="hero" id="hero"><div><p class="eyebrow">BIBLIOTECA DE GUIAS</p>'
                '<h1>IA na prática.</h1><p>Guias dos vídeos, com exemplos e prompts para usar no trabalho.</p>'
                f'<a class="cta" href="guias/{newest["slug"]}/">Ler o guia mais recente <span aria-hidden="true">↗</span></a>'
                '</div><div class="hero-art" aria-hidden="true"><span></span><span></span><span></span></div></section>'
                f'{directory}')
    document_title = f"{title} — {SITE_NAME}" if current else title
    return f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(document_title)}</title><link rel="icon" type="image/svg+xml" href="{prefix}assets/logo.svg">
<link rel="stylesheet" href="{prefix}assets/style.css">
<script defer src="{prefix}assets/site.js"></script></head>
<body><a class="skip" href="#main">Ir ao conteúdo</a>
<header class="top"><a class="brand" href="{home}"><span class="logo" aria-hidden="true">N</span> {escape(SITE_NAME)}</a><span class="top-label">Biblioteca de guias</span></header>
<div class="workspace"><aside class="sidebar"><nav aria-label="Temas dos guias">
<div class="sidebar-head"><h2>Explorar</h2><span aria-hidden="true">▤</span></div>
<label for="search">Buscar guia</label><input id="search" type="search" placeholder="Ex.: planilha" autocomplete="off">
<a class="overview" href="{home}">Todos os guias</a><div class="folders">{"".join(tree)}</div></nav></aside>
<main id="main" tabindex="-1">{body}</main></div></body></html>"""


def build():
    rows = json.loads((ROOT / "catalogo.json").read_text())
    slugs, ids = set(), set()
    for row in rows:
        slug, code = row["slug"], row["codigo"]
        if not re.fullmatch("[a-z0-9]+(?:-[a-z0-9]+)*", slug) or slug in slugs:
            raise ValueError(f"Slug inválido ou duplicado: {slug}")
        if not re.fullmatch(r"AVATAR-\d+", code) or code in ids:
            raise ValueError(f"Código inválido ou duplicado: {code}")
        slugs.add(slug)
        ids.add(code)
        lines = (ROOT / "guias" / f"{slug}.md").read_text().splitlines()
        if not lines or not lines[0].startswith("# "):
            raise ValueError(f"Falta título: {slug}")
        row["titulo"], row["html"] = lines[0][2:], markdown(lines[1:])
    if not rows:
        raise ValueError("O catálogo está vazio")
    rows.sort(key=lambda row: int(row["codigo"].split("-")[1]), reverse=True)
    (SITE / "index.html").write_text(page(rows))
    for row in rows:
        folder = SITE / "guias" / row["slug"]
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "index.html").write_text(page(rows, row))


if __name__ == "__main__":
    build()
