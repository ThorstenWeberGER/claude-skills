![linkedin-posts: a Claude Code plugin. From your work to a LinkedIn post. The problem: most posts read like textbooks. Real stories from data engineering life reach people. The benefits: you decide after every step, two editors improve the text, an agent and then ChatGPT, and every fact is checked against your material. Command: /linkedin-posts:new-post. On the right, seven steps with a stop after each: ideas by a writer agent, drafts in your voice, an editor agent, a ChatGPT round you run, a fact check, the carousel as PDF pages, and store with commit and push; below it the output, a post text and a PDF carousel of 3 to 5 pages at 1080 x 1350 px, ready to paste](../docs/linkedin-posts-banner.png)

# linkedin-posts

A Claude Code plugin that turns your work into LinkedIn posts with PDF carousels.

You give it the material: something you built, tested or learned. Claude finds the ideas, writes the posts in your voice, has two editors improve them, checks every fact against your material, builds the carousel and commits the result. You decide after every step.

## Why I built it

I love building and creating, and I love sharing insights and teaching. What I'm bad at is writing posts that are interesting and informative enough to reach people on social media.

Yet I think social media is the modern way to pass on knowledge. And most posts I see read like textbooks.

I want to make a difference by telling real stories from data engineering life. This plugin helps me do that.

## How a post gets made

One command runs seven steps. Claude stops after each and waits for your answer.

```mermaid
flowchart LR
    A["1 Ideas<br/>with a storyline"] --> B["2 Drafts<br/>+ story check"]
    B --> C["3 Editor review<br/>editor agent"]
    C --> D["4 ChatGPT round<br/>post + design brief"]
    D --> E["5 Fact check<br/>claims vs. source"]
    E --> F["6 Carousel<br/>checked vs. text"]
    F --> G["7 Store<br/>commit and push"]
```

- **Ideas:** a fresh agent, an expert newspaper writer, proposes 4 ideas, each as one of three types (Experience, Explainer or Built) and each with a hook and a storyline: message, problem, benefit, tension, strongest fact, beats in order. It ranks them by the strength of their story and recommends the best. For each idea you pick, you then choose one of two angles, the voice, the reader and one of three hooks before anything is drafted.
- **Drafts:** Claude lists the problem, the benefit and the key message of every point, and you see that table above the draft. Then it writes each post with the skill `post-writing` and the author's voice profile. Then a fresh agent runs a story check: it ranks what is wrong with each storyline and rewrites nothing. You decide which moves to make.
- **Editor review:** a fresh agent edits the drafts with a LinkedIn editor prompt. You pick the version to take on.
- **ChatGPT round:** Claude writes a design brief for each carousel, with the final wording of every page and the decisions you made. It gives you one prompt with the posts and the briefs. ChatGPT reviews both, and you paste both back.
- **Fact check:** your returned post and design brief stay word for word. Claude lists every claim with its source, asks about anything new and checks that post and brief do not contradict each other.
- **Carousel:** 3 to 5 pages per post in the Night Desk Coral style, built from the approved brief, rendered to PDF and checked for overflow. Every middle page has its benefit as the headline, so the headlines alone tell the story. A fresh agent compares the pages with the approved text: order, benefits, setups, labels, highlights and facts.
- **Store:** texts, PDFs and page texts go into your repo, committed and pushed, plus a zip to download.

A one-page explainer of new-post, review-posts and schedule-posts is in [`explainer.html`](explainer.html). Open it in a browser.

## What you get

| Part | What it does for you |
|---|---|
| Command `/linkedin-posts:new-post` | Runs the seven steps with a stop after each |
| Command `/linkedin-posts:review-posts` | Reviews posts and carousels you already have: story check, carousel check, your decision, then the changes, a new render and a commit |
| Skill `schedule-posts` | Sets the order of your posts from what they say about each other, asks for the cadence, writes `SCHEDULE.md` and names each post, notes file and carousel after its date (`20270105_...`), and sets a push reminder for each posting day |
| Skill `publish-posts` | Publishes a due post from `SCHEDULE.md`: builds the packet (text, PDF, document title, first comment), runs the "Check before posting" list, shows the exact version for your go-ahead, posts to your profile, adds the first comment, verifies it live and ticks it off with date and link |
| Skill `story-check` | A fresh agent ranks what is wrong with each storyline and rewrites nothing; Claude verifies the findings and splits them into moves and questions for you. With an editorial method and analysis checks adapted from two public skills |
| Skill `post-writing` | Writing rules for readers outside the field, three post types with their patterns and conditions, and an editor review with a LinkedIn editor prompt. The voice, the mix style ("write it in the mix style") and the shared writing rules come from clear-writing |
| Skill `carousel` | The Night Desk Coral design system, the builder for 1080 × 1350 px PDF pages from a pages file, a design brief that ChatGPT reviews with the post, and a check of the pages against the post text |

The voice profile is the author's. It is the file `voices/en/own.md` in [clear-writing](../clear-writing). To write in your own voice, replace it.

## Review posts you already have

```
/linkedin-posts:review-posts [which posts: A-G, file names, or all]
```

Claude runs the story check and the carousel check, verifies every finding against your files, and reports per post: the main problem, the moves that need no new fact, and its questions for you. It looks up what your project files already answer, so you mostly pick a fact rather than search for one, and it asks one question at a time. After each answer it changes the text. Then it keeps your voice profile's quotes in step, renders the carousels, checks them again and commits. A post already on LinkedIn doesn't change by itself: Claude gives you the new text to edit it there.

## Plan when posts go live

```
/linkedin-posts:schedule-posts [which posts]
```

Claude sets the order from what the posts say about each other, for example "the board from my last post". It asks you once for the cadence and writes `SCHEDULE.md` with the dates, a Sent box per post, the document titles, the first comments and a log. Each post, its notes and its carousel get the date in front of their name, for example `20270105_post-a-quality-control.md`, so the folder sorts in posting order. New posts from `/linkedin-posts:new-post` run through it at the end. If you want, it sets a reminder for each posting day: a push notification at the time you choose, with the file to copy, the PDF, the first comment and the next post. When a date moves, Claude renames the files and moves the reminders with it.

## Install

linkedin-posts needs the plugin **clear-writing**, which holds the voice and the writing rules. Claude Code installs it with
linkedin-posts. On claude.ai, add both.

- **On claude.ai,** for cloud sessions: open your plugin settings, add the marketplace `ThorstenWeberGER/claude-skills`
  with "Sync automatically" on, then add **linkedin-posts**.
- **On your computer:** run `/plugin marketplace add ThorstenWeberGER/claude-skills`, then
  `/plugin install linkedin-posts@claude-skills`, and restart Claude Code.

To update later: `/plugin marketplace update claude-skills`, then `/plugin update linkedin-posts@claude-skills`.

## Start a post

Open the repo that holds your posts. It needs `source/pages.py` (the carousel pages, your name and title for the footer) and `posts/` (your earlier posts). Then run:

```
/linkedin-posts:new-post [source material], [number of posts], [anything that must be in it]
```

For example: `/linkedin-posts:new-post the holdout feature in my eval tool, 2 posts, none`.

The carousel builder needs Python 3 and Node with Playwright and Chromium. Fonts load from Google Fonts, so the build needs internet.

## Credits

The skill `story-check` adapts parts of two public skills, rewritten for short posts: story-review in [haowjy/creative-writing-skills](https://github.com/haowjy/creative-writing-skills) (Apache-2.0) and story-analysis in [jwynia/agent-skills](https://github.com/jwynia/agent-skills) (MIT). Their licences and the list of changes are in [`skills/story-check/NOTICE.md`](skills/story-check/NOTICE.md).

## Licence

MIT, see [LICENSE](../LICENSE). The adapted files in `skills/story-check/references/` keep their own licences, see its `NOTICE.md`.
