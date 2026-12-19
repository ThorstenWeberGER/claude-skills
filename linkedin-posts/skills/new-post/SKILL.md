---
name: new-post
description: Turn the author's work into LinkedIn posts with PDF carousels, in seven steps with a stop after each. Ideas, full drafts, an editor review, a ChatGPT round, a fact check, the carousel and the commit. Run it in the author's linked-in-posts repo.
argument-hint: "[source material] [number of posts] [must include]"
disable-model-invocation: true
---

# New post

Turn the author's work into LinkedIn posts with PDF carousels. Work in seven steps. Stop after each step and wait
for the author's answer. Never move on without it.

For people, the same flow on one page: [`explainer.html`](explainer.html) in this folder, also the artifact "From your work to a LinkedIn post"
(https://claude.ai/artifact/T8G1NRNavpz15TGH7dStQG). When a step in this skill
changes, change the page with it.

## Before step 1

- **Check the repo.** This skill runs in the author's `linked-in-posts` repo. It needs `source/build.py`,
  `design-system/README.md` and `.claude/skills/clear-writing/` with `SKILL.md` and `linkedin-editor-prompt.md`.
  If one is missing, stop and ask the author to open that repo.
- **Read the three fields from the arguments:** $ARGUMENTS
  - Source material: a link, a file or a short description of what the author built or learned.
  - Number of posts, for example 2.
  - Anything that must be in it: a theme, a number, a story, or "none".
  Ask in one message for any field that is missing.

**Who reads it:** junior analysts and recruiters. For each idea, answer: what is interesting, why it is cool, what
problem it solves, how AI is used, what makes the author different from the mass, and why the author is worth
interviewing.

## The seven steps

1. **Ideas.** Start a fresh agent who is an expert newspaper writer and LinkedIn publisher. It reads the material and
   proposes 4 ideas worth a post, each with a hook line and a 5-line sketch. Recommend the best ones for the number of
   posts asked for.
2. **Write the posts in full.** Read and follow `.claude/skills/clear-writing/SKILL.md`, including section 3, the
   author's LinkedIn voice. Also:
   - About 1,050 to 1,550 characters. The first two lines are the hook, readable before "see more".
   - Only facts from the material. No invented numbers, dates or results. Say "recently", not a time span you cannot
     prove.
   - One real example per post. End with one question to the reader, then at most 3 hashtags.
3. **Editor review.** Run section 5 of the clear-writing skill: a fresh editor agent gets the author's LinkedIn editor
   prompt (`.claude/skills/clear-writing/linkedin-editor-prompt.md`) with the drafts and the earlier posts in
   `posts/`. Show the author both versions. Pass on every inconsistency it flags and every question about missing
   moments; never add facts it suggests. The author picks the version to take on.
4. **ChatGPT round.** Give the author the complete prompt for ChatGPT in one code block, ready to copy:
   - Take the editor prompt file from the line "Act as an experienced LinkedIn editor." to the end.
   - Replace `[PASTE POSTS HERE]` with the posts the author picked in step 3, each with its title.
   - Change nothing else in the prompt.

   Then say: "Paste this into ChatGPT, then paste its improved posts back here." Wait until the author pastes them
   back.
5. **Check the facts.** Keep the returned text word for word. List every claim and number in it with where it comes
   from in the material. Mark anything that is not in the material, for example a new number, result or personal
   moment, and ask the author about it. Change the text only where the author says so.
6. **Carousel.** Build it from the text the author approved in step 5. 3 to 5 pages per post, built with
   `source/build.py` in the style of `design-system/README.md`:
   - Page 1: the hook as headline with one lime block, a one-line subtitle, "swipe ->".
   - Middle pages: one idea each, a headline with its key phrase in lime, then rows, a data panel or a short
     paragraph.
   - Last page: the lesson and the closing question.
   - One or two coral highlights per page, never lime in the content.
   - A terminal symbol before each row label (list in `design-system/README.md`).
   - A flow, bar or kanban diagram only where the content has a real fact or number.
   - Footer: the author's name and title as the other pages in `source/build.py` show them, and the page count.

   Render all pages, check for overflow, and show the PDFs in the chat.
7. **Store.** Add the post texts to `posts/` (the version approved in step 5), the PDFs to `carousels/` and the page
   text to `source/build.py`. Update the table in `README.md`. Add the new title pages and the new count to the
   banner (`source/hero.html`, see "Update the banner" in `README.md`). Commit and push to `main`. Also give the
   author a zip with each post text and its PDF.
