# Category AM in Ukrainian Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Translate the 13 AM topics into Ukrainian: pages, questions with their pictures, section recaps, glossary and PDFs. The work reuses the existing A1/A2 and B Ukrainian text. Then review the whole AM course three times and push the result to pull request #5.

**Architecture:** One `uk.py` per AM package, in the same `Book` format as `a<NN>/uk.py`. Each is based on the A1/A2 book with the same number (`UK.use(A<NN>)`), so text the topics share is found there. The build (`tools/build_site.py`, `tools/build_pdf.py`, `tools/i18n.py`) needs no change: a package that has a `uk.py` gets a Ukrainian page and a Ukrainian PDF.

**Tech Stack:** Python 3 (no packages) for the build. Headless Chrome through the scratchpad CDP helper (`cdp.mjs`, Node 24) for the page checks. Swift PDFKit (`pdfr/render.swift`) to render PDF pages.

**Spec:** `docs/superpowers/specs/2026-12-24-am-ukrainian-design.md`

## Global Constraints

- **Branch:** `features/am-course`, the branch of pull request #5. The user asked for everything to go into that pull request. Topic files are `tools/topics/am<NN>/uk.py`, `NN` = 01…13.
- **Header of every file:** `from i18n import Book`, `from ..a<NN>.uk import UK as A<NN>`, `UK = Book()`, `X, TAG, Q = UK.X, UK.TAG, UK.Q`, `UK.use(A<NN>)`.
- **Coverage:** `Q(id, q, [correct, wrong, wrong], why)` for every question in `bank.py`, with options in bank order. `TAG(tag, name, [4 recaps], trap)` for every tag. `UK.meta(title, eyebrow, lead, footer, quiz_sub)`.
- **Terms:** Spanish exam terms stay in Spanish and in italics, as in the English text. Use the terms already in the B and A1/A2 `uk.py` files: мопед, легкий квадрицикл, and the same names for signs, documents and offences.
- **English and Spanish:** during Tasks 1–14, their text, facts and figures stay as they are. A mistake found in them goes in the ledger as a finding (`Finding: am-NN <id or text> — <what is wrong>`), and Task 16 fixes it. Editing an English text changes its key, so the fix also updates the Ukrainian entry.
- **Numbers:** Ukrainian format (1,5; 3 500; км/год), as `i18n.UNITS` produces.
- **PDFs:** `build_pdf.py v1 am-NN` also rewrites the EN and ES PDFs, changing only their embedded date. Restore those two with `git checkout -- pdf/DGT_AM_Topic<N>_*_EN_v1.pdf pdf/DGT_AM_Topic<N>_*_ES_v1.pdf`, and commit only the `_UK_v1.pdf`.
- **Node:** run tests with Node v24.13.0 on PATH: `export PATH="$HOME/.nvm/versions/node/v24.13.0/bin:$PATH"`.
- **Hand edits:** generated files (`topics/*.html`, `js/topics/*.js`, `js/catalog.js`, `pdf/*`) are never edited by hand.

## Review Focus

1. A Ukrainian label in a question picture or a study figure is wider than its drawing, on a 360 px phone or in the PDF. → Task 1 page check measures every `<text>` box against the SVG's viewBox.
2. A text that reads the same in English and Spanish (a table cell "No", "Stop", a figure label) stays Latin on the Ukrainian page. `i18n.py check` never reports these. → Task 1 `uk_scan.py`.
3. A Spanish glossary term that AM shares with B or A1/A2 gets a different Ukrainian there. → `uk_scan.py` compares the glossaries.
4. While AM is partly translated, the main screen in Ukrainian should mark AM as not fully translated. Translated topics open in Ukrainian; the others show the "not translated yet" note. → Task 1 page check opens `index.html#am` and an untranslated AM topic in Ukrainian. Task 14 checks the mark is gone.
5. During a run in Ukrainian, switching to English should switch the question picture's labels too. → Task 1 page check switches language with a picture question on screen.

---

### Task 1: Check scripts and AM Topic 1 in Ukrainian (pilot)

**Files:**
- Create (scratchpad, `/private/tmp/claude-501/s/543920181256/scratchpad/check/`): `uk_scan.py`, `t5_uk.mjs`
- Create: `tools/topics/am01/uk.py`
- Modify: `tools/catalog.py`:
  - AM `name=T("Category AM", "Permiso AM", "Категорія AM")`
  - `sub=T("Mopeds", "Ciclomotores", "Мопеди")`
  - title 1 with its Ukrainian `"Визначення та загальні поняття"`
- Generated: `topics/am-01.html`, `js/topics/am-01.js`, `js/catalog.js`, `pdf/DGT_AM_Topic1_Definitions_UK_v1.pdf`

**Interfaces:**
- Produces:
  - `python3 uk_scan.py am-NN`. It prints each Latin-only text from the `lang-uk` article. Before scanning it drops `<i>…</i>`, `<svg>…</svg>` and the sources list, and it also scans each `img.uk` SVG `<text>` and the `uk` fields of the bank in `js/topics/am-NN.js`. It also prints every AM glossary term whose Ukrainian differs from the same Spanish term in any B or A1/A2 glossary. The last line is `SCAN <n> hits`.
  - `node t5_uk.mjs am-NN`: it prints `PASS`/`FAIL` lines and then `ALL PASSED`.

- [ ] **Step 1: Write the check scripts.** `t5_uk.mjs am-NN` asserts that:
  - `DGT_DATA.langs` is `["en","es","uk"]`
  - after `#lang-select` is set to `uk`:
    - the visible article is `lang-uk`
    - the exam button matches `/20 питань/`
  - every `<text>` of every picture (question pictures from `DGT_DATA.bank[].img.uk`, inserted into a hidden div, plus the study figures in the `lang-uk` article) has a `getBBox()` inside its SVG's viewBox, with 2 units of slack
  - in an exam run, the first picture question's SVG text has Cyrillic; after switching to `en` it has none; switching back gives Cyrillic again.

  For am-01 only, it also asserts in Ukrainian that:
  - on `index.html#am`, the AM category shows the "not all translated" mark (the `translated()` branch in `js/home.js`)
  - `topics/am-02.html` shows the `NOT_HERE` note.
- [ ] **Step 2: Run them before the translation.** Run `node t5_uk.mjs am-01`. Expected: FAIL on `langs` (`["en","es"]`).
- [ ] **Step 3:** List what to translate: `python3 tools/i18n.py todo am-01 > <workspace>/todo-am-01.txt`, then read it.
- [ ] **Step 4:** Write `am01/uk.py` per Global Constraints: meta, tags, questions, `X` texts, figure labels. Use per-figure keys (`X("fig_name:Label", …)`) where a label must be shorter. Add the `catalog.py` entries listed above.
- [ ] **Step 5:** Run `python3 tools/i18n.py check am-01`. Expected: `am-01: 0 missing, … 0 unknown question ids, 0 unknown tags`.
- [ ] **Step 6:** Run `npm run build`. Expected: exit 0, `am-01 … English, Español, Українська`, and no "not translated" warning for am-01.
- [ ] **Step 7:** Run `python3 uk_scan.py am-01`. Fix each hit, or allow it if it is a Spanish term in italics, a sign code, a unit or a proper name. Ledger every allowed kind once. Expected after fixes: every hit that remains is allowed.
- [ ] **Step 8:** Run `node t5_uk.mjs am-01` and `node t4_am01.mjs am-01`. Expected: `ALL PASSED` for both. `t4` still asserts `["en","es"]`, so first change that line to accept `uk` too.
- [ ] **Step 9:** Run `python3 tools/build_pdf.py v1 am-01`, restore the EN and ES PDFs, and get the UK page count with `mdls -name kMDItemNumberOfPages -raw`. Expected: within 2 pages of the EN one. Render the pages with figures and the self-test page (`swift render.swift …`) and look at them: no overflow, no Latin labels.
- [ ] **Step 10:** Run `npm test`. Expected: 64/64.
- [ ] **Step 11:** Commit `AM Topic 1: Ukrainian`, with `uk.py`, `catalog.py`, the generated page, data, catalog and UK PDF.

### Tasks 2–13: AM Topics 2–13 in Ukrainian

One task per topic, Task N = Topic N, in order. Each follows Task 1 Steps 2–11 for `am-NN`:
- the check runs first and fails on `langs`
- `todo`, `uk.py`, `check`, build, `uk_scan`, `t5_uk` and `t4`, PDF, `npm test`
- commit `AM Topic N: Ukrainian`.

Each task also adds topic N's Ukrainian title to `catalog.py`, the same as B or A1/A2 Topic N's title unless AM's English title differs.

| Task | Topic | Base | Note |
|---|---|---|---|
| 2 | 2 Use of the road | A02 | |
| 3 | 3 Speed | A03 | |
| 4 | 4 Priority | A04 | |
| 5 | 5 Manoeuvres | A05 | |
| 6 | 6 Carrying people and goods | A06 | Title differs from B6 |
| 7 | 7 Lights | A07 | |
| 8 | 8 Signs and signals | A08 (uses B08) | Vehicle signs, section 10 |
| 9 | 9 Documentation | A09 | |
| 10 | 10 Accidents and their factors | A10 | |
| 11 | 11 First aid | A11 | |
| 12 | 12 Riding techniques | A12 | |
| 13 | 13 Maintenance and accessories | A13 | |

A topic may add one extra base book, after its A book, when `todo` shows texts copied from a topic with a different number. Ledger each such case.

### Task 14: README and final pass

**Files:**
- Modify: `README.md`:
  - the intro bullets lose "category AM in English and Spanish for now"
  - the PDFs bullet
  - the Layout row's "AM topics have none yet"
  - the Ukrainian section: all 39 topics are in Ukrainian
- Modify: the `tools/catalog.py` AM comment ("English and Spanish for now…" → AM is in all three languages).

- [ ] **Step 1:** Run `python3 tools/i18n.py check`. Expected: every one of the 39 topics shows `0 missing`, and the exit status is 0.
- [ ] **Step 2:** In Ukrainian, check that `index.html#am` no longer shows the "not all translated" mark. This is the `t5_uk.mjs` am-01 branch with the expectation reversed: once all 13 have `uk`, the script expects no mark.
- [ ] **Step 3:** Run `npm run build` and `npm test` (64/64). Run `uk_scan.py` over `am-01` to `am-13` and confirm every hit that remains is allowed.
- [ ] **Step 4:** Commit `README: Category AM in Ukrainian`.

### Tasks 15–17: Review the whole AM course three times (user's request)

Each pass covers all 13 AM topics in English, Spanish and Ukrainian. Each error found is fixed. A text fix changes the key, so the `uk.py` entry is updated too. After a pass's fixes, the build, `i18n.py check` and `npm test` pass again. Each pass ends with a commit, `AM review pass <n>: <what was fixed>`, unless it found nothing. Every error found and every decision not to change something goes in the ledger as `Final-pass <n>: fixed …` or `Ruling: …`.

**Task 15, pass 1 (automated).**
- [ ] **Step 1:** Write `am_audit.py` in the scratchpad check directory. Its RED run is a planted error in a copy of one bank (a number changed in the uk text of one question), and the script must report it. For every AM question it reports:
  - an empty `en`, `es` or `uk` field
  - options that are not 3, or that repeat within a language
  - numbers that differ between languages, after making formats the same (1.5 = 1,5; 3,500 = 3 500)
  - English function words (`the`, `and`, `with`, `of`, `you`) in `es`
  - Spanish function words (`el`, `los`, `con`, `del`, `que`) in `en` outside `<i>`
  - no Cyrillic in `uk`
  - a tag missing from `TAGS`
  - a picture used by no question, or a `QUIZ_IDS` id not in the bank.

  It applies the same number and language checks to each study text, comparing en, es and uk.
- [ ] **Step 2:** Run it over all 13 topics, together with:
  - `t4_am01.mjs` and `t5_uk.mjs` for each topic
  - `uk_scan.py` for each topic
  - the EN, ES and UK PDF page counts for each topic (within 2 of each other)
  - `i18n.py check`
  - `npm run build` and `npm test`.

  Fix or rule on every hit.

**Task 16, pass 2 (content).**
- [ ] **Step 1:** For each topic, write the questions (en | es | uk side by side, correct option marked, tag, picture name) and the study text to `<workspace>/read-am-NN.txt`. Read all of it. For each question, check that:
  - the marked answer is correct according to the topic's text and sources
  - each wrong option is clearly wrong
  - the explanation supports the answer
  - the picture matches the question
  - the three languages say the same thing.
- [ ] **Step 2:** Make a table of the key numbers in `<workspace>/facts.md` (ages, speeds, distances, alcohol limits, points, fines, vehicle limits). Grep each one across all AM `content.py`, `bank.py` and `uk.py` files and settle any contradiction.
- [ ] **Step 3:** Fix every error, including the `Finding:` lines from Tasks 1–14.

**Task 17, pass 3 (rendered).**
- [ ] **Step 1:** Rebuild everything: `npm run build`, and `build_pdf.py v1 am-NN` for each topic whose files changed in pass 1 or 2. Run all of pass 1's checks again: they must come out clean.
- [ ] **Step 2:** Render every AM PDF in EN, ES and UK as contact sheets (several pages per image) and look at each one. Look at any page that raises a doubt at full size.
- [ ] **Step 3:** Screenshot each AM topic page in Ukrainian at 360 px width: the top, a picture question in a run, and the result list. Look at each one.

### Task 18: Push to pull request #5

- [ ] **Step 1:** Run `npm test` (64/64), check that `git status` is clean, then `git push origin features/am-course`.
- [ ] **Step 2:** Update pull request #5 with `gh pr edit 5 --title … --body-file …`: Ukrainian is included, the three review passes and what they fixed, and the deferred items, both the earlier ones and the new ones.
