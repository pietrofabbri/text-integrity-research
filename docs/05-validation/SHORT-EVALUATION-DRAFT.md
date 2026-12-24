# Short Evaluation: Does an Edited Text Keep Its Facts?

**Status:** DRAFT, not published. Whether and where to publish is the owner's decision.
**Version:** 0.1
**Document type:** Summary of results already recorded in this repository. It adds no new result.
**Date:** 2026-12-24
**Sources:** `TRIAL-GIT-HISTORY.md` §1 to §3, §24 and §25; `ACCEPTANCE-CRITERIA-OPTIONS.md` §5; the four capability documents of this area
**Italian plain-language version:** `VALUTAZIONE-BREVE-BOZZA-IT.md`

---

# 1. In Brief

When a text is rewritten, a figure or a date can change without anyone noticing. This tool compares an original with its edited version and reports such changes.

In one blind trial of 14 generated documents, it flagged all 11 documents in which a figure, a date, an amount or a word such as "at least" had been altered. It also raised a false alarm on 1 of the 3 documents without such an alteration. **The sample is small.** The results describe this series only. The tool is experimental and not validated.

# 2. What the Tool Checks

It runs locally, with no external service, and gives the same answer for the same texts.

| Part | What it compares | Tested blind? |
|---|---|---|
| Numbers | Figures, dates, times, amounts, units, codes, and words such as "about" or "at least" before a number | Yes, in an earlier version |
| Structure | Headings, lists, tables, quotes and the order of the content | Run, but the series put it to no real test |
| Negation and obligation | Listed words such as "not", "may", "must" | No |
| Amount of change | How many words changed. It gives a measure, not a verdict | Not applicable |

The checks answer `PASS`, `FAIL` or `partially measured`, and list what they did not measure. A `PASS` means that no listed change was found. It does not mean that the text is correct.

# 3. How It Was Tested

1. **The version was frozen first** (commit `83f4646`, numbers 0.10.1, structure 0.3.0).
2. **The texts were new to the tool.** Another language model wrote them from a prompt, each with an edited version and a list of the changes. The planned series had 15 cases. One was dropped because its edited text never arrived; another was cut at the end, and the missing ending was left out of the scoring.
3. **The answers came before the solutions.** The outcomes were recorded before the list of changes was received.
4. **The list was checked** against an automatic word-by-word comparison, then the outcomes were scored.

Five documents are in Italian, two in English, and one each in French, Spanish, German, Portuguese, Dutch, Polish and Russian.

# 4. Results

The unit is the document. Intervals are exact 95% intervals.

| Question | Count | Rate | 95% interval |
|---|---|---|---|
| Altered documents that were flagged | 11 of 11 | 100% | 71.5% to 100% |
| Documents without such alterations that were flagged by mistake | 1 of 3 | 33% | 0.8% to 90.6% |

**How to read this.** With 11 documents out of 11, the data are still compatible with a tool that misses more than one altered document in four. With only three controls, almost nothing is known about the rate of false alarms.

Single changes, as counts only, because changes in the same document are not independent:

| Kind of change | Listed | Handled correctly | Errors |
|---|---|---|---|
| Figures, dates, amounts | 24 | 24 | 0 |
| Words that bound a number, in seven languages | 8 | 7 | 1 missed: Dutch "at least" turned into "at most" |
| Changes of form only | 22 | 18 | 4 false alarms, all in one Italian document |

The four false alarms were a number written in words or in digits (three cases) and a time written `08:30` or `8.30`.

One structural `FAIL`, in the Russian document, came from the cut ending and is not counted. Twelve more changes were outside what the scored version was meant to check, and are reported without counting as errors: one name, nine changes of negation, obligation or meaning, and two bounding words in Polish and Russian.

**After the trial** the defects found were fixed. The 14 documents are therefore no longer a blind test, and **the current version (numbers 0.11.1) has no blind result yet**. A second series of 40 cases is planned on another frozen version. It has not been run.

**An earlier technical check** ran all parts except negation and obligation on 193 pairs of documents from this repository's history, with no crash. On 70 documents, a deleted heading was always reported and a swapped modal verb never caused a false alarm in numbers or structure. These easy cases show that the software runs, not how accurate it is.

# 5. What the Tool Does Not Do

- **It does not understand meaning.** Replacing "avoiding" with "causing" is not reported as a failure.
- **It does not check names, quotations or sources.** A changed surname passes.
- **It does not know what a number refers to.** If two people swap their figures, the check can pass.
- **It does not read every number.** Number words made of several parts are read only up to 99 and in five languages. Japanese and Chinese numerals, and expressions such as "last week", are not read.
- **It does not cover all 13 target languages equally.** Some word lists are missing, and none was checked by native speakers.
- **It does not say whether a text was written by AI**, and it does not look for watermarks.
- **It does not judge quality or truth.** If the original is wrong, the tool does not know.

# 6. Limits of This Evaluation

- 14 documents, all generated by a language model. Outside Italian there are one or two per language, so no rate per language can be given.
- The same agent wrote the code, ran the trial and scored it. The list of changes came from outside.
- No independent group has repeated the trial. The repository stores only fingerprints of the texts, so the exact run cannot be repeated from it alone.
- No pass mark was set in advance, so the results describe and do not certify (`DEC-075`).
