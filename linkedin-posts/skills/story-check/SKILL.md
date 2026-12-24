---
name: story-check
description: Check the storyline of LinkedIn posts and rank what is wrong, without rewriting. Runs a fresh agent with nine questions, then sorts its findings into moves and questions for the author. Use after drafting a post, or to review posts that already exist. Includes an editorial method and analysis checks adapted from two public story-review skills.
---

# Story check

A fresh agent ranks what is wrong with each post's storyline and rewrites nothing. Claude then checks the findings,
and the author decides which moves to make. The editor review works on sentences; this check works on the story.

## When

- **New posts:** at the end of step 2 of `linkedin-posts:new-post`, on the drafts.
- **Posts that exist:** in `linkedin-posts:review-posts`, on the post texts in `posts/`.

## Run it

1. **Start a fresh agent.** It needs no tools. Give it:
   - the post texts, each with its briefing (central message, structure, readers) if the post file has one;
   - the post file's "Editor notes", so it doesn't ask again what the author already answered;
   - the structure table and the signature lines in `voice.md` of the skill `linkedin-posts:clear-writing`;
   - the texts of the other posts in the series, for question 7;
   - the section of the post's type from `post-types.md` of the skill `linkedin-posts:clear-writing`;
   - the brief below.
2. **For a deeper review,** also give it [`references/editorial-method.md`](references/editorial-method.md) and
   [`references/analysis-checks.md`](references/analysis-checks.md). Use the deep review in `review-posts`, or when
   the author asks for one.

Brief:

> You check the storyline of short posts. Diagnose only: no rewrites, no replacement sentences. For each post answer: (1) Promise: what do the first two lines promise, and does the ending pay that or a different point? (2) Message: state it in one sentence. Does it match the briefing's central message? (3) Moment: does the post show one real moment, or only summarise a process? (4) Stakes: what goes wrong for the reader without this, and is that in the text? (5) Open question: does the hook raise a question the post never answers? (6) Order: could a block move without loss? Does one delay the payoff? (7) Series: does it repeat a line, motif or idea from an earlier post? A line listed as a signature line in the voice profile is not a repeat. (8) Benefit: list each point (step, rule, check) with the problem it removes and what the reader gains, as the text says it. Name every point where the text gives only the rule. (9) Type: does the post follow the pattern of its type, and which "What must be true" points does the text not show? Report per post in at most about 200 words: the dominant problem in one line; the top 3 issues ranked by what they cost the reader, each with a move (cut, move, expand or reframe); a missing fact or moment only as a question for the author; one thing that works. Never suggest a feeling, number, quote or scene that is not in the text. Don't ask a question the editor notes already answer. Each post stands alone: don't ask for a hook into the next post.

## Sort the findings

The agent's report is a draft. Claude checks it before the author sees it.

- **Verify every finding against the text.** Drop what is wrong or overstated, and say so. Reviewers misread order,
  miss a line or count a signature as a repeat.
- **Drop the fiction-only findings,** listed at the end of `references/analysis-checks.md`: emotional arc, character
  arc, a turning point that "cannot be undone", cliffhangers into the next post. Following them leads to invented
  feelings.
- **Split the rest in two:**
  - **Moves that need no new fact:** cut, move, reframe, or a bridge line built from facts in the post. Claude writes
    the new wording and marks each new sentence as Claude's, for the author to approve.
  - **Questions for the author:** a missing moment, result or number. Never fill one in.
- **Look first, then ask.** Before a question goes to the author, search the project's own docs, notes and repo for
  the answer. Offer what you find as options, each with its source, and let the author pick. Ask open only what no
  source answers. Example: the hook asks "what changed?", and the evaluation notes list each change and its effect.
- **Check every claim against its source.** Each number and claim in the post text needs a source: the post file's
  source facts, the project files or the author. A claim the sources don't back is a question for the author, even
  when the story check found nothing. Example: the text says "some questions stay hidden", and the files show 0 of
  32 marked.
- **Flag internal figures.** A number from the company's own data, such as orders or revenue, goes in only if the
  author picks it knowing it is internal. Rounded rates are safer than raw counts.
- **Record the author's answers** in the post file's "Editor notes", with the date. A "no, that never happened" is an
  answer too: the post stays without it, and later checks don't ask again. Write "the author", never a pronoun. If
  the post file holds only the text, put the notes in a file next to it: `<post file name>-notes.md`, section
  "Editor notes".
- **An opinion of the author** goes in only as theirs ("I think …"), with the author named as its source in the
  post file.
- **Two checks can disagree,** for example on which word carries the highlight. Keep the earlier choice and tell the
  author.

## Sources and licences

The method in `references/` adapts parts of two public skills. The questions and wording are rewritten for short
LinkedIn posts and carousels; fiction-only checks are removed.

- **story-review** by haowjy, in `haowjy/creative-writing-skills` (files `editorial-review.md` and
  `developmental-edit.md`). Apache License 2.0, a copy is in [`LICENSE-APACHE-2.0`](LICENSE-APACHE-2.0).
- **story-analysis** by jwynia, in `jwynia/agent-skills` (`skills/creative/fiction/core/story-analysis`). MIT, as
  its frontmatter states; the notice is in [`NOTICE.md`](NOTICE.md).
