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
| `busi448-assistant.zip` | the assistant, packaged as a skill: import this into Gemini, Claude or ChatGPT |
| `INSTRUCTIONS.md` | the assistant's standing instructions (the text inside the package) |
| `course_map.md` | what each session covers, in the course's own terms, and the term schedule |

The data and notebooks for each session and problem set live in their own
folder in this repository, not here; download the ones you need and
upload them in the chat.

## Setting up in Gemini

Sign in to Gemini with your **Rice Google account**. It has access to
better models than a free personal account, and the assistant is noticeably
sharper on them. A free personal account also works, with weaker models and
smaller file-size limits; keep one as a fallback if you hit a usage limit on
the Rice account during a busy week. Use the web app at gemini.google.com
for setup.

1. Download `busi448-assistant.zip` from this folder (click the file,
   then the download button). Do not unzip it.
2. In Gemini, click **Customize** in the sidebar (under **More** if you
   do not see it), then **Skills**, then **Create**, then **Upload**.
   Pick the zip file, then click **Create**.
3. Start a new chat, type `@busi448-assistant`, upload the session's
   data and notebook, and ask your question.
4. When the course announces an update to the assistant, download the
   new zip and use **Replace skill** on the existing one (hover the skill
   on the Skills page, then **More**).

Do not attach data or notebooks to the skill itself; those go in each
chat.

## Setting up in Claude or ChatGPT

The same zip works in both. Each was tested on the course's problem-set
and class-data examples and gave the same results as Gemini.

- **Claude** (claude.ai, your Rice account or a personal one): in the
  sidebar choose **Plugins**, then **Add**, then **Upload plugin**, and
  pick the zip. If your sidebar shows **Customize** instead, use
  Customize, **Skills**, **+**, **Create skill**, **Upload a skill**.
  Make sure code execution is turned on under **Settings**,
  **Capabilities**. Start a chat with `/busi448-assistant`.
- **ChatGPT** (Plus or above): in the sidebar choose **Plugins**, then
  the **Skills** tab, then **Add**, then **Upload from your computer**,
  and pick the zip. Wait a minute for the upload to be scanned, then
  start a chat with `/busi448-assistant`.

Both also pick the assistant up on their own when you ask a course
question in a fresh chat. In any of the three, ask to see the code if
you want it. One known difference: Claude under the Rice account cannot
install the statsmodels package, so its regression tables are rebuilt
from the same numbers rather than printed by statsmodels.

## Working a problem set

Download the set's pack (data plus notebook), start a new chat with the
skill, upload the pack's files, and ask the assistant to run the
analysis. Ask for what you want in one or two complete requests rather
than many small ones; free accounts limit the number of prompts in a
five-hour window. If you hit the limit, the notebooks also run on their
own in Google Colab.
