# BUSI 448 course assistant

This folder holds the files for the course's AI assistant. Load them once
into Gemini (or Claude or ChatGPT), then for each class session or
problem set upload that day's data and notebook in the chat and ask the
assistant to run the analysis and explain it. You do not run code
yourself; the assistant does, under the course's conventions.

The assistant is a study aid, not an authority. It usually gets the
course right, and sometimes it does not. Check anything that matters
against the slides.

## Files

| File | What it is |
|---|---|
| `INSTRUCTIONS.md` | the assistant's standing instructions (paste into the skill or project) |
| `course_map.md` | what each session covers, in the course's own terms |
| `where_we_are.md` | which sessions the class has reached |
| `data/` | small example data |
| `colab_start.ipynb` | optional: open the course notebooks in Google Colab and run them yourself |

Per-session data packs and notebooks will be added under `packs/` as the
course is built.

## Setting up in Gemini (Rice account)

1. In Gemini, open Skills and add a new skill named `busi448-assistant`.
2. Paste the contents of `INSTRUCTIONS.md` into the instructions field.
3. Attach `course_map.md` and `where_we_are.md` as files. Do not attach
   data or notebooks to the skill; those go in each chat.
4. Start a chat with `@busi448-assistant`, upload the session's files,
   and ask your question.

Claude and ChatGPT: create a Project, paste `INSTRUCTIONS.md` as its
instructions, and attach the same two files.

## Working a problem set

Download the set's pack (data plus notebook), start a new chat with the
skill, upload the pack's files, and ask the assistant to run the
analysis. Ask for what you want in one or two complete requests rather
than many small ones; free accounts limit the number of prompts in a
five-hour window. If you hit the limit, use `colab_start.ipynb` to run
the notebook yourself in Colab.
