# Category AM in Ukrainian: design

Date: 2026-12-24. Branch `features/am-course`, the branch of pull request #5 (not merged yet). The user asked for the Ukrainian work and the review to go into that same pull request.

## Intent

Ukrainian speakers can study for AM the same way they can for B and A1/A2, and the main screen stops marking AM as English and Spanish only. The user asked for this as the phase that follows the English and Spanish AM course.

## Goals

- Each of `tools/topics/am01` to `am13` gets a `uk.py` holding:
  - titles and intro
  - every question, with its three options and its explanation (975 in all)
  - every section recap and typical confusion
  - study text, tables, boxes and captions
  - labels and titles of the study figures and the question pictures
  - the glossary
- `tools/catalog.py` gets the Ukrainian name of AM ("Категорія AM", "Мопеди") and the 13 topic titles.
- The build produces Ukrainian PDFs `DGT_AM_Topic<N>_…_UK_v1.pdf`.
- The README describes AM as available in Ukrainian.

## Non-goals

- While translating, AM's English and Spanish content, facts, figures and questions stay as they are. A mistake found in them goes in the ledger, and the review passes below fix it.
- No new translation of B or A1/A2 text, and no new tooling in the repo.

## Review of the whole course (user's request)

Once Ukrainian is done, the user asked for the whole AM course to be checked three times for errors. Each pass covers all 13 topics in English, Spanish and Ukrainian and looks for a different kind of error. Errors are fixed, and the next pass also re-checks the fixes.

1. **Automated pass.** Every check runs on every topic:
   - the build
   - `i18n.py check`
   - the page checks in all languages
   - the Latin-text scan
   - PDF page counts
   - `npm test`

   An audit script then compares each question and study text across the three languages: the same numbers, three options that differ from each other, no empty field, no English words in the Spanish, no Latin-only text in the Ukrainian.
2. **Content pass.** Every question, option and explanation is read in all three languages, and so is the study text:
   - the marked answer is correct according to the topic's text and sources
   - each wrong option is clearly wrong
   - the explanation supports the answer
   - each picture matches its question
   - the three languages say the same thing.

   A table of the key numbers (ages, speeds, alcohol limits, points, fines) is checked across all topics, so that no two topics contradict each other.
3. **Rendered pass.** After the fixes:
   - everything is rebuilt and the automated pass runs again
   - every AM PDF page in every language is looked at on contact sheets, and the pages that raise a doubt at full size
   - every topic page is looked at in Ukrainian at phone width.

At the end, the branch is pushed to pull request #5 and the pull request's description is updated: Ukrainian, the review passes and what they fixed.

## Anti-goals

- English or Spanish words left on a Ukrainian page or in a Ukrainian picture. `i18n.py check` can't catch these: it skips any text that reads the same in English and Spanish.
- Two Ukrainian terms for the same thing in AM and in B or A1/A2.
- Ukrainian labels that overflow their drawing. Ukrainian runs longer than English.

## Constraints

- The English text is the source. An entry's key is the SHA-1 of the English text (`i18n.key`).
- Spanish exam terms stay in Spanish and in italics, as in the English text.
- Terms follow the existing `uk.py` files: мопед for *ciclomotor*, легкий квадрицикл for *cuadriciclo ligero*, and the same Ukrainian names for every sign, document and offence.
- Rules and numbers are the ones the English states. The translation adds no facts.

## Approaches

1. **Chosen: build each AM topic on the A1/A2 topic with the same number** (`UK.use(A<NN>)`, which in turn uses B). A text the topics share keeps the Ukrainian it already has, and a fix to it reaches every page. This covers about 2,650 of 4,700 study texts. All 975 questions still need translating.
2. **Translate AM on its own.** Rejected: it doubles the work, and two translations of the same English drift apart.
3. **Use all 26 B and A1/A2 books as bases.** Rejected: it adds only about 120 texts, and the order of the lookup becomes unclear. Where one AM topic borrowed text from a topic with a different number, that one book may be added as an extra base.

## Design

- `am<NN>/uk.py` starts like `a<NN>/uk.py`: `from ..a<NN>.uk import UK as A<NN>`, then `UK.use(A<NN>)`. After that come `UK.meta(...)`, `TAG(...)` for each tag in `bank.py`, `Q(...)` for each question in bank order, and `X(key, …)` for the study texts that are left.
- Where a general translation is too long for one drawing, a picture label gets its own entry for that figure: `X("figure_name:English label", …)`.
- `catalog.py`: the AM category's Ukrainian name and subtitle come with Topic 1. Each topic's Ukrainian title comes with that topic. Until every topic is translated, the main screen keeps marking AM as not fully translated (`translated()` in `js/home.js`).
- One commit per topic, `AM Topic N: Ukrainian`, from Topic 1 to 13. Then a README commit.

## Checks for each topic

- `python3 tools/i18n.py check am-NN` reports 0 missing, 0 unknown question ids and 0 unknown tags.
- `npm run build` prints no "not translated" warning for the topic.
- A scan of the built `lang-uk` article, and of every Ukrainian picture in the page data, lists each text with Latin words and no Cyrillic. Each hit is either fixed or allowed: a Spanish term in italics, a sign code, a unit, a source title.
- The page check in Ukrainian passes:
  - `langs` includes `uk`
  - the exam button says 20 questions in Ukrainian
  - a picture question shows Cyrillic labels.
- `python3 tools/build_pdf.py v1 am-NN` builds the Ukrainian PDF. Its page count is within 2 of the English one. The pages with figures and the self-test page are checked by eye for overflowing labels.
- `npm test` passes.

## Left to the builder

The wording, the shorter labels that fit a figure, the order of entries within a `uk.py`, and any extra base a topic needs (approach 3).
