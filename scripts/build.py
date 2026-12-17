#!/usr/bin/env python3
"""Build a bilingual static, GitHub Pages-compatible knowledge base from Markdown."""
from pathlib import Path
import html
import json
import re
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "_site"
CATEGORIES = {
    "fundamentos": {
        "es": ("Fundamentos", "Los principios de FDE, GTM y la creación de valor."),
        "en": ("Foundations", "The principles of FDE, GTM, and value creation."),
    },
    "metricas": {
        "es": ("Métricas", "Economía SaaS, ROI y atribución de ingresos."),
        "en": ("Metrics", "SaaS economics, ROI, and revenue attribution."),
    },
    "playbooks": {
        "es": ("Playbooks", "Instrumentación, expansión, priorización y pricing."),
        "en": ("Playbooks", "Instrumentation, expansion, prioritization, and pricing."),
    },
    "casos": {
        "es": ("Casos prácticos", "Aplicar los conceptos a una decisión real o hipotética."),
        "en": ("Case studies", "Apply the concepts to a real or hypothetical decision."),
    },
}
UI = {
    "es": dict(home="Inicio", manual="Manual vivo", knowledge="Base de conocimiento",
               chapters="Capítulos", search_label="Buscar en el manual", search_placeholder="Buscar artículos…",
               empty="No se encontraron artículos.", explore="Explorar el manual", toc="En esta página",
               prev="Anterior", next="Siguiente", page_nav="Navegación entre capítulos", skip="Ir al contenido",
               menu="Abrir navegación", source="Ver fuente Markdown", language="Idioma"),
    "en": dict(home="Home", manual="Living handbook", knowledge="Knowledge base",
               chapters="Chapters", search_label="Search the handbook", search_placeholder="Search articles…",
               empty="No articles found.", explore="Explore the handbook", toc="On this page",
               prev="Previous", next="Next", page_nav="Chapter navigation", skip="Skip to content",
               menu="Open navigation", source="View Markdown source", language="Language"),
}
REPO = "https://github.com/pabloluceroschneider/fde-gtm-engineering"
LANG_ROOTS = {"es": ROOT / "content", "en": ROOT / "content" / "en"}
PREFIX = {"en": "", "es": "es/"}


def esc(s):
    return html.escape(str(s), quote=True)


def read_page(path, lang):
    source = path.read_text(encoding="utf-8")
    match = re.match(r"^# (.+)\n\s*<!-- summary: (.+?) -->\s*\n", source)
    if not match:
        raise ValueError(f"{path}: expected heading and summary comment")
    rel = path.relative_to(LANG_ROOTS[lang])
    return dict(title=match[1], summary=match[2], body=source[match.end():].strip(),
                path=rel.with_suffix(".html").as_posix(), source=path.relative_to(ROOT).as_posix(),
                group=rel.parts[0] if len(rel.parts)>1 else "")


def render_markdown(text):
    return subprocess.run(
        ["pandoc", "-f", "gfm+tex_math_dollars-raw_html", "-t", "html5", "--mathml", "--wrap=none"],
        input=text, text=True, capture_output=True, check=True
    ).stdout


def toc_from(body, lang):
    items=[]
    for level, slug, label in re.findall(r'<h([23]) id="([^"]+)">(.*?)</h\1>', body, flags=re.S):
        items.append(f'<a class="toc-level-{level}" href="#{esc(slug)}">{esc(html.unescape(re.sub("<[^>]+>", "", label)))}</a>')
    return f'<aside class="toc"><div class="tiny-heading">{UI[lang]["toc"]}</div>' + "".join(items) + "</aside>" if items else ""


def collect_pages(lang):
    root=LANG_ROOTS[lang]
    home=read_page(root/"index.md",lang)
    articles=[read_page(p,lang) for key in CATEGORIES for p in sorted((root/key).glob("*.md"))]
    for p in root.rglob("*.md"):
        rel=p.relative_to(root)
        if lang=="es" and rel.parts[0]=="en":
            continue
        if rel.as_posix() != "index.md" and (len(rel.parts)!=2 or rel.parts[0] not in CATEGORIES):
            raise ValueError(f"Unknown category for {p}; update CATEGORIES in build.py.")
    return [home]+articles


def build_language(lang, all_pages, output_prefix=None):
    # Keep legacy English URLs as fully functional aliases, without duplicating Markdown.
    output_prefix = PREFIX[lang] if output_prefix is None else output_prefix
    ui=UI[lang]
    home=all_pages[0]
    articles=all_pages[1:]
    categories={k: v[lang] for k,v in CATEGORIES.items()}
    search=[dict(title=p["title"],summary=p["summary"],body=p["body"],
                 path=p["path"],group=categories.get(p["group"],(ui["home"],))[0]) for p in all_pages]
    search_json=json.dumps(search,ensure_ascii=False).replace("<","\\u003c")
    for p in all_pages:
        # base resolves paths within the language; asset_base resolves to the site root.
        asset_base=("../" if output_prefix else "") + ("../" if p["group"] else "")
        asset_base=asset_base or "./"
        base=asset_base+PREFIX[lang]
        other_lang="en" if lang=="es" else "es"
        alternates={l: asset_base+PREFIX[l]+p["path"] for l in UI}
        switch=""
        for l in ("en","es"):
            current=' aria-current="true"' if l==lang else ""
            cls=" active" if l==lang else ""
            name="Español" if l=="es" else "English"
            switch+=f'<a class="lang-option{cls}" href="{esc(alternates[l])}" lang="{l}" hreflang="{l}" title="{name}" aria-label="{name}"{current}>{l.upper()}</a>'
        nav=f'<a class="nav-link {"active" if p is home else ""}" href="{base}index.html" {"aria-current=page" if p is home else ""}>{ui["home"]}</a>'
        for key,(title,_) in categories.items():
            nav+=f'<div class="nav-heading">{esc(title)}</div>'
            for a in articles:
                if a["group"]==key:
                    active="active" if a is p else ""
                    aria='aria-current="page"' if a is p else ""
                    nav+=f'<a class="nav-link {active}" {aria} href="{base}{esc(a["path"])}">{esc(a["title"])}</a>'
        body=render_markdown(p["body"])
        group=categories.get(p["group"],(ui["manual"],))[0]
        if p is home:
            cards=""
            for key,(title,subtitle) in categories.items():
                group_pages=[a for a in articles if a["group"]==key]
                links="".join(f'<a href="{base}{esc(a["path"])}">{esc(a["title"])} <span aria-hidden="true">→</span></a>' for a in group_pages)
                cards+=f'<section class="chapter-card"><h2>{esc(title)}</h2><p>{esc(subtitle)}</p><div class="chapter-links">{links}</div></section>'
            main=f'<div class="home-text markdown">{body}</div><h2 class="section-title">{ui["explore"]}</h2><div class="chapter-grid">{cards}</div>'
            toc=""
            nextprev=""
        else:
            main=f'<article class="markdown">{body}</article>'
            toc=toc_from(body,lang)
            i=all_pages.index(p)
            prev=all_pages[i-1]
            nxt=all_pages[i+1] if i+1<len(all_pages) else home
            nextprev=f'<nav class="page-nav" aria-label="{ui["page_nav"]}"><a href="{base}{esc(prev["path"])}"><small>{ui["prev"]}</small>← {esc(prev["title"])}</a><a href="{base}{esc(nxt["path"])}"><small>{ui["next"]}</small>{esc(nxt["title"])} →</a></nav>'
        title=esc(p["title"])
        content=f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · FDE &amp; GTM Engineering</title><meta name="description" content="{esc(p["summary"])}">
<link rel="canonical" href="{esc(alternates[lang])}">
<link rel="alternate" hreflang="{other_lang}" href="{esc(alternates[other_lang])}">
<link rel="stylesheet" href="{asset_base}assets/styles.css"><script defer src="{asset_base}assets/app.js"></script></head>
<body data-base="{base}" data-empty="{esc(ui["empty"])}">
<a class="skip" href="#main">{ui["skip"]}</a>
<header class="topbar"><button class="menu" id="menu" aria-controls="sidebar" aria-expanded="false" aria-label="{ui["menu"]}">☰</button><a class="wordmark" href="{base}index.html"><span class="mark">F<span>/</span>G</span><span>FDE &amp; GTM<span class="brand-sub">ENGINEERING</span></span></a><div class="header-actions"><nav class="language-switch" aria-label="{ui["language"]}">{switch}</nav><a class="repo" href="{REPO}">GitHub <span aria-hidden="true">↗</span></a></div></header>
<div class="shell"><aside class="sidebar" id="sidebar"><div class="search-wrap"><label class="sr" for="search">{ui["search_label"]}</label><input id="search" type="search" placeholder="{ui["search_placeholder"]}" autocomplete="off"><span class="shortcut">/</span></div><div id="search-results" hidden aria-live="polite"></div><nav id="nav" aria-label="{ui["chapters"]}">{nav}</nav></aside>
<div class="workspace"><main id="main" class="content {"home" if p is home else ""}"><div class="breadcrumb"><a href="{base}index.html">{ui["knowledge"]}</a><span>/</span>{esc(group)}</div><header class="article-header"><h1>{title}</h1><p>{esc(p["summary"])}</p></header>{main}{nextprev}<footer><span>FDE &amp; GTM Engineering</span><a href="{REPO}/blob/master/{esc(p["source"])}">{ui["source"]} ↗</a></footer></main>{toc}</div></div>
<script id="search-data" type="application/json">{search_json}</script></body></html>"""
        target=OUT/output_prefix/p["path"]
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_text(content,encoding="utf-8")


def build():
    if not shutil.which("pandoc"):
        raise SystemExit("Install Pandoc to build the Markdown site.")
    pages={lang:collect_pages(lang) for lang in UI}
    es_paths={p["path"] for p in pages["es"]}
    en_paths={p["path"] for p in pages["en"]}
    if es_paths != en_paths:
        raise ValueError(f"Missing translations: EN {sorted(es_paths-en_paths)}, ES {sorted(en_paths-es_paths)}")
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT/"assets").mkdir(parents=True)
    shutil.copytree(ROOT/"assets", OUT/"assets", dirs_exist_ok=True)
    (OUT/".nojekyll").write_text("")
    for lang in UI:
        build_language(lang,pages[lang])
    build_language("en", pages["en"], output_prefix="en/")
    print(f"Built {sum(len(p) for p in pages.values())} Markdown pages (EN/ES), plus {len(pages['en'])} legacy English aliases, into {OUT}")


if __name__=="__main__":
    build()
