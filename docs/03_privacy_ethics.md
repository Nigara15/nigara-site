# 03. Content, privacy and ethics

## 1. Content inventory (all three languages)

All visible text exists in Kazakh (kk), Russian (ru) and English (en) in `js/i18n.js`.
The author is the owner and source of all text. Translations were drafted with AI
assistance and must be reviewed by the author.

| Item | Section | Languages | Source | Owner |
|---|---|---|---|---|
| Name, role line, introduction | Home | kk / ru / en | Author | Author |
| KBTU, SITE, Information Systems, 3rd year | Education | kk / ru / en | Author | Author |
| Gymnasium No. 132, general secondary education | Education | kk / ru / en | Author | Author |
| IELTS and UNT (names only) | Education | kk / ru / en | Author | Author |
| 8 course names and descriptions | Subjects | kk / ru / en | Author (course titles), AI-drafted descriptions | Author |
| FinTrack description | Projects | kk / ru / en | Author | Author (group project) |
| 3D models description | Projects | kk / ru / en | Author | Author |
| Pilates, aerostretching | Hobbies | kk / ru / en | Author | Author |
| Future plans | Plans | kk / ru / en | Author | Author |
| GitHub link, e-mail address | Contact | — | Author | Author |
| Privacy statement | Footer | kk / ru / en | Author / AI-drafted | Author |
| Favicon and "NK" monogram | Header, Hero, Footer | — | Inline SVG / CSS made for this site | Author |
| Photographs, certificates, third-party icons, fonts, images | — | — | **None used** | — |

## 2. Classification of personal details

| Detail | Class | Reason |
|---|---|---|
| Full name | Public | Needed for a personal website |
| University, school, major, year | Public | Required by the assignment; not sensitive |
| Exam names (IELTS, UNT) | Public | Names only |
| Exam scores, dates, certificates | **Omitted** | Assignment forbids grades and documents |
| Grades / GPA | **Omitted** | Forbidden |
| Phone number | **Omitted** | Forbidden |
| Home address | **Omitted** | Forbidden |
| ID numbers, documents | **Omitted** | Forbidden |
| E-mail address | Public (author's choice) | Contact method; spam risk accepted |
| GitHub profile | Public | Professional link |
| Photographs of the author | Not published | Not needed |
| Names or photos of teammates (FinTrack) | **Omitted** | No permission requested; ask first if ever added |
| Other private photos or content | Private / omitted | Would require an authenticated area; not implemented |

## 3. Privacy and ethical risk assessment

| ID | Risk | Likelihood | Impact | Mitigation | Status |
|---|---|---|---|---|---|
| R-01 | **Oversharing** of private data | Low | High | Classification above; review all three languages before release; no phone, address, grades, documents | Mitigated |
| R-02 | **Copyright** of images, icons, fonts, code | Low | Medium | No third-party images, fonts or libraries; inline SVG favicon; list any future reuse with its licence | Mitigated |
| R-03 | **False claims** (invented achievements, exaggerated project descriptions) | Medium | High | Only author-supplied facts; AI output checked line by line; achievements section stays out until truthful content exists | Open until final review |
| R-04 | **Bias or errors in AI-generated text and translations** (wrong Kazakh/Russian terms, stereotyping) | Medium | Medium | Author reviews every translation; consistent terminology; flagged uncertain wording | Open until final review |
| R-05 | **Account security** (InfinityFree, GitHub, Bolt.new, e-mail) | Medium | High | Unique strong passwords; two-factor authentication where available; no passwords or tokens in the repository or in submissions; no FTP details in documents | Open |
| R-06 | **Spam / scraping of the published e-mail** | Medium | Low | Accept the risk or replace it by the GitHub link only; the site is marked `noindex` | Accepted |
| R-07 | **Unclear wording of the 3D-model project** (a "weapon" model may be misunderstood) | Low | Low | Describe it factually as coursework; add context if the teacher asks | Accepted |
| R-08 | **Tracking of visitors** | Low | Medium | No analytics, no cookies, no third-party requests; only a language preference in `localStorage` | Mitigated |

## 4. Contact method

The site publishes only a GitHub profile link and one e-mail address. No phone,
address or contact form is used (a form would require server-side validation and
spam protection that are out of scope).

## 5. Ethical use of AI

- AI tools used: Bolt.new and Claude. Prompts, outputs, problems and corrections are recorded in `03_AI_Evidence.pdf`.
- The author verified generated claims and is responsible for the submitted code and content.
