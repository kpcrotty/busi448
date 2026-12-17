# BUSI 448 Toolkit

Student-facing toolkit for BUSI 448 (Investments): a small Python package
of course functions, cached data, and instructions for an AI assistant
(Gemini, Claude, or ChatGPT) so it stays at course level and anchors on
class material. Design is in progress; the layout below will be filled in
as the course material is reworked.

## Quick start (no installation)

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kpcrotty/busi448_public/blob/main/toolkit/colab_start.ipynb)

Open the launcher notebook above with your Rice Google account, run the cells, then use the Gemini panel in Colab to ask it to run session scripts and explain the output. If you use Claude or ChatGPT, upload the toolkit files to a Project and ask it to run the scripts there.

```
toolkit/
  README.md            this file: what it is, how to set up, how to ask
  INSTRUCTIONS.md      canonical assistant instructions (course scope, style)
  CLAUDE.md            thin pointer to INSTRUCTIONS.md (Claude)
  GEMINI.md            thin pointer to INSTRUCTIONS.md (Gemini)
  AGENTS.md            thin pointer to INSTRUCTIONS.md (ChatGPT / Codex)
  busi448/             the Python package (import busi448)
  data/                cached datasets so nothing needs network access
  scripts/             one short driver script per class session
  colab_start.ipynb    launcher: clones the toolkit into Colab, runs the checks
  notes/               course notes the assistant may cite (optional)
```
