---
name: review-posts
description: Review LinkedIn posts and carousels that already exist in the author's posts repo. A story check ranks what is wrong with each storyline, a carousel check compares the pages with the text, Claude verifies the findings, and the author decides. Then the approved changes are made, the carousels rendered and checked again, and the result committed.
argument-hint: "[which posts: letters such as A-G, file names, or all]"
disable-model-invocation: true
---

# Review posts

Review posts that are already written, with their carousels. Stop after the report in step 4 and wait for the author's answer.

For people, this flow is on one page: [`explainer.html`](../../explainer.html) in the plugin folder, section "Review posts you already have". When a step here changes, change the page with it.

## Before you start

- **Check the repo.** It needs `posts/`, `source/pages.py` and `carousels/`. If one is missing, ask the author to
  open the posts repo.
- **Pick the posts:** $ARGUMENTS. "all" means every post in `posts/`. Where a post has several files, take the
  newest: a file with a date prefix (`20270105_post-a-....md`, see `linkedin-posts:schedule-posts`), else the
  `-v2` file. A file without a date next to a dated one is an older draft. A post with a date in the past may be
  live already: check the log in `SCHEDULE.md`.

## The steps

1. **Story check, deep.** Load the skill `linkedin-posts:story-check` and run it on the picked posts, with its two
   reference files. One fresh agent for all posts, so it can judge repeats across the series.
2. **Carousel check.** In parallel with step 1, run the check against the text of the skill `linkedin-posts:carousel`:
   one fresh agent for up to four posts, with the post texts, their pages in `source/pages.py` and the PDFs.
3. **Verify.** Check every finding of both agents against the files yourself, as the story-check skill says. Drop
   what is wrong, overstated or fiction-only, and count what you dropped. Then check every claim in the texts
   against its source, and look up the answers to the author questions in the project's docs and repo, as the
   story-check skill says under "Sort the findings".
4. **Report and stop.** Per post at most five lines: the main problem, the moves that need no new fact, the
   questions for the author, and the top carousel fixes. Then a short section on the whole series. End with one
   decision for the author. Wait.
   - **Then ask one question at a time,** post by post. Each question names the moves you will make anyway, then
     gives up to three options, the recommended one first, with the facts you found and their source. The question
     itself is the last line. Make the change after each answer, before the next question.
   - **A draft that has not been through ChatGPT yet** goes through steps 4 and 5 of `linkedin-posts:new-post` after these
     answers: post and carousel design brief in one prompt. Then go on with step 6 here.
5. **Change the texts.** Make only the moves the author approved. Mark each new sentence as Claude's and show it.
   Write the author's answers into the post file's "Editor notes", with the date. Keep each post at about 1,050 to
   1,550 characters.
6. **Keep the voice file in step.** The voice file (`voices/en/own.md` of clear-writing) quotes posts. If it quotes a
   changed post, give the author the new quote for that habit (British spelling). Change the file only in the
   `claude-skills` repo, never in the installed copy. Check the post's row in the structure table in
   `linkedin-posts:post-writing`, file `series.md`, the same way. If a post says the quotes are checked, update its record.
7. **Update the carousels.** Follow the skill `linkedin-posts:carousel`: change the pages, build, render, check for
   overflow, then run the check against the text again. At most two check rounds; a fix that changes what a page
   says needs the author's yes. Revert the PDFs of posts you did not change.
8. **Store.** Update the "Carousel pages" list in each changed post file, commit and push to `main`, and show the
   changed PDFs in the chat.

## Already on LinkedIn

A change in the repo doesn't change a published post. If the author has already posted it, say so, and give the new
text so they can edit the post or its carousel on LinkedIn themselves.
