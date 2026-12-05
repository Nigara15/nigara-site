# AGENTS.md — Instructions for AI coding agents

This file tells AI coding assistants how to work in this repository.
Read it fully before changing any file.

## Project scope

A static, three-language (Kazakh, Russian, English) personal website of
**Nigara Kamaldinova**, KBTU student (SITE, Information Systems, 3rd year).
Course context: Software Engineering TSIS #01. Hosting: InfinityFree,
URL https://nigara.freedev.app.

In scope: education, subjects, projects, hobbies, future plans, contact links,
privacy statement, language switching, responsive layout, accessibility.

Out of scope: backend, user accounts or login, databases, forms that send
data, analytics or trackers, paid services, external CDNs.

## Repository map

```
index.html     Single page. Elements carry data-i18n="key" with English fallback text.
css/style.css  All styling. Design tokens are CSS variables in :root.
js/i18n.js     window.TRANSLATIONS = { kk: {...}, ru: {...}, en: {...} }.
js/main.js     Language switching (event delegation), mobile menu, scroll spy,
               reveal on scroll, footer year. Plain IIFE, no modules.
```

Script load order matters: `js/i18n.js` first, then `js/main.js`.

## Commands

There is no build step and no package manager.

```bash
python3 -m http.server 8000    # run locally, open http://localhost:8000
```

Before finishing a change:

1. Open the page and switch KZ / RU / EN; nothing may stay untranslated.
2. Check at widths 360 px, 768 px and 1280 px (the menu collapses below 900 px).
3. Open the browser console: there must be no errors.
4. Tab through the page with the keyboard: focus must always be visible.

## Conventions

### General
- Plain HTML, CSS and vanilla JavaScript (ES5-compatible style, `var`, IIFE).
- Do **not** add frameworks, npm packages, build tools, external scripts,
  web fonts, images from other sites or tracking code.
- Keep the code readable and commented only where it helps; remove unused code.
- Use UTF-8. Kazakh letters (ә ғ қ ң ө ұ ү һ і) and Cyrillic must render correctly.

### HTML
- Semantic landmarks, one `<h1>`, ordered headings, meaningful link text.
- Every user-visible string uses a `data-i18n` key, except the brand name FinTrack.
- Attributes that need translation (e.g. `aria-label`) use `data-i18n-attr="attr:key"`.
- Keep `<html lang>`, `<title>` and meta description in sync with the language
  (done in `setLanguage()` in `js/main.js`).

### Translations
- Keys must be **identical** in `kk`, `ru` and `en`. Adding a key means adding it in all three.
- Terminology must stay consistent across languages (course names, KBTU, SITE).
- Do not machine-translate silently: flag uncertain Kazakh or Russian wording for the author to review.

### CSS
- Use the variables in `:root` (`--bg`, `--text`, `--accent`, ...) instead of hard-coded colours.
- Mobile menu breakpoint: `max-width: 900px`.
- Keep `prefers-reduced-motion` support and `:focus-visible` outlines.

### JavaScript
- Language buttons use event delegation on `document` (`[data-lang]`).
- The chosen language is stored in `localStorage` key `lang`, always inside `try/catch`.
- Remove debug output (such as `console.log`) before the final release.

## Content and privacy rules (strict)

- Use **only truthful information provided by the author**. Never invent
  achievements, grades, certificates, projects, links, dates or quotes.
- Never publish: phone number, home address, grades, scores, documents, ID numbers, private photos.
- Do not add photos or personal details of other people.
- If information is missing, leave the section out or state that it is not available; do not fill it with placeholder text.
- Third-party material (images, icons, fonts, code) may be added only with a
  recorded source and licence.

## Acceptance criteria

The full list is in `docs/01_requirements.md` (AC-01 to AC-20, grouped by user
story US-01 to US-08) and is traced to tests in `docs/05_traceability.md` and
`docs/06_test_plan.md`. In short, a change is acceptable only if:

- The site opens over HTTPS with no broken links or missing assets.
- Kazakh, Russian and English versions of all text, labels and metadata are complete and consistent (AC-05 to AC-07).
- The language can be switched at any time and the choice persists (AC-08, AC-09).
- The layout and menu work on mobile and desktop (AC-10 to AC-12).
- The page stays keyboard-operable with visible focus and respects reduced motion (AC-16 to AC-18).
- No private identifiers or fabricated claims are published (AC-04, AC-15).
- There are no console errors, unused code or external requests.

Run `python3 tools/check_i18n.py` after any change to `index.html` or `js/i18n.js`.

## Known issues (open)

- `html.js .reveal` styles never apply because the `js` class is not set on `<html>`.
  Fix: add `document.documentElement.classList.add("js");` at the start of `js/main.js`
  (and confirm content stays visible if JavaScript fails).
- The Projects section has no links or images yet.

## Working agreement for agents

1. Read this file, `README.md` and the files you will change before editing.
2. Make small, focused changes with a clear explanation of what and why.
3. Do not touch unrelated files or reformat whole files.
4. Never add secrets, passwords or tokens to the repository.
5. After a change, state which acceptance criteria you checked and how.
6. When a request conflicts with the rules above, say so instead of silently complying.
