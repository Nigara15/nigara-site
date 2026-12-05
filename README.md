# Nigara Kamaldinova — Personal Website

A multilingual (Kazakh / Russian / English) personal website built for
**Software Engineering — Teacher-Supervised Individual Study #01 (TSIS #01)**
at KBTU, using a documented vibe-coding workflow.

- **Live site (HTTPS):** https://nigara.freedev.app
- **Hosting:** InfinityFree (free hosting, free `freedev.app` subdomain)
- **Author:** Nigara Kamaldinova, 3rd-year student, School of Information
  Technology and Engineering (SITE), KBTU — Information Systems

## What the site contains

| Section | Content |
|---|---|
| Home | Short introduction, language selector |
| Education | KBTU (SITE, Information Systems, 3rd year), Gymnasium No. 132, exams taken (IELTS, UNT) — no scores, dates or certificates shown |
| Subjects | Eight university courses with short, factual descriptions |
| Projects | FinTrack (group full-stack web project), 3D models (kitchen, weapon, teapot) |
| Hobbies | Pilates, aerostretching |
| Plans | Graduate and work in the field of study |
| Contact | GitHub profile link, e-mail, short privacy statement |

## Languages

Kazakh (`kk`), Russian (`ru`) and English (`en`). The default language is
English. The visitor's choice is stored only in the browser (`localStorage`,
key `lang`) and restored on the next visit. Page language (`<html lang>`),
title and meta description change together with the selected language.

## Tech stack

- Plain **HTML5**, **CSS3** and **vanilla JavaScript** — no frameworks,
  no build step, no npm packages, no external CDNs, no trackers or analytics.
- System font stacks only (Segoe UI / system-ui, Georgia) — no web fonts loaded.
- All text lives in `js/i18n.js`; `index.html` only carries `data-i18n` keys
  with English fallback text.

## Project structure

```
.
├── index.html        # Single page: semantic markup, data-i18n keys
├── css/
│   └── style.css     # Cream/brown theme, responsive layout, reduced-motion support
├── js/
│   ├── i18n.js       # Translations: window.TRANSLATIONS = { kk, ru, en }
│   └── main.js       # Language switching, mobile menu, scroll spy, reveal, footer year
├── README.md
└── AGENTS.md         # Instructions for AI coding agents
```

## Run locally

No installation is required.

1. Clone or download the repository.
2. Open `index.html` in a browser.

Optional local server (any static server works):

```bash
python3 -m http.server 8000
# then open http://localhost:8000
```

## Deployment (InfinityFree)

1. Upload the **contents** of the project folder (`index.html`, `css/`, `js/`)
   into the `htdocs` directory using the InfinityFree File Manager or FTP.
   `index.html` must sit directly in `htdocs`, not in a subfolder.
2. Open the HTTPS version of the subdomain and re-check every language,
   navigation link and the mobile layout on the hosted site.

New domains can take time to become visible everywhere because of DNS
caching (InfinityFree states up to 72 hours).

## Accessibility and privacy

- Skip-to-content link, visible focus outlines, semantic landmarks
  (`header`, `nav`, `main`, `footer`), `aria-label`s that follow the selected language.
- Mobile menu with `aria-expanded`, closes on link click and on `Esc`.
- `prefers-reduced-motion` is respected.
- No phone number, home address, grades, documents or private identifiers
  are published. The only contact data are a GitHub profile and an e-mail address.
- The page is marked `noindex, nofollow` (not indexed by search engines).

## Known limitations

- The scroll-reveal animation CSS is scoped to `html.js`, but the class `js`
  is not currently added to `<html>`, so blocks are simply visible without animation.
- The Projects section has no links or images yet.
- No achievements or extracurricular section yet; none are claimed.
- Translations were reviewed by the author; machine assistance may have been used for drafting.

## AI-assisted development

The site was produced with AI coding assistants (vibe-coding platform
**Bolt.new** and **Claude**). The prompts, responses and review notes are kept
separately as the AI-evidence record required by the course. All code was
inspected by the author, who is responsible for every requirement, design
choice and line of submitted code.

## License and credits

- Original code and text by Nigara Kamaldinova. License: _to be chosen by the author before publishing (for example MIT)._
- No third-party libraries, fonts, images or icons are used. The favicon is an
  inline SVG with the initials "NK".
