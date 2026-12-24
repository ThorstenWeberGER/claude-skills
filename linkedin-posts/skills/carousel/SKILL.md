---
name: carousel
description: Build LinkedIn PDF carousels in the Night Desk Coral style, 1080 x 1350 px pages, from a pages file in the author's posts repo. Use when making, changing or re-rendering a carousel or the repo's banner.
---

# Carousel

The style, the builder and the render scripts are in this skill's folder. The page texts live in the author's posts
repo, in `source/pages.py`. Run every command from the root of that repo.

## The style

Read [`design-system.md`](design-system.md) before you write or change a page: colours, fonts, the colour order, the
terminal symbols before row labels, the diagrams and the rules. In short:

- Page 1: the hook as headline with one lime block, a one-line subtitle, "swipe ->".
- Middle pages: one idea each, a headline with its key phrase in lime, then rows, a data panel or a short paragraph.
- Last page: the result that answers page 1, and the closing question.
- One or two coral highlights per page, never lime in the content.
- A flow, bar or kanban diagram only where the content has a real fact or number.

## The storyline

Many people see only the carousel, not the post. So the pages tell the whole story on their own. Take the
problems, benefits and key messages from the table in section 1 of `linkedin-posts:clear-writing`.

- **Page 1 names the topic and the problem.** A reader who knows nothing about the post sees in two seconds what it is about
  ("dbt tests") and why to care. The lime block sits on the words that carry the message. The headline
  carries either the problem or the benefit of the whole post, whichever is stronger, and the lines below it carry the other.
- **Every middle page: the benefit is the headline.** Use the problem as the headline only where it is clearly sharper. Below it, in this order: the problem without it in one or two
  sentences, the visual, what to do. An Experience post is the exception: its headlines are the events in order (see
  `post-types.md` in the skill `linkedin-posts:clear-writing`).
- **The last page answers the problem of page 1.** Without a measured result, it states the goal, not a success.
- **Every top-right label names the topic,** for example "DBT TESTS · CHECK 3 OF 7". A page shared alone still makes sense. If the post has a
  frame, such as four questions, the frame goes here too: "DBT TESTS · QUESTION 2 OF 4".
- **Headline test:** read only the headlines, in order. They must tell the story without the text below them. If a headline
  could stand in a table of contents, it is a topic: rewrite it.

| Topic or question, rewrite it | Benefit |
|---|---|
| Who relies on these numbers? | Stop the run only for what matters. |
| Does the source table have a tested key? | Catch double loads without false alarms. |
| Does the model calculate something? | Find your own mistakes before they go live. |

## The design brief

Before a new carousel is built, its wording is settled in a design brief that ChatGPT reviews together with the post. The
format, the review prompt and what to do with the answer are in [`design-brief.md`](design-brief.md). Build the pages from
the approved brief word for word.

## The pages file

`source/pages.py` in the posts repo defines:

| Name | Holds |
|---|---|
| `AUTHOR`, `TITLE` | The footer of every page, for example a name and a job title |
| `SERIES` | The label on top of every page, for example `field notes` |
| `POSTS` | A list of `(file name, title, pages)`; each page is `(top-right label, HTML body)` |

It imports the helpers with `from carousel import rows, dots, flow_steps, LIME`:

- `rows([(label, text, class), ...])`: rows with a terminal symbol before each label; class `lime` shows the label in coral.
- `dots(label, value, value_cls)`: a dotted data line for a panel.
- `flow_steps([(symbol, label, kind), ...])`: boxes joined by `->`; kind `key` gives a coral border, `done` a white one.

A diagram used by one post only is a function in the pages file.

## Check against the text

After the overflow check, start a fresh agent with no tools. Give it the approved post text, the post's pages from
`source/pages.py` and this brief:

> Compare the carousel pages with the post text. Report each problem with the page number and a fix. (1) Order: do the pages follow the order of the text? Name every difference. (2) Setup: does every callback on a page, for example a word the closing question picks up, have its setup on an earlier page, for someone who only swipes? (3) Labels: does each top-right label make sense on its own ("LESSON 1" needs a lesson 2)? Does any page pointer in the text point to the right page? (4) Highlights: is lime on the headline's message, and coral on at most two supporting words that matter, not on a side number? (5) Facts: is every number, quote and claim on a page in the post text? (6) Qualifiers: does a page drop a word that limits a claim, such as "I see", "some" or "I think"? (7) Benefit: read only the headlines in order. Do they tell a story, and does each middle page name a benefit or the problem it removes (in an Experience post: what happened and why it matters)? Name every headline that is only a topic or a question. (8) Alone: does page 1 name the topic and the problem, and does the last page answer it, for someone who never sees the post? (9) Examples: does an example read like a fixed rule? Report "none found" for a check that passes. Most important problem first, at most about 200 words per post.

The first item of each entry in `POSTS` is the file name of its PDF. Keep it the same as the post file's name, date
prefix included (`linkedin-posts:schedule-posts` sets it).

Fix what it finds, render again and run the check once more: a second round finds what the first fixes reveal. Send
round two to the same agent, with the fixes you made and the points you kept on purpose, so it reports only what is
new. Stop after two rounds. If a fix changes what a page says, ask the author first. If two rounds disagree, keep the earlier
choice and tell the author. To check carousels that already exist, use `/linkedin-posts:review-posts`.

## Build and render

Needs Python 3 and Node with Playwright and Chromium. Fonts load from Google Fonts, so the build needs internet.

```
python3 <this folder>/carousel.py source/pages.py   # writes build/<name>.html
node <this folder>/render.js                         # writes carousels/<name>.pdf and build/<name>-1.png
node <this folder>/hero.js                           # optional: source/hero.html -> assets/hero.png
```

- **Check for overflow** before you show the PDFs: no text may run past its page.
- **Render rewrites every PDF** with new bytes, even unchanged ones. Revert the PDFs of posts you did not change with
  `git checkout -- carousels/<file>`.
- **`build/` is not committed.**
