# MkDocs Cheat Sheet

Keep this open while editing. All syntax below renders correctly on the website.

---

## Theorems & Definitions

=== "Theorem"
    ```markdown
    !!! theorem "Chen's relation"
        Let $X$ be a smooth path. Then
        $$\mathbb{X}_{s,t} = \mathbb{X}_{s,u} + \mathbb{X}_{u,t} + X_{s,u} \otimes X_{u,t}.$$
    ```

=== "Proof"
    ```markdown
    !!! proof
        Split the domain of integration. $\square$
    ```

=== "Definition"
    ```markdown
    !!! definition "$p$-variation"
        The $p$-variation of $X$ is
        $$V_p(X) := \sup_{\mathcal{P}} \left(\sum |X_t - X_s|^p\right)^{1/p}.$$
    ```

=== "Proposition / Lemma"
    ```markdown
    !!! proposition "Embedding theorem"
        For $p < q$, we have $V_q(X) \leq V_p(X)$.
    ```

=== "Exercise"
    ```markdown
    !!! exercise "Exercise 1.1.7"
        Show that $V_1(X) = \int_0^T |X'_t| \, dt$.
    ```

=== "Remark / Example"
    ```markdown
    !!! remark "Why $p < 3$?"
        Two levels suffice for Brownian motion.

    !!! example "Linear path"
        Let $X_t = tv$. Then $\mathbb{X}_{s,t} = \frac{(t-s)^2}{2} v \otimes v$.
    ```

> **VS Code shortcut**: Type `thm`, `proof`, `def`, `prop`, `lem`, `ex`, `rem`, `exa` + **Tab** to auto-insert.

---

## Citations

```markdown
As shown in \cite{FrizHairer2020}, rough paths satisfy...
Multiple refs: \cite{Gubinelli2004,Le2020}
```

Renders as: As shown in **[FH2020]**, rough paths satisfy... **[Gub2004]** **[Le2020]**

> **VS Code shortcut**: Type `cite` + **Tab**

Add new references to `docs/bibliography/bib/references.bib`.

---

## Math

```markdown
Inline: $\alpha + \beta$ and $\mathbb{X}_{s,t}$
```

### Display math — IMPORTANT formatting rules

```markdown
Text before the equation.

$$
\int_0^t f(Y_s) \, dX_s = \lim_{n\to\infty} \sum_{i} f(Y_{t_i}) (X_{t_{i+1}} - X_{t_i})
$$

Text after the equation.
```

**Rules for `$$` blocks:**
1. **Blank line BEFORE** the opening `$$` (truly empty, no spaces)
2. **Blank line AFTER** the closing `$$` (truly empty, no spaces)
3. **NO blank lines** between `$$` and the math content
4. Inside admonitions, `$$` and content stay indented (4 spaces), but blank lines are truly empty

**Wrong** (won't render):
```markdown
Text before.
$$
E = mc^2
$$
Text after.
```

**Right** (renders correctly):
```markdown
Text before.

$$
E = mc^2
$$

Text after.
```

> **VS Code shortcut**: Type `math` + **Tab** for display math block

---

## Links & Images

```markdown
[Link text](../foundations/chapter-1.md)     ← internal link (relative path)
[External](https://example.com)               ← external link
![Description](images/photo.png)              ← image (put file in docs/images/)
```

---

## Sections

```markdown
## Section title          ← renders as small-caps heading
### Subsection title      ← renders as bold heading
```

---

## Common mistakes

| Wrong | Right |
|-------|-------|
| `> [!theorem]` (Obsidian) | `!!! theorem "Title"` |
| `[[page-name]]` (Obsidian) | `[text](../path/page.md)` |
| `[@key]` (pandoc) | `\cite{key}` |
| 2-space indent in admonition | **4-space** indent |
| Forgetting blank line after `!!!` | Always add blank line |

---

## Preview

**Always preview in the browser**, not in VS Code:

```bash
python3 -m mkdocs serve    # then open http://127.0.0.1:8000
```

The browser auto-reloads when you save. VS Code's preview does NOT render `!!!` or `\cite{}` correctly.
