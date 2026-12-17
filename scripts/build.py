#!/usr/bin/env python3
"""Build a static, GitHub Pages-compatible knowledge base from Markdown."""
from pathlib import Path
import html
import json
import re
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "_site"
CATEGORIES = {
    "fundamentos": ("Fundamentos", "Los principios de FDE, GTM y la creación de valor."),
    "metricas": ("Métricas", "Economía SaaS, ROI y atribución de ingresos."),
    "playbooks": ("Playbooks", "Instrumentación, expansión, priorización y pricing."),
    "casos": ("Casos prácticos", "Aplicar los conceptos a una decisión real o hipotética."),
}
REPO = "https://github.com/pabloluceroschneider/fde-gtm-engineering"

def esc(s):
    return html.escape(str(s), quote=True)

def read_page(path):
    source = path.read_text(encoding="utf-8")
    match = re.match(r"^# (.+)\n\s*<!-- summary: (.+?) -->\s*\n", source)
    if not match:
        raise ValueError(f"{path}: expected heading and summary comment")
    rel = path.relative_to(ROOT / "content")
    body = source[match.end():].strip()
    return dict(title=match[1], summary=match[2], body=body,
                path=rel.with_suffix(".html").as_posix(), source=path.relative_to(ROOT).as_posix(),
                group=rel.parts[0] if len(rel.parts)>1 else "")

def render_markdown(text):
    return subprocess.run(["pandoc", "-f", "gfm-raw_html", "-t", "html5", "--wrap=none"],
                          input=text, text=True, capture_output=True, check=True).stdout

def link(base, path):
    return base + path

def toc_from(body):
    items=[]
    for level, slug, label in re.findall(r'<h([23]) id="([^"]+)">(.*?)</h\1>', body, flags=re.S):
        items.append(f'<a class="toc-level-{level}" href="#{esc(slug)}">{esc(html.unescape(re.sub("<[^>]+>", "", label)))}</a>')
    return '<aside class="toc"><div class="tiny-heading">En esta página</div>' + "".join(items) + "</aside>" if items else ""

def build():
    if not shutil.which("pandoc"):
        raise SystemExit("Install Pandoc to build the Markdown site.")
    home=read_page(ROOT/"content/index.md")
    articles=[read_page(p) for key in CATEGORIES for p in sorted((ROOT/"content"/key).glob("*.md"))]
    for p in (ROOT/"content").rglob("*.md"):
        if p != ROOT/"content/index.md" and p.parent.name not in CATEGORIES:
            raise ValueError(f"Unknown category for {p}; update CATEGORIES in build.py.")
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT/"assets").mkdir(parents=True)
    shutil.copytree(ROOT/"assets", OUT/"assets", dirs_exist_ok=True)
    (OUT/".nojekyll").write_text("")
    all_pages=[home]+articles
    search=[dict(title=p["title"],summary=p["summary"],body=p["body"],
                 path=p["path"],group=CATEGORIES.get(p["group"],("Inicio",))[0]) for p in all_pages]
    search_json=json.dumps(search,ensure_ascii=False).replace("<","\\u003c")
    for p in all_pages:
        base="../" if p["group"] else "./"
        current=p["path"]
        nav=f'<a class="nav-link {"active" if p is home else ""}" href="{base}index.html" {"aria-current=page" if p is home else ""}>Inicio</a>'
        for key,(title,_) in CATEGORIES.items():
            nav+=f'<div class="nav-heading">{esc(title)}</div>'
            for a in articles:
                if a["group"]==key:
                    active="active" if a is p else ""
                    aria='aria-current="page"' if a is p else ""
                    nav+=f'<a class="nav-link {active}" {aria} href="{base}{esc(a["path"])}">{esc(a["title"])}</a>'
        body=render_markdown(p["body"])
        group=CATEGORIES.get(p["group"],("Manual vivo",))[0]
        if p is home:
            cards=""
            for key,(title,subtitle) in CATEGORIES.items():
                group_pages=[a for a in articles if a["group"]==key]
                links="".join(f'<a href="{base}{esc(a["path"])}">{esc(a["title"])} <span aria-hidden="true">→</span></a>' for a in group_pages)
                cards+=f'<section class="chapter-card"><h2>{esc(title)}</h2><p>{esc(subtitle)}</p><div class="chapter-links">{links}</div></section>'
            main=f'<div class="home-text markdown">{body}</div><h2 class="section-title">Explorar el manual</h2><div class="chapter-grid">{cards}</div>'
            toc=""
            nextprev=""
        else:
            main=f'<article class="markdown">{body}</article>'
            toc=toc_from(body)
            i=all_pages.index(p)
            prev=all_pages[i-1]
            nxt=all_pages[i+1] if i+1<len(all_pages) else home
            nextprev=f'<nav class="page-nav" aria-label="Navegación entre capítulos"><a href="{base}{esc(prev["path"])}"><small>Anterior</small>← {esc(prev["title"])}</a><a href="{base}{esc(nxt["path"])}"><small>Siguiente</small>{esc(nxt["title"])} →</a></nav>'
        title=esc(p["title"])
        content=f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · FDE &amp; GTM Engineering</title><meta name="description" content="{esc(p["summary"])}">
<link rel="stylesheet" href="{base}assets/styles.css"><script defer src="{base}assets/app.js"></script></head>
<body data-base="{base}">
<a class="skip" href="#main">Ir al contenido</a>
<header class="topbar"><button class="menu" id="menu" aria-controls="sidebar" aria-expanded="false" aria-label="Abrir navegación">☰</button><a class="wordmark" href="{base}index.html"><span class="mark">F<span>/</span>G</span><span>FDE &amp; GTM<span class="brand-sub">ENGINEERING</span></span></a><a class="repo" href="{REPO}">GitHub <span aria-hidden="true">↗</span></a></header>
<div class="shell"><aside class="sidebar" id="sidebar"><div class="search-wrap"><label class="sr" for="search">Buscar en el manual</label><input id="search" type="search" placeholder="Buscar artículos…" autocomplete="off"><span class="shortcut">/</span></div><div id="search-results" hidden aria-live="polite"></div><nav id="nav" aria-label="Capítulos">{nav}</nav></aside>
<div class="workspace"><main id="main" class="content {"home" if p is home else ""}"><div class="breadcrumb"><a href="{base}index.html">Knowledge base</a><span>/</span>{esc(group)}</div><header class="article-header"><h1>{title}</h1><p>{esc(p["summary"])}</p></header>{main}{nextprev}<footer><span>FDE &amp; GTM Engineering</span><a href="{REPO}/blob/master/{esc(p["source"])}">Ver fuente Markdown ↗</a></footer></main>{toc}</div></div>
<script id="search-data" type="application/json">{search_json}</script></body></html>"""
        target=OUT/p["path"]
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_text(content,encoding="utf-8")
    print(f"Built {len(all_pages)} Markdown pages into {OUT}")

if __name__=="__main__":
    build()
