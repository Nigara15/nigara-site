# 05. Requirements traceability

Fill the "Result" and "Evidence" columns after running the tests in `06_test_plan.md`.
Result values: Pass / Fail / Fixed (fail, corrected, passed on retest) / Not run.
Evidence = screenshot file name, console output, or tool report.

## 1. Acceptance criteria → tests

| AC | Criterion (short) | Requirement | Test(s) | Result | Evidence |
|---|---|---|---|---|---|
| AC-01 | Home shows name, role, intro, selector | FR-01 | T-01, T-16 | Not run | |
| AC-02 | "Get in touch" scrolls to Contact | FR-01, FR-11 | T-02 | Not run | |
| AC-03 | Education shows KBTU and Gymnasium 132 | FR-02 | T-03 | Not run | |
| AC-04 | Exams without scores or dates | FR-03, NFR-04 | T-03, T-10 | Not run | |
| AC-05 | KZ switches text, lang, title, meta | FR-09, FR-12 | T-04 | Not run | |
| AC-06 | RU and EN switch the same way | FR-09, FR-12 | T-05 | Not run | |
| AC-07 | No untranslated text or visible keys | FR-09, NFR-07 | T-04, T-05, T-17 | Not run | |
| AC-08 | Language persists after reload | FR-10 | T-06 | Not run | |
| AC-09 | Works if localStorage is blocked | FR-10, NFR-08 | T-07 | Not run | |
| AC-10 | Mobile menu opens, aria-expanded true | FR-11, NFR-01 | T-08 | Not run | |
| AC-11 | Menu closes on link tap | FR-11 | T-08 | Not run | |
| AC-12 | Esc closes menu, focus returns | FR-11, NFR-03 | T-08, T-11 | Not run | |
| AC-13 | GitHub link: new tab, rel attributes | FR-08, NFR-05 | T-09 | Not run | |
| AC-14 | E-mail link opens mail client | FR-08 | T-09 | Not run | |
| AC-15 | No phone, address, grades, documents | NFR-04 | T-10 | Not run | |
| AC-16 | Skip link works with keyboard | NFR-03 | T-11 | Not run | |
| AC-17 | Visible focus on every control | NFR-03 | T-11 | Not run | |
| AC-18 | Reduced motion respected | NFR-03 | T-12 | Not run | |
| AC-19 | 8 subjects with descriptions | FR-04 | T-13 | Not run | |
| AC-20 | FinTrack and 3D models shown | FR-05 | T-13 | Not run | |

## 2. Requirements → coverage check

| Requirement | Covered by | Tests |
|---|---|---|
| FR-01 | AC-01, AC-02 | T-01, T-02 |
| FR-02 | AC-03 | T-03 |
| FR-03 | AC-04 | T-03, T-10 |
| FR-04 | AC-19 | T-13 |
| FR-05 | AC-20 | T-13 |
| FR-06 | AC-19 (section visible) | T-13, T-19 |
| FR-07 | — (content check) | T-13, T-19 |
| FR-08 | AC-13, AC-14 | T-09 |
| FR-09 | AC-05, AC-06, AC-07 | T-04, T-05 |
| FR-10 | AC-08, AC-09 | T-06, T-07 |
| FR-11 | AC-02, AC-10, AC-11, AC-12 | T-02, T-08 |
| FR-12 | AC-05, AC-06 | T-04, T-05 |
| FR-13 | Open (no content yet) | — |
| NFR-01 | AC-10 | T-08, T-14 |
| NFR-02 | AC-05 (selector in sticky header) | T-04, T-19 |
| NFR-03 | AC-12, AC-16, AC-17, AC-18 | T-11, T-12, T-17 |
| NFR-04 | AC-04, AC-15 | T-10 |
| NFR-05 | AC-13 | T-09, T-16 |
| NFR-06 | — | T-17 |
| NFR-07 | AC-07 | T-17 |
| NFR-08 | AC-09 | T-07, T-15 |
| NFR-09 | — | T-16 |

## 3. Defect log

| ID | Found in test | Description | Severity | Correction | Retest result |
|---|---|---|---|---|---|
| D-01 | | | | | |
| D-02 | | | | | |
