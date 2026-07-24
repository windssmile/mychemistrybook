# Zensical Color Toggle Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add Zensical Modern's native light/dark palette toggle, using system preference for a reader's first visit and retaining a reader's manual choice across navigation and reloads.

**Architecture:** `mkdocs.yml` remains the only runtime configuration file. A two-entry `theme.palette` list maps the system light preference to Zensical `default` and the system dark preference to `slate`; Zensical renders and persists the adjacent native palette control. No CSS, JavaScript, templates, content files, or publishing workflow files change.

**Tech Stack:** Zensical 0.0.51, YAML configuration, Zensical Modern theme, browser-based responsive verification.

---

## Files and responsibilities

- Modify: `mkdocs.yml:10-25` — declare the two native palettes and accessible Chinese toggle labels.
- Do not modify: `content/stylesheets/extra.css`, `content/javascripts/mathjax.js`, `requirements.txt`, `.github/workflows/pages.yml` — the feature must be framework-native.

### Task 1: Add the native palette configuration

**Files:**
- Modify: `mkdocs.yml:10-25`

- [ ] **Step 1: Confirm the current configuration has no palette toggle**

Run:

```bash
rg -n '^  palette:|prefers-color-scheme|lucide/(sun|moon)|切换到(深色|浅色)模式' mkdocs.yml
```

Expected: exit status `1`, because no palette configuration is currently declared.

- [ ] **Step 2: Add the two Zensical palette entries under `theme`**

Insert this block after `font: false` and before `features:` in `mkdocs.yml`:

```yaml
  palette:
    - media: "(prefers-color-scheme: light)"
      scheme: default
      toggle:
        icon: lucide/sun
        name: 切换到深色模式
    - media: "(prefers-color-scheme: dark)"
      scheme: slate
      toggle:
        icon: lucide/moon
        name: 切换到浅色模式
```

Do not add `primary`, `accent`, a third palette entry, a theme name, custom CSS color variables, or custom JavaScript.

- [ ] **Step 3: Verify the new configuration with a strict production build**

Run:

```bash
rg -n '^  palette:|prefers-color-scheme|scheme: (default|slate)|lucide/(sun|moon)|切换到(深色|浅色)模式' mkdocs.yml
SITE_URL=https://windssmile.github.io/mychemistrybook/ \
  /private/tmp/mychemistrybook-ci-check/bin/zensical build --clean --strict
test -f site/index.html
test -f site/chapters/03-periodic-law/03-03-ionization-affinity-electronegativity/index.html
```

Expected: the first command prints the palette list, both media queries, both schemes, both icons, and both Chinese names. The build reports `No issues found`; both output pages exist.

- [ ] **Step 4: Commit the configuration change**

```bash
git add mkdocs.yml
git commit -m "feat: add Zensical color toggle"
```

### Task 2: Verify light, dark, persistence, and responsive behavior

**Files:**
- Inspect: `mkdocs.yml`
- Inspect generated output: `site/index.html`, `site/chapters/03-periodic-law/03-03-ionization-affinity-electronegativity/index.html`

- [ ] **Step 1: Start a local Zensical preview**

Run:

```bash
SITE_URL=http://127.0.0.1:8013/ \
  /private/tmp/mychemistrybook-ci-check/bin/zensical serve --dev-addr 127.0.0.1:8013
```

Expected: the server reports `Serving` with `http://127.0.0.1:8013`.

- [ ] **Step 2: Verify the initial light and dark states in independent browser contexts**

Open a fresh context with `prefers-color-scheme: light`, then `http://127.0.0.1:8013/`; verify exactly one palette control beside the search control, `data-md-color-scheme="default"`, visible light surfaces, and the accessible toggle text `切换到深色模式`.

Open a separate fresh context with `prefers-color-scheme: dark`, then the same URL; verify exactly one palette control beside search, `data-md-color-scheme="slate"`, visible dark surfaces, and the accessible toggle text `切换到浅色模式`.

- [ ] **Step 3: Verify a manual choice is persistent and navigation-safe**

In the light context, click the unique palette control once. Verify that the document scheme becomes `slate`, the control name becomes `切换到浅色模式`, and there are no JavaScript console errors. Reload the homepage and confirm the `slate` choice remains. Navigate through the site UI to `/chapters/03-periodic-law/03-03-ionization-affinity-electronegativity/`, then return home through the site header; confirm the palette remains `slate` and MathJax formulas remain rendered.

- [ ] **Step 4: Verify desktop and 390px layout in both schemes**

At normal desktop width and at 390px width, inspect the homepage and 3.3 chapter in both `default` and `slate`. For every inspected page, confirm:

```text
- The palette button is visible beside search and has one accessible label.
- Navigation, prose, tables, code and MathJax formulas remain readable.
- document.documentElement.scrollWidth equals document.documentElement.clientWidth.
- The homepage card grid has one column at 390px.
```

- [ ] **Step 5: Run the final clean build and record the verified command in the commit message trail**

Run:

```bash
git diff --check
SITE_URL=https://windssmile.github.io/mychemistrybook/ \
  /private/tmp/mychemistrybook-ci-check/bin/zensical build --clean --strict
git status --short --branch
```

Expected: no whitespace errors, `No issues found`, and no uncommitted production files. If Task 1 is the only source change, do not create another commit.
