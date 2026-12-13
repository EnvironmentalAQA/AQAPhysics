# AQA A-level Physics (7408) revision site

Built the same way as the AQA Biology, OCR Chemistry and Edexcel Maths sites: everything in `site/` is generated — never edit it by hand.

## Rebuild

```
python tools/fetch_aqa.py                  # official papers, mark schemes, examiners' reports, insert booklets, data booklet, spec
python tools/past.py --crops --pdfdata     # split every paper into questions; crops + print data (always pass both flags)
python build.py                            # whole site (add --no-pdf for a fast HTML-only build)
```

Preview: the `aqaphys-site` launch configuration (port 8798). Maths and units are typeset by KaTeX from a CDN, so the site needs an internet connection.

## What is where

- `bank/topics.py` – 45 topics: sections 3.1–3.9 (Papers 1 and 2) and the five Paper 3 options (Astrophysics, Medical, Engineering,
  Turning points, Electronics), the 12 required practicals, and keyword rules for sorting real questions into topics.
- `bank/q_*.py` – practice questions with AQA-style mark schemes (one marking point per mark). `kind="prac"` marks Paper 3 Section A questions.
- `bank/mcq_core.py` – the multiple-choice bank (quick checks, quick-fire and Section B of the Paper 1 and 2 mocks). Write the right answer
  wherever is natural; `build.py` moves the correct options round so the key is spread evenly over A–D.
- `bank/notes_phys.py` – notes, key equations, worked examples, common mistakes and the Equations page (`EQUATIONS`).
- `tools/past.py` – AQA splitter: "0 1 . 1" labels, "[n marks]", Section B multiple-choice answer keys read from the mark schemes.
- `gen/pastidx.py` – topic per part (only topics the paper can assess) and a 1–5 difficulty for every real question.
- `gen/mocks.py` – mocks: Papers 1 and 2 = exactly 60 marks of written questions + 25 multiple-choice questions; Paper 3 = exactly 45 marks of
  practical / data-analysis questions + 35 marks on one option (sets for all five options).
- `gen/builder_js.py` – the Build-a-paper page and its in-browser PDF export.

Real AQA papers, mark schemes and reports are © AQA and linked for private revision; everything else is original.

## Old-specification papers

Questions from the AQA Physics A 2450 (PHYA1, PHYA2, PHYA4, PHYA5 with options A-D) papers that still test the current specification sit beside the current ones:
on the topic pages, in an "Older specification papers" section of past.html with one page per paper in `site/old/`,
and in the paper builder (its old-specification select: current papers first, old ones fill gaps, by default).
The old PDFs are linked at their source, not copied.

```
python tools/fetch_legacy.py              # download the old papers + mark schemes listed in bank/legacy_spec.py (official-papers/legacy/)
python tools/legacy.py                    # split them into questions -> data/legacy_raw.json
python tools/legacy.py --crops --pdfdata  # question / mark-scheme crops + print data
python build.py                           # gen/legacy.py matches each question to the current topics
```

`bank/legacy_spec.py` holds the sources, OFFSPEC patterns (content no longer on the specification, always left out)
and keyword tweaks; a question is kept only when most of its marks match a current topic. Papers whose marks do not
add up, or whose mark scheme cannot be matched, are skipped.

## A* deep dives

`deep/*.py` holds the A* deep dives: step-by-step breakdowns, SVG diagrams, step-through animations, full-marks model answers
and self-tests (the block types are listed at the top of `tools/deepdive.py`; `deep/_svg.py` has the drawing helpers).
`python tools/deepdive.py` injects them into the built notes and topic pages and adds `site/deep.css` and `site/deep.js`;
`build.py` runs it at the end, and running it again replaces what it added.
