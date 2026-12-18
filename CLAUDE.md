# BUSI 448 — Investments Course

## Overview
University course (BUSI 448) on investments/portfolio management. This public
repository contains the student-facing materials: class notebooks
(Jupyter/Python), Excel examples, and the course AI assistant files. Slides,
course notes, exams, problem sets, syllabus, and planning notes live in the
private sibling repo `busi448_private`.

## Structure
- `class_notebooks/` — Jupyter notebooks covering topics from Python basics through portfolio theory, factor models, fixed income, performance evaluation, and taxes (also opened via Colab badges on the public course page)
- `excel/` — Excel-based examples
- `assistant/` — Course AI assistant: `INSTRUCTIONS.md` (standing instructions), `course_map.md` (what each session covers, plus the term schedule), and `busi448-assistant.zip`, the two packaged as a Gemini skill (SKILL.md at the zip root). Students import the zip; the zip is rebuilt by `busi448_private/tools/build_skill.py` after any change to the two text files. No data, notebooks or code here; per-session packs will live in their own top-level folder.

## Tech Stack
- Python with Jupyter notebooks
- Key libraries: `yfinance` (stock data), `pandas` (data manipulation), standard finance/data science stack
- Data typically sourced from Yahoo Finance, resampled to monthly frequency
- Returns indexed by `pandas.Period` (monthly)

## Conventions
- Notebook naming: numbered by topic (e.g., `25b_momentum_etf_perfeval.ipynb`)
- Date ranges commonly start from 2000-01-01
- Monthly returns computed from month-end closing prices via `resample("ME").last().pct_change()`

## Reorg planning (Spring 2027)
Planning notes for the course reorganization live in the private sibling repo
`busi448_private/reorg_notes/` (start with `06_handoff.md`). They are kept
out of this public repo on purpose.
