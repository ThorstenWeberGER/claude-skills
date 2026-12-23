---
name: new-post
description: Turn the author's work into LinkedIn posts with PDF carousels, in seven steps with a stop after each. Ideas with a storyline, full drafts with a story check, an editor review, a ChatGPT round, a fact check, the carousel and the commit. Run it in the author's posts repo.
argument-hint: "[source material] [number of posts] [must include]"
disable-model-invocation: true
---

# New post

Turn the author's work into LinkedIn posts with PDF carousels. Work in seven steps. Stop after each step and wait
for the author's answer. Never move on without it.

To review posts that already exist, use `/linkedin-posts:review-posts` instead.

For people, the same flow on one page: [`explainer.html`](../../explainer.html) in the plugin folder, next to its README, also the artifact "From your work to a LinkedIn post"
(https://claude.ai/artifact/T8G1NRNavpz15TGH7dStQG). When a step in this skill
changes, change the page with it.

## Before step 1

- **Check the repo.** This skill runs in the author's posts repo. It needs `source/pages.py` (the carousel pages),
  and `posts/` (the earlier posts).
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
   proposes 4 ideas worth a post, each with a hook line and a storyline:
   - the message in one sentence;
   - the tension: what is surprising, or what goes wrong without it;
   - the strongest fact, and a real moment if the material has one;
   - the beats in order, as a 5-line sketch;
   - a structure from the table in `voice.md` of the skill `linkedin-posts:clear-writing` that the last post did not use.

   Rank the ideas by the strength of their story: a real moment and a clear tension beat a description of a process.
   Recommend the best ones for the number of posts asked for.
2. **Write the posts in full.** Load the skill `linkedin-posts:clear-writing` and follow it, with the author's
   voice in that skill's `voice.md`. Also:
   - About 1,050 to 1,550 characters. The first two lines are the hook, readable before "see more".
   - Only facts from the material. No invented numbers, dates or results. Say "recently", not a time span you cannot
     prove.
   - One real example per post. End with one question to the reader, then at most 3 hashtags.

   Then load the skill `linkedin-posts:story-check` and run it on the drafts: a fresh agent ranks what is wrong with
   each storyline. Verify its findings, show the report next to the drafts and ask the author its questions. Make
   only the moves the author approves.
3. **Editor review.** Run section 5 of the clear-writing skill: a fresh editor agent gets the author's LinkedIn editor
   prompt (`linkedin-editor-prompt.md` in that skill's folder) with the drafts and the earlier posts in `posts/`. Show the author both versions. Pass on every inconsistency it flags and every question about missing
   moments; never add facts it suggests. The author picks the version to take on.
4. **ChatGPT round.** Give the author the complete prompt for ChatGPT in one code block, ready to copy:
   - Take the editor prompt file (in the skill `linkedin-posts:clear-writing`) from the line "Act as an experienced LinkedIn editor." to the end.
   - Replace `[PASTE POSTS HERE]` with the posts the author picked in step 3, each with its title.
   - Change nothing else in the prompt.

   Then say: "Paste this into ChatGPT, then paste its improved posts back here." Wait until the author pastes them
   back.
5. **Check the facts.** Keep the returned text word for word. List every claim and number in it with where it comes
   from in the material. Mark anything that is not in the material, for example a new number, result or personal
   moment, and ask the author about it. Change the text only where the author says so. An opinion of the author
   stays only as theirs ("I think …"), with the author as its source in the post file.
6. **Carousel.** Build it from the text the author approved in step 5: 3 to 5 pages per post. Load the skill
   `linkedin-posts:carousel` and follow it: its style, a new entry in `POSTS` in `source/pages.py`, build and render.
   Check for overflow. Then run the check against the text in the carousel skill: a fresh agent compares the pages
   with the approved text. Fix what it finds, render and run the check once more; at most two rounds. Ask the author
   first if a fix changes what a page says. Then show the PDFs in the chat.
7. **Store.** Add the post texts to `posts/` (the version approved in step 5), the PDFs to `carousels/` and the page
   text to `source/pages.py`. Leave the posts out of `README.md`: `SCHEDULE.md` is the only
   list of posts. Add the new title pages and the new count to the
   banner (`source/hero.html`, see "Update the banner" in `README.md`). Commit and push to `main`. Also give the
   author a zip with each post text and its PDF. Then load `linkedin-posts:schedule-posts`: it gives the new posts
   their dates and their date-prefixed file names.
