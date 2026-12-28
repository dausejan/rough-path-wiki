# Contributing to The Rough Path Wiki

## Quick start for editors

### One-time setup

```bash
# 1. Clone the repository
git clone https://github.com/YOUR-ORG/rough-path-wiki.git
cd rough-path-wiki

# 2. Install dependencies (Python 3.10+ required)
pip install -r requirements.txt
pip install -e plugins/

# 3. Start the local preview server
python3 -m mkdocs serve
```

Open http://127.0.0.1:8000 in your browser. The page auto-reloads when you save changes.

### Editing workflow

```bash
# 1. Create a branch for your changes
git checkout -b my-edit-chapter-3

# 2. Edit the markdown files in docs/
#    (use any editor: VS Code, Obsidian, vim, etc.)

# 3. Preview locally — the browser auto-reloads on save
#    (mkdocs serve should still be running)

# 4. Commit and push
git add docs/foundations/chapter-3.md
git commit -m "Add Chapter 3: Brownian motion as a rough path"
git push origin my-edit-chapter-3

# 5. Open a Pull Request on GitHub
#    - CI automatically builds and validates your changes
#    - A maintainer reviews and merges
#    - Merging to main auto-deploys to the live site
```

### Writing citations

Use `\cite{bibtex-key}` in your markdown:

```markdown
As shown in \cite{FrizHairer2020}, rough paths satisfy Chen's relation.
Multiple references: \cite{Gubinelli2004,Le2020}
```

This renders as clickable alpha-style labels: [FH2020], [Gub2004], [Le2020].

A "References" section with the full citations automatically appears at the
bottom of the page. The complete bibliography is at `/bibliography/references/`.

Add new references to `docs/bibliography/bib/references.bib`.

### Writing theorems and proofs

```markdown
!!! theorem "Chen's relation"
    Let $X$ be a smooth path. Then its iterated integrals satisfy
    $$\mathbb{X}_{s,t} = \mathbb{X}_{s,u} + \mathbb{X}_{u,t} + X_{s,u} \otimes X_{u,t}.$$

!!! proof
    Splitting the domain of integration yields the desired identity. $\square$
```

Available admonition types: `theorem`, `proof`, `definition`, `lemma`,
`proposition`, `corollary`, `remark`, `note`.

### Writing math

- Inline: `$\alpha + \beta$`
- Display: `$$\int_0^t X_s \, ds$$`

Math is rendered by MathJax. Use standard LaTeX math syntax.

### Linking between pages

```markdown
See [Chapter 1](../foundations/chapter-1.md) for background.
See [Stochastic Sewing](../modern-topics/stochastic-sewing.md) for extensions.
```

Use relative paths from the current file's location.

## What happens after you push

| Event | What happens |
|-------|-------------|
| Push to any branch | CI builds the site and validates it (`ci.yml`) |
| Open a Pull Request | CI runs, maintainers review |
| Merge to `main` | Site auto-deploys to GitHub Pages (`deploy.yml`) |
| Push directly to `main` | Site auto-deploys immediately |

The live site updates within ~1-2 minutes of merging to `main`.

## Project structure

```
docs/
├── index.md              # Homepage
├── foundations/          # Core chapters (Friz & Hairer structure)
├── modern-topics/        # Expert expository chapters
├── recent-applications/  # Current research directions
├── bibliography/
│   ├── references.md     # Full bibliography page
│   └── bib/
│       └── references.bib # Add new references here
├── stylesheets/
│   └── book-theme.css    # Custom theme (edit with care)
└── javascripts/
    └── mathjax.js        # MathJax config

plugins/
└── alpha_citations/      # Citation plugin (edit with care)
```
