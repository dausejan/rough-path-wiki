# Editing Guide: From Your Laptop to the Live Website

> **New here?** Keep **[CHEATSHEET.md](CHEATSHEET.md)** open — it has copy-paste
> templates for every syntax you'll need. VS Code users: snippets are included
> (type `thm` + Tab for theorems, `cite` + Tab for citations, etc.).

This guide shows the complete journey of a change — from editing a file on your
machine to seeing it live on the website. No technical background required.

---

## The big picture

```
Your laptop                          GitHub                    Live website
───────────                          ──────                    ────────────
1. Edit .md file        →            4. Push branch           (nothing yet)
2. Preview locally      →            5. Open Pull Request     (nothing yet)
3. Commit changes       →            6. Maintainer merges  →  7. Auto-deploy
                                                            →  Live in ~2 min
```

You only do steps 1–3. Steps 4–7 happen automatically or are done by a maintainer.

---

## One-time setup (do this once)

### 1. Install the tools

**Install Git** (if not already installed):
- Mac: Open Terminal, run `xcode-select --install`
- Or download from https://git-scm.com/downloads

**Install Python 3** (if not already installed):
- Mac: Open Terminal, run `brew install python3`
- Or download from https://python.org/downloads

**Install GitHub CLI** (for easy authentication):
```bash
brew install gh
gh auth login
# Follow the browser prompts
```

### 2. Download the project

```bash
# Clone the repository (replace YOUR-ORG with the actual org/username)
git clone https://github.com/YOUR-ORG/rough-path-wiki.git
cd rough-path-wiki
```

### 3. Install project dependencies

```bash
pip3 install -r requirements.txt
pip3 install -e plugins/
```

### 4. Start the preview server

```bash
python3 -m mkdocs serve
```

Leave this running. Open http://127.0.0.1:8000 in your browser.
**The page auto-reloads every time you save a file.**

---

## Daily workflow (every time you want to make a change)

!!! warning "Important: VS Code preview is NOT accurate"
    **Do not rely on VS Code's built-in markdown preview.** It does not render
    MkDocs-specific syntax correctly:

    | Syntax | VS Code shows | Browser shows |
    |--------|--------------|---------------|
    | `!!! theorem "Title"` | Raw text | Styled box ✓ |
    | `\cite{Key}` | Raw text | `[FH2020]` ✓ |
    | `$\alpha$` | Raw or basic | Proper math ✓ |

    **Always preview in the browser** at http://127.0.0.1:8000 (with `mkdocs serve` running).
    The browser auto-reloads when you save. Use VS Code for editing only.

### Step 1: Get the latest version

```bash
cd rough-path-wiki
git pull origin main
```

This downloads any changes other editors have made.

### Step 2: Create a branch for your changes

```bash
# Use a descriptive name, e.g.:
git checkout -b fix-typo-chapter-1
# or
git checkout -b add-stochastic-sewing-content
```

A branch is a separate workspace. Your changes won't affect the live site
until they're reviewed and merged.

### Step 3: Edit the markdown files

Open any `.md` file in `docs/` with your editor (VS Code, Typora, Obsidian, etc.).

**Examples of what you can edit:**

| What | File | How |
|------|------|-----|
| Fix a typo | Any `.md` file | Just edit the text |
| Add a theorem | Any `.md` file | Use `!!! theorem "Title"` syntax |
| Add a citation | Any `.md` file | Use `\cite{BibTeXKey}` |
| Add an image | Any `.md` file | `![description](images/photo.png)` |
| Add a new page | Create new `.md` in `docs/` | Also add to `nav:` in `mkdocs.yml` |

**The browser preview updates automatically when you save.**

### Step 4: Check your changes locally

Look at http://127.0.0.1:8000 in your browser. Navigate to the page you edited.
Does it look right? Are the equations rendering? Are citations showing up?

If something's wrong, go back to Step 3 and fix it.

### Step 5: Commit your changes

```bash
# See what you changed
git status

# Stage the files you want to include
git add docs/foundations/chapter-1.md
# Or stage everything:
git add -A

# Commit with a descriptive message
git commit -m "Fix typo in Chen's relation theorem"
```

### Step 6: Push your branch to GitHub

```bash
git push origin fix-typo-chapter-1
# Use the same branch name you created in Step 2
```

### Step 7: Open a Pull Request

1. Go to https://github.com/YOUR-ORG/rough-path-wiki
2. You'll see a yellow banner: "fix-typo-chapter-1 had recent pushes"
3. Click **"Compare & pull request"**
4. Write a short description of what you changed
5. Click **"Create pull request"**

### Step 8: Wait for review and merge

- **CI runs automatically**: GitHub builds the site to check for errors.
  You'll see a green checkmark ✓ if everything passes, or a red ✗ if something
  is broken.
- **A maintainer reviews**: They look at your changes and either approve or
  request changes.
- **Merging**: Once approved, the maintainer clicks "Merge pull request."

### Step 9: Your changes go live

Within **1–2 minutes** of merging, the website updates automatically.
Visit the live site to see your changes.

---

## Quick reference: common tasks

### Fix a typo

```bash
git pull origin main
git checkout -b fix-typo
echo "edit the file in your editor"
git add -A
git commit -m "Fix typo"
git push origin fix-typo
# Open PR on GitHub
```

### Add a new reference

1. Edit `docs/bibliography/bib/references.bib` — add your BibTeX entry
2. Use `\cite{YourNewKey}` in any markdown file
3. Follow steps 5–9 above

### Add a new page

1. Create `docs/new-page.md`
2. Add it to the `nav:` section in `mkdocs.yml`
3. Follow steps 5–9 above

### Add an image

1. Put the image in `docs/images/` (create the folder if needed)
2. In your markdown: `![Description](images/your-image.png)`
3. Follow steps 5–9 above

---

## Troubleshooting

### "git push" asks for password

GitHub doesn't accept passwords anymore. Use GitHub CLI:
```bash
brew install gh
gh auth login
```

### "mkdocs serve" shows errors

Common causes:
- **Broken link**: A `[text](path)` points to a file that doesn't exist
- **Bad citation**: `\cite{Key}` where `Key` isn't in `references.bib`
- **YAML error**: Wrong indentation in `mkdocs.yml`

Read the error message — it usually tells you the file and line number.

### My changes aren't showing on the live site

1. Did you push your branch? (`git push origin your-branch-name`)
2. Did you open a Pull Request?
3. Was the PR merged? (Check the PR page — look for "Merged" badge)
4. Wait 2 minutes after merging — deployment takes time

### I made a mistake and want to undo

```bash
# Undo your local changes (before committing)
git checkout -- filename.md

# Undo your last commit (before pushing)
git reset --soft HEAD~1

# If already pushed, just make a new commit fixing the issue
# and push again — the history is preserved
```

---

## Getting help

- **Questions about markdown syntax**: See `CONTRIBUTING.md`
- **Questions about the project structure**: See `README.md`
- **Technical problems**: Open an issue on GitHub or ask a maintainer
