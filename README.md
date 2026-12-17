# FDE & GTM Engineering

A bilingual (English/Spanish) living knowledge base about Forward Deployed Engineering, Go-to-Market, B2B SaaS metrics and product decisions. All examples are hypothetical. Never commit sensitive customer or company information to this public repository.

## Add a chapter

Spanish content lives in `content/` and English translations in `content/en/`. Add both language versions using the same category folder and filename (filenames are sorted alphabetically). The build validates translation coverage. Every chapter starts with:

```markdown
# Article title
<!-- summary: A brief description. -->

## First section

Article content.
```

The navigation, home page, table of contents and search index are generated from these Markdown files automatically. Both language versions have their own navigation and search. A language switch links corresponding articles. English is the default at the site root; Spanish pages live under `/es/`. Existing `/en/` links continue to work as English aliases.

## Equations

Use LaTeX in Markdown: inline math with `$...$` or display math on separate lines between `$$` delimiters. Escape dollar currency amounts as `\$100`. Pandoc renders equations to native MathML without external JavaScript.

## Local development

Requires Python 3 and [Pandoc](https://pandoc.org/installing.html).

```sh
python3 scripts/build.py
python3 -m http.server 8000 --directory _site
```

Open http://localhost:8000. Generated HTML is ignored by Git; Markdown remains the source of truth.

## GitHub Pages

In this repo: Settings → Pages → Build and deployment → Source → GitHub Actions. The workflow builds and publishes the site on every push to the default branch. Run it manually from Actions if enabling Pages after the first push.

## Sources

The initial content is adapted from the project's GTM Impact Engineering playbook and learning exercises, with illustrative examples. It is not a report about an actual company.
