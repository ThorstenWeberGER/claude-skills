---
name: clear-writing
description: |
  Applies structure, plain-wording, style and anti-AI-slop rules to English
  prose, and verifies mechanically that they were applied. Covers drafts,
  summaries, management emails, client notes, articles, README and docs
  pages, PR descriptions and chat replies. Offers formats (sharing
  a source, sharing an idea, explainer, project story) and
  voices (Economist, FT, Reuters, HBR, IBM Think, Pragmatic
  Engineer, personal essay, the user's own, or the German magazine voice
  Klartext). Use when asked to write, draft,
  summarize, edit, review, tighten, clean up, de-slop or restructure written
  text, to pick a headline or hook, to
  write in a certain format or voice, or to sound like a publication, an author
  or the user.
---

# clear-writing

Apply this skill any time you draft or edit prose for the user, or the user asks you to fix their own draft. For LinkedIn posts and carousel pages, use `linkedin-posts:post-writing` instead if it is installed.

Every path and command below is relative to this skill's folder: `${CLAUDE_PLUGIN_ROOT}/skills/clear-writing`. Give `check.py` the full path of the draft.

## Loaded by another skill

If another skill, such as `linkedin-posts:post-writing`, loads this one for its rules, read only the files that skill names, from this folder. Skip the modes and passes below. The other skill sets the steps.

## Pick the mode first

**First ask: does the text already exist?** Editing the user's text is style-only mode. Writing a new text is full mode.

**Style-only mode** is for editing text the user already has. It runs three things and nothing else:

- `references/foundations.md` → **the plain-wording section only** (words, sentences, paragraphs). Not the point-finding, pain-point, or pyramid sections.
- `references/DONTS.md`
- `references/humanizer.md`, which reads `inputs/voice-sample.md` for the user's own voice

**Do not restructure in this mode.** Don't reorder to lead with the point, don't compress, don't cut content, don't merge or split paragraphs, don't impose a format, don't add a summary or an email variant. Change wording; remove slop; leave the shape alone. If the structure genuinely hurts the text, say so in one sentence and let the user decide. Don't act on it.

**Check the benefit.** If the text argues or asks for something, see whether the reader learns early what they get from it. If the benefit is missing or comes late, say so in one sentence and point to where it is now. Don't move it or write one in.

Verify with `python3 check.py DRAFT.md --compare ORIGINAL.md`, which fails if the draft lost more than 15% of the original's words. That guard exists because silent compression is this mode's characteristic failure.

**Full mode** is for every new text ("write X", "draft", "summarize") and for an edit that asks for a new shape ("turn this into a one-pager"). Run the full pass order below: format, voice, headline step where the text has a headline or hook, and the second reader.

**Articles and posts start with a sketch.** Before a new article or post, load `clear-writing:storyline-sketch`, agree the sketch, then come back here. Skip it if the user asks for the text straight away or already agreed a sketch. Offer it for any other long text with an unclear message.

**Chat replies and short notes stay light,** also when new: a few lines to a colleague, or an answer in the chat. Use plain wording, `DONTS.md` and `humanizer.md`. No format, no questions, no second reader.

**When in doubt about an existing text, style-only.** "Clean this up," "does this read well," "make it sound like me" change the wording and keep the shape.

## Full-mode pass order

1. **`references/foundations.md`**. Always. Find the strongest point (clustering related findings before ranking them), work out why it matters to this specific reader, then lead with it. Plus plain wording, sentence and paragraph limits, headings and lists.
2. **`formats/`**. What goes where: parts, order, length. Pick one from `formats/README.md`.
3. **`voices/`**. How it sounds. Pick one from `voices/README.md`; with no name given, use `voices/en/own.md`. For Economist, FT, Reuters or HBR, also run `check.py --house economist|ft|reuters|hbr --format NAME`, where NAME is the format file's name.
   For a text that argues or asks for something, first fill in the reader profile and the argument in `references/argument.md`, then the table in `references/benefits.md`. For a headline or a hook, read `references/headlines.md`: write six, challenge them, present three. For a social media post, read `references/length.md`.
4. **`references/audiences.md`**. What changes for this reader: technical peer, external client, non-native English readers. Also the rule for when a technical term is the *right* choice rather than jargon to be replaced. Skip if the audience is a decision-maker, because `formats/management-summary.md` already covers that.
5. **`references/DONTS.md`** and **`inputs/examples.md`**. Check against known violations. If you catch a new one this conversation and the user confirms it's worth keeping, append it to `clear-writing/skills/clear-writing/references/DONTS.md` in the `claude-skills` repo and commit it. Never edit the installed copy: the next plugin update replaces it. If that repo is not open, give the user the line to add. Only add to `inputs/examples.md` if the pair is real, never invented.
6. **`references/humanizer.md`**. Final pass for AI-writing tells. If the user's own writing is in this conversation, match its voice per that file's opening section.

**Ask only when something is unclear.** For a new text, if you cannot tell the format, the reader or what the reader should do, or you lack facts, ask before writing. Ask at most three questions. The four to pick from: what is it and where will it be read; who reads it and what should they do; what facts and sources are there; how should it sound. Otherwise pick yourself and say what you chose. Never ask about the voice alone, and never ask when only editing. Articles and posts are the exception: the storyline sketch always asks for voice and reader.

**Format and voice:** for any new text, pick one of each and say which. The format wins on structure, the voice on wording, and the user's fixed bans always win.

## Pass 6: enforcement, and it is not optional

**`CHECKLIST.md`**. Run it before returning any draft. It is the only thing that makes passes 1-5 real: reading a reference file is not the same as applying it, and this skill has already shipped drafts where a pass was reported as run while its rules were violated in the same text.

Two halves:

Every FAIL and REVIEW prints the file and section its rule is written in, so a
finding leads back to the guidance. `python3 check.py --rules` prints the whole
check-to-rule map plus the judgment-only rules no check covers.

- **`check.py` decides everything mechanical:** 26 checks on a plain draft and up to 40 with flags, including the literal em-dash scan, sentence and paragraph limits, passive constructions, noun strings, hidden verbs, the AI-tell and buzzword lists, plus conditional checks for summary word counts, email variant limits, article layout, client-facing promises, and non-native readability. Run it with the flags for what you're writing. Every FAIL gets fixed; every REVIEW gets a recorded decision.
- **`CHECKLIST.md`'s steps 1-6 cover the judgment calls** no script can make: is this the strongest point, did the why chain run, is the triage stated, was uncertainty preserved, do the four jargon tests pass for this reader, and, the item most likely to catch something real, was any fact, number, or date added or dropped.

**When you report back, say what you ran and what it returned.** Not "applied the clear-writing skill", which is exactly the phrasing that let unenforced passes go unnoticed.

## Pass 7: second reader

For a full-mode draft, or when the user asks for a review, read `references/review.md`. A fresh agent challenges the draft, you fix or answer each finding, and you report both.

## Templates

`templates/` holds the work formats as skeletons for document types with real normative backing: `project-readme.md`, `installation.md`, `meeting-notes.md`. Its `README.md` carries the Diátaxis routing question for deciding which *kind* of document you're writing (tutorial, how-to, reference, explanation). Worth reading before writing docs, since mixing those modes is the most common documentation failure. Summaries have no template because `formats/management-summary.md` covers them.

## Scope

English prose, plus German texts written in a voice from `voices/de/`. The plain-wording word lists and `check.py` are English only. The four audience profiles in `audiences.md` are the ones with a real basis; don't invent speculative ones. Sourcing status and remaining gaps are tracked in `docs/v2-checklist.md`.
