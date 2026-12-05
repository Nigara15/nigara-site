# 01. Requirements baseline

Project: personal website of Nigara Kamaldinova (TSIS #01, Software Engineering).
IDs are stable: FR = functional requirement, NFR = non-functional requirement,
US = user story, AC = acceptance criterion, T = test (see `05_traceability.md`).

## 1. Target audience and goals

| Audience | Goal |
|---|---|
| Teacher and teaching assistants | Check the course requirements and understand the author's education and work |
| Classmates and peers | Learn about the author, find the GitHub profile |
| Potential employers / internship recruiters | See education, subjects, projects, plans, and a contact method |
| Kazakh-, Russian- and English-speaking visitors | Read everything in their own language, on a phone or a computer |

## 2. Scope, constraints, risks, exclusions

**In scope:** single-page static site; sections Home, Education, Subjects,
Projects, Hobbies, Plans, Contact; three languages (KZ/RU/EN); responsive layout;
accessibility basics; privacy statement; deployment on InfinityFree.

**Constraints:** free hosting and free subdomain only (no purchases); free tokens
of the vibe-coding platform; individual work; deadline 6 December 2026, 23:59:59;
no private data (phone, address, grades, documents).

**Risks (summary; full list in `03_privacy_ethics.md`):** DNS caching delays the
public URL; incomplete or misleading translations; oversharing; AI-generated
text with false claims; limited time before the deadline.

**Exclusions:** backend, login/authentication, databases, contact forms, comments,
analytics, trackers, paid services, external CDNs and web fonts.

## 3. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | The home page shows the author's name, role (KBTU, SITE, Information Systems, 3rd year), a short introduction, a "Get in touch" button and a language selector. | Must |
| FR-02 | The Education section shows KBTU (SITE, Information Systems, 3rd year) and the previous school (Gymnasium No. 132). | Must |
| FR-03 | The Education section lists the exams taken (IELTS, UNT) without scores, dates or certificates. | Must |
| FR-04 | The Subjects section lists the university courses with short, accurate descriptions (8 courses). | Must |
| FR-05 | The Projects section describes the projects made during studies (FinTrack, 3D models) and publishes links only when safe. | Must |
| FR-06 | The Hobbies section lists the author's hobbies (Pilates, aerostretching). | Must |
| FR-07 | The Plans section states the author's future plans. | Must |
| FR-08 | The Contact section provides a GitHub profile link, an e-mail link and a short privacy statement in the footer. | Must |
| FR-09 | The visitor can switch between Kazakh, Russian and English; all content, navigation labels, buttons, ARIA labels and page metadata change together. | Must |
| FR-10 | The selected language is remembered on the visitor's device and restored on the next visit; English is the default. | Should |
| FR-11 | The page has anchor navigation to every section, highlights the current section, and has a collapsible menu on small screens. | Must |
| FR-12 | The page language attribute, document title and meta description follow the selected language. | Must |
| FR-13 | An achievements / extracurricular activities section is published **only** if the author supplies truthful content. | Could (open) |

## 4. Non-functional requirements

| ID | Category | Requirement |
|---|---|---|
| NFR-01 | Responsiveness | The layout works from 360 px to 1920 px wide without horizontal scrolling; the menu collapses below 900 px. |
| NFR-02 | Usability | The language selector is in the sticky header, so it is reachable within one click from any scroll position. |
| NFR-03 | Accessibility | Skip link, semantic landmarks, visible focus outline, keyboard operation, ARIA labels in the active language, `prefers-reduced-motion` support, readable contrast. |
| NFR-04 | Privacy | No phone number, home address, grades, documents, private identifiers, trackers or analytics are published or used. |
| NFR-05 | Security | The public site opens over HTTPS; external links use `rel="noopener noreferrer"`; no secrets in the repository; no forms or user input processing; no external scripts. |
| NFR-06 | Performance | No third-party requests; total page weight (HTML, CSS, JS) stays under 100 KB; no render-blocking external resources. |
| NFR-07 | Maintainability | Text is separated from markup (`js/i18n.js`); the same keys exist in all three languages; no build step; README and AGENTS.md describe conventions. |
| NFR-08 | Compatibility | Works in current Chrome, Firefox, Safari and Edge; still usable if `localStorage` is unavailable. |
| NFR-09 | Localisation | UTF-8 encoding; Kazakh and Cyrillic letters render correctly on the deployed site. |

## 5. User stories and acceptance criteria

### US-01 — Understand who the author is
*As a visitor, I want to see who the author is in a few seconds, so that I know whether the site is relevant to me.* (FR-01)

- **AC-01** Given I open the site, When the page loads, Then I see the name, the role line, the introduction and the KZ / RU / EN selector.
- **AC-02** Given the home page is shown, When I click "Get in touch", Then the page scrolls to the Contact section.

### US-02 — Learn about the author's education
*As a recruiter, I want to see the university, major and previous school, so that I can assess the background.* (FR-02, FR-03)

- **AC-03** Given I open the Education section, When it is visible, Then it shows KBTU / SITE / Information Systems / 3rd year and Gymnasium No. 132.
- **AC-04** Given I read the exams block, When IELTS and UNT are listed, Then no scores, dates or certificates are shown.

### US-03 — Read the site in my language
*As a Kazakh-, Russian- or English-speaking visitor, I want to switch the language, so that I understand all content.* (FR-09, FR-12, NFR-09)

- **AC-05** Given the site is in English, When I click "KZ", Then all texts, labels, `<html lang>`, the title and the meta description are in Kazakh.
- **AC-06** Given the site is in any language, When I click "RU" or "EN", Then everything changes to Russian or English in the same way.
- **AC-07** Given any language is selected, When I read the whole page, Then no translation key, empty text or untranslated English text remains (except the brand name FinTrack).

### US-04 — Keep my language choice
*As a returning visitor, I want the site to remember my language, so that I do not have to choose it again.* (FR-10, NFR-08)

- **AC-08** Given I selected Russian, When I reload the page or come back later, Then the site opens in Russian.
- **AC-09** Given the browser blocks `localStorage`, When I open the site, Then it opens in English and every function still works.

### US-05 — Navigate on a phone
*As a mobile visitor, I want a simple menu, so that I can reach any section with my thumb.* (FR-11, NFR-01)

- **AC-10** Given the screen is 900 px wide or less, When I tap the menu button, Then the navigation opens and `aria-expanded` is `true`.
- **AC-11** Given the menu is open, When I tap a section link, Then the menu closes and that section is shown.
- **AC-12** Given the menu is open, When I press `Esc`, Then the menu closes and the focus returns to the menu button.

### US-06 — Contact the author safely
*As a visitor, I want a clear contact method, so that I can write to the author without the site exposing extra personal data.* (FR-08, NFR-04, NFR-05)

- **AC-13** Given I am in the Contact section, When I click the GitHub button, Then the profile opens in a new tab with `rel="noopener noreferrer"`.
- **AC-14** Given I am in the Contact section, When I click the e-mail button, Then my mail client opens with the author's address.
- **AC-15** Given I read every section and the footer, When I look for private data, Then no phone number, address, grades or documents are published.

### US-07 — Use the site with keyboard or reduced motion
*As a keyboard or assistive-technology user, I want a predictable focus order and no forced motion, so that the site is usable.* (NFR-03)

- **AC-16** Given the page has just loaded, When I press `Tab` once and then `Enter`, Then the "Skip to main content" link appears and moves focus to the main content.
- **AC-17** Given I tab through the page, When any control receives focus, Then a visible focus outline is shown.
- **AC-18** Given my system has "reduce motion" enabled, When I use the site, Then no animated scrolling or transitions run.

### US-08 — Review subjects and projects
*As a teacher, I want to see the courses and projects, so that I can check the author's learning evidence.* (FR-04, FR-05, FR-06, FR-07)

- **AC-19** Given I open the Subjects section, When it is visible, Then 8 courses are shown, each with a short description.
- **AC-20** Given I open the Projects section, When it is visible, Then FinTrack and the 3D models are described and the note about missing links and images is shown.
