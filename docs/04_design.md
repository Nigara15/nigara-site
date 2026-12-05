# 04. Software design

## 1. Sitemap

One page, seven anchored sections. The header (with the language selector) stays
visible while scrolling, so the language can be changed from any part of the site.

```
index.html
├── #home        Home / introduction / "Get in touch"
├── #education   Education: KBTU, school, exams
├── #subjects    Subjects (8 courses)
├── #projects    Projects (FinTrack, 3D models)
├── #hobbies     Hobbies
├── #plans       Future plans
└── #contact     GitHub, e-mail, privacy statement (footer)
```

## 2. Low-fidelity wireframes

### Desktop (≥ 901 px)

```
+--------------------------------------------------------------------+
| (NK)  Home Education Subjects Projects Hobbies Plans Contact [KZ RU EN]|
+--------------------------------------------------------------------+
|                              (NK)                                  |
|                         Hello, I am                                |
|                     NIGARA KAMALDINOVA                             |
|            3rd year student, KBTU SITE, Information Systems        |
|                  [ Get in touch ]                                  |
+--------------------------------------------------------------------+
| Education                                                          |
|  | o [card] KBTU / SITE ...                                        |
|  | o [card] Gymnasium No. 132                                      |
|  [card] Exams: IELTS, UNT                                          |
+--------------------------------------------------------------------+
| Subjects   [card][card][card]                                      |
|            [card][card][card]   (auto-fit grid)                    |
+--------------------------------------------------------------------+
| Projects [card][card] | Hobbies [card][card] | Plans [card]        |
+--------------------------------------------------------------------+
| Contact  [ My GitHub profile ] [ e-mail ]                          |
+--------------------------------------------------------------------+
| (NK)  privacy statement   © 2026 Nigara Kamaldinova                |
+--------------------------------------------------------------------+
```

### Mobile (≤ 900 px)

```
+------------------------------+      +------------------------------+
| (NK)        [KZ RU EN]  [=]  |      | (NK)        [KZ RU EN]  [x]  |
+------------------------------+      +------------------------------+
|            (NK)              |      | Home                         |
|        Hello, I am           |      | Education                    |
|   NIGARA KAMALDINOVA         |      | Subjects                     |
|   role line (wrapped)        |      | Projects                     |
|   [ Get in touch ]           |      | Hobbies                      |
+------------------------------+      | Plans                        |
| Education                    |      | Contact                      |
|  [card]                      |      +------------------------------+
|  [card]                      |      (menu open, content below)
| Subjects  [card]             |
|           [card] ...         |
+------------------------------+
```

## 3. Architecture

A static client-side site: no server code, no database, no build step.

| Component | Responsibility |
|---|---|
| `index.html` | Semantic markup; each visible text has `data-i18n="key"` and English fallback text |
| `css/style.css` | Theme variables, layout, responsive rules, focus styles, reduced motion |
| `js/i18n.js` | Dictionary `window.TRANSLATIONS = { kk, ru, en }` with identical keys |
| `js/main.js` | Language switching, mobile menu, scroll spy, reveal on scroll, footer year |
| Browser `localStorage` | Stores the chosen language under the key `lang` |
| InfinityFree `htdocs` | Serves the static files over HTTPS |

**Navigation:** in-page anchors (`#education`, ...), smooth scrolling, `scroll-margin-top`
for the sticky header, an `IntersectionObserver` highlights the current section,
and the menu collapses below 900 px.

**Language-switching mechanism:** one click listener on `document` (event delegation)
reacts to any element with `data-lang`. `setLanguage(lang)` takes the dictionary,
replaces the text of every `[data-i18n]` element, sets translated attributes from
`[data-i18n-attr]`, updates `<html lang>`, `document.title` and the meta description,
marks the active button (`aria-pressed`) and saves the choice. On load the saved
language is used, otherwise English.

**Storage approach:** only `localStorage` (key `lang`, values `kk`/`ru`/`en`), always in
`try/catch` so the site still works if storage is blocked. No cookies, no server data.

## 4. Design decisions and trade-offs

| ID | Decision | Alternatives | Why chosen | Trade-offs |
|---|---|---|---|---|
| DD-01 | One page with a client-side dictionary for all three languages | Three separate HTML files; server-side language routing | A language switch works from every part of the page without losing position; content stays separate from markup; easy to keep keys consistent | With JavaScript disabled only the English fallback is visible; search engines see mainly English text (acceptable: the site is `noindex`) |
| DD-02 | Plain HTML/CSS/JS with no framework or CDN | Bootstrap, Tailwind, React | Smallest size, no external requests (privacy and performance), simple to explain and maintain | More hand-written CSS; fewer ready-made components |
| DD-03 | `localStorage` for the language preference | Cookie; URL parameter; no persistence | No data sent to a server; simple; works offline | Not shared between devices; unavailable in some private modes (handled with `try/catch`) |
| DD-04 | System font stacks instead of web fonts | Google Fonts | No third-party requests; faster; Cyrillic and Kazakh glyphs supported by system fonts | Appearance differs slightly by operating system |

**Reuse and licences:** no third-party code, libraries, icons, fonts or images are reused.
If anything is added later it must be listed in the README with source and licence.

## 5. UML diagrams (editable source)

- `diagrams/usecase.mmd` — use-case diagram
- `diagrams/component.mmd` — component diagram
- `diagrams/language_switch_sequence.mmd` — sequence diagram for language switching

Paste a file into https://mermaid.live to view or export it.
