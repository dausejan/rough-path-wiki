# The Rough Path Wiki

A living mathematical treatise on rough path theory.

Built with [MkDocs Material](https://squidfunk.github.io/mkdocs-material/), featuring a custom book-like theme and alpha-style citations (e.g., `[FH2020]`).

## Guides

| Guide | For whom | What |
|-------|----------|------|
| **[EDITING-GUIDE.md](EDITING-GUIDE.md)** | All editors | Step-by-step: from editing on your laptop to live on the website |
| **[CONTRIBUTING.md](CONTRIBUTING.md)** | All editors | Markdown syntax, citations, theorems, project structure |
| **[SETUP.md](SETUP.md)** | Repository admins | One-time GitHub configuration |

## Quick start for editors

```bash
git clone https://github.com/YOUR-ORG/rough-path-wiki.git
cd rough-path-wiki
pip3 install -r requirements.txt
pip3 install -e plugins/
python3 -m mkdocs serve   # preview at http://127.0.0.1:8000
```

See **[EDITING-GUIDE.md](EDITING-GUIDE.md)** for the full workflow.
