# 06. Test plan and execution record

19 tests are planned (the course requires at least 12). Run them on the **deployed**
site https://nigara.freedev.app (and locally for T-17). Write the real result and keep
evidence (screenshot with the address bar visible). Do not fill in results you did not observe.

Tester: ______________  Date: ______________  Browser / device: ______________

| Test | Type | Steps | Expected result | Covers | Result | Evidence / notes |
|---|---|---|---|---|---|---|
| T-01 | Content, desktop | Open the URL at 1280 px width | Name, role line, introduction, KZ/RU/EN selector visible | AC-01 | | |
| T-02 | Navigation | Click "Get in touch" | Page scrolls to Contact | AC-02 | | |
| T-03 | Content | Open Education | KBTU/SITE/Information Systems/3rd year and Gymnasium No. 132 shown; exams without scores or dates | AC-03, AC-04 | | |
| T-04 | Language | Click KZ; read the whole page; inspect `<html lang>` and tab title | All text Kazakh, `lang="kk"`, Kazakh title; letters ә ғ қ ң ө ұ ү һ і render | AC-05, AC-07 | | |
| T-05 | Language | Click RU, then EN; read the whole page | Russian, then English; `lang` and title change; no visible keys or mixed languages | AC-06, AC-07 | | |
| T-06 | Persistence | Select RU; reload; close and reopen the tab | Site opens in Russian | AC-08 | | |
| T-07 | Error handling | Block site data or use a private window that blocks storage; open the site and switch languages | Opens in English; switching still works; no crash | AC-09 | | |
| T-08 | Mobile navigation | At 360 px: tap menu button, tap a link, reopen, press Esc (or use device emulator) | Menu opens (`aria-expanded=true`), closes on link tap and on Esc, focus returns to the button | AC-10, AC-11, AC-12 | | |
| T-09 | Links | Click GitHub and e-mail buttons; inspect `rel` | GitHub opens in new tab with `noopener noreferrer`; mail client opens with the address; all anchors work | AC-13, AC-14 | | |
| T-10 | Privacy review | Read every section in all three languages and the page source | No phone, address, grades, scores, documents or other private data | AC-04, AC-15 | | |
| T-11 | Accessibility (manual) | Keyboard only: Tab from the page top, Enter on skip link, Tab through all controls | Skip link appears and works; focus always visible; logical order | AC-16, AC-17, AC-12 | | |
| T-12 | Accessibility | Turn on "Reduce motion" in the system; reload and navigate | No smooth scrolling or transitions | AC-18 | | |
| T-13 | Content | Open Subjects, Projects, Hobbies, Plans | 8 subjects with descriptions; FinTrack and 3D models; hobbies and plans shown | AC-19, AC-20 | | |
| T-14 | Responsive | Check 360, 768 and 1280 px | No horizontal scrolling; text not cut; menu collapses below 900 px | NFR-01 | | |
| T-15 | Browser compatibility | Open in Chrome, Firefox, Safari, Edge (as many as available) | Same layout and working language switch | NFR-08 | | |
| T-16 | Deployed site | Open the `https://` URL; check padlock, DevTools Network (no failed or third-party requests) | HTTPS works; no broken assets; no mixed content; Cyrillic and Kazakh render correctly | AC-01, NFR-05, NFR-09 | | |
| T-17 | Automated | Run `python3 tools/check_i18n.py`; run Lighthouse (Chrome DevTools); run the W3C HTML validator | Script reports identical keys in kk/ru/en and no missing keys; record Lighthouse Accessibility / Performance scores; list validator errors | AC-07, NFR-03, NFR-06, NFR-07 | | |
| T-18 | Error handling | Disable JavaScript and open the site | English fallback text is visible; content readable; language buttons do nothing (known limitation) | DD-01 | | |
| T-19 | Manual user test | Ask one other person to open the site on their device and find: the university, a hobby, the GitHub link, and to switch to Kazakh. Note time and confusion | Task completed without help; record comments | US-01…US-08 | | |

## Notes for the report

- Put the corrected defects (with before/after evidence) into the defect log in `05_traceability.md`.
- Write down hosting limitations you observed (DNS delay, ads on the free hosting panel, downtime notices).
