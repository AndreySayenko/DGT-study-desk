# Category AM course (mopeds and light quadricycles): design

Approved by the owner on 2026-12-24, in conversation. This writes down what was agreed.

## Intent

A third course on the site, **Category AM** (*permiso AM*: two- and three-wheeled mopeds and light quadricycles,
from age 15), built like the Category B course: 13 topics of study notes, figures, printable PDFs and tests. The text
is checked against current DGT material and Spanish law (December 2026). The tests should feel like the real AM theory
exam, and some questions show a picture, as the real exam does.

## Goals

- A new category "AM · Mopeds" on the main screen, with 13 topics, in the same order and layout as B and A1/A2.
- Each topic: study notes written for a moped / light-quadricycle rider, original SVG figures, a glossary, sources,
  a PDF self-test, and a question bank of about 60–90 questions, three options each, in DGT exam wording.
- **The AM exam simulation follows the real AM exam: 20 questions, pass with 2 mistakes or fewer.** B and A1/A2
  keep 30 questions / 3 mistakes.
- **Questions with pictures:** roughly one question in five shows an original drawing (a sign, a road situation
  seen from above with "your moped" marked, a warning light, the rider's gear). The picture shows in the test,
  in "My mistakes", on the result screen and in the PDF self-test.
- **Languages:** English and Spanish first, for all 13 topics. Ukrainian is added afterwards, as a later step
  (the site already shows an "English and Spanish only" note for untranslated topics).
- Access works as for the other categories: Topic 1 (`am-01`) open to everyone, the rest needs a sign-in; with
  payments on, AM can have its own price.

## Non-goals

- No pictures added to existing B or A1/A2 questions (the feature becomes available to them, nothing more).
- No Ukrainian in this phase.
- No new exam types (e.g. a cross-topic AM exam). Each topic has its own simulation, as now.
- No turning payments on; they stay off by default.

## Anti-goals

- Copying real DGT questions or questions from commercial test banks. Every question is original, written in the
  DGT's style and format.
- Stating a rule that has not been checked against the law in force. Where a common course or test bank says
  something the law no longer says, the page says so, as the existing topics do.
- Pictures that need the text to be understood the other way round (a picture must add information the
  question relies on, or show the situation the question describes, not decorate it).

## Constraints

- Generated-site architecture stays: content in `tools/topics/<pkg>/` (`__init__.py`, `content.py`, `diagrams.py`,
  `bank.py`), built by `npm run build`; PDFs by `tools/build_pdf.py` (needs Chrome). No new packages.
- In every question the first option is the correct one; ids unique per topic, never starting with `ai`.
- Category ids in `server/billing.js` are single letters today (`CATEGORY = /^[a-z]$/`); AM needs that widened.
- `js/app.js` hard-codes `EXAM_N = 30, EXAM_MAX_ERR = 3` and the texts "30 questions" / "3 mistakes or fewer".
- Figures have fixed colours on a light "paper" background in both themes (`tools/svgkit.py`).
- Stripe code must not be removed (payments are paused, not dropped).

## Approaches considered

1. **AM as a full category reusing A1/A2 where rules are identical (chosen).** New `am-01…am-13` packages. Where a
   rule is the same for every two-wheeler (signs, first aid, documents for all drivers), the AM content builds on the
   A1/A2 or B package the way `a08` builds on `b08`, so a correction reaches every page. Moped-specific parts are
   written fresh. Keeps one source of truth and the effort proportional.
2. **AM as fully standalone copies of A1/A2 text, edited.** Simpler per topic, but duplicates hundreds of texts
   that would drift apart on the next law change.
3. **AM as a section inside A1/A2.** Least work, but the AM exam has a different format and audience (age 15+),
   and progress, access and pricing are per category.

## Decisions (the how)

### Category and ids

- Category id `am`, tag "AM", name "Category AM" / "Permiso AM", sub "Mopeds" / "Ciclomotores".
- Topic ids `am-01` … `am-13`, packages `tools/topics/am01` … `am13`, pages `topics/am-01.html`,
  scripts `js/topics/am-01.js`, PDFs `pdf/DGT_AM_Topic<N>_<Name>_<EN|ES>_v1.pdf`.
- Topic titles: same as A1/A2 (12 "Riding techniques", 13 "Maintenance and accessories").
- `catalog.py` gets a per-category exam setting: `exam=dict(n=20, max_err=2)` for AM; categories without it use
  30 / 3.

### Exam format per category

- `build_site.py` writes the category's exam setting into `window.DGT_DATA.exam = {n, maxErr}`.
- `js/app.js` reads it (default 30 / 3) and builds the button label and the note from it in all three UI languages.
- The Claude prompt in `app.js` names the category from the catalog name instead of checking for `'a'`.

### Questions with pictures

- `bank.py` `Q(...)` takes an optional `fig=` (a figure function `fn(lang) -> svg`, same as study figures).
- `build_site.py` renders it per language into the question's JSON as `img: {en: "<svg…>", es: "<svg…>"}`.
  For a later Ukrainian view, `i18n.View` translates it with the same `Translator.figure` as study figures
  (wired now so that adding `uk.py` later needs no builder change).
- `js/app.js` shows `img` above the question text in the run view, and small in "My mistakes" and the results list.
- `css/styles.css`: a `.qfig` style (paper background, max width ~460 px, no forced 600 px minimum).
- `build_pdf.py` `render_quiz` draws the picture above a self-test question when the quiz entry carries one
  (an optional fifth tuple element).
- Question drawings are small (about 360×220 viewBox), built with `svgkit.py`; sign drawings reuse
  `tools/topics/b08/signs.py`.

### Access and payments

- `server/static.js` already accepts multi-letter categories and keeps Topic 1 free.
- `server/billing.js`: widen `CATEGORY` to `^[a-z]{1,2}$`. `server/config.js`: `STRIPE_PRICE_AM` → `prices.am`.
  `.env.example`, `deploy-server.yml` and the README list the new setting. Tests cover `am` paths and prices.
- `deploy-pages.yml` already copies every `*-01` page, so `am-01` reaches the demo with no change.

### Content

- Order and coverage: the 13 topics of the B/A1/A2 courses, filled with the DGT's AM syllabus (*Fichas de
  seguimiento de la enseñanza, Permiso AM*, DGT 2023): specific rules, signs, riding techniques, crashes and
  first aid, road safety, environment, protective gear, vehicle equipment (mopeds and light quadricycles),
  risk factors.
- Sources: Ley sobre Tráfico (RDL 6/2015), Reglamento General de Circulación (RD 1428/2003, with RD 518/2026),
  Reglamento General de Conductores (RD 818/2009), Reglamento General de Vehículos (RD 2822/1998), DGT pages,
  each checked as of December 2026. Each page lists its sources and flags rules taking effect in 2027.
- Questions: three options, DGT phrasing; about 20 % with a picture; each topic's PDF self-test includes some.
- Build order: infrastructure (exam setting, question pictures, category, server) + Topic 1, then Topics 2–13.
  README updated as topics land.

## Left to the builder

- The exact section list and question count of each topic, within the scope above.
- Which A1/A2 or B texts and figures each AM topic reuses, and which it rewrites.
- The drawings themselves.
- Wording of the new UI strings.
