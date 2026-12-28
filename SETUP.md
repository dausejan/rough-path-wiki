# Repository Setup Guide (one-time, for admins)

## 1. Create the GitHub repository

1. Go to https://github.com/new
2. Name: `rough-path-wiki`
3. Visibility: Public (required for free GitHub Pages)
4. Do NOT initialize with README (we already have one)
5. Click "Create repository"

## 2. Push the code

```bash
cd rough-path-wiki
git init
git add -A
git commit -m "Initial commit: Rough Path Wiki with book theme and alpha citations"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/rough-path-wiki.git
git push -u origin main
```

## 3. Enable GitHub Pages

1. Go to repository **Settings** → **Pages**
2. Under "Build and deployment":
   - Source: **GitHub Actions** (not "Deploy from a branch")
3. Save

## 4. Configure branch protection (recommended)

1. Go to **Settings** → **Branches**
2. Add rule for `main`:
   - ✅ Require a pull request before merging
   - ✅ Require status checks to pass (select the `build` check from CI)
   - ✅ Do not allow bypassing the above settings

This ensures all changes go through PR review and CI validation.

## 5. Invite editors

1. Go to **Settings** → **Collaborators**
2. Add editors by GitHub username
3. They can now clone, branch, edit, and submit PRs

## How deployment works

```
Editor                    GitHub                    Live site
──────                    ──────                    ─────────
Edit .md locally    →     Push branch           →    (nothing yet)
                          CI builds & validates
                          Open PR               →    (nothing yet)
                          Review & merge to main →   Auto-deploy via Actions
                                                →    Live in ~1-2 min
```

- **Every push**: CI builds the site to catch errors (`ci.yml`)
- **Merge to main**: Auto-deploys to GitHub Pages (`deploy.yml`)
- **Live URL**: `https://YOUR-USERNAME.github.io/rough-path-wiki/`

## Custom domain (optional)

1. Buy a domain (e.g., `roughpaths.org`)
2. Add a `CNAME` file to the repo root containing your domain
3. Configure DNS with your domain provider:
   - Add a `CNAME` record pointing to `YOUR-USERNAME.github.io`
4. In **Settings** → **Pages**, enter your custom domain
