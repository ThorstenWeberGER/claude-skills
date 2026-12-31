---
name: post-writing
description: Write and edit LinkedIn posts and carousel pages for readers outside the field, so they read as human, clear and worth finishing. Use when drafting or revising a post or carousel page. For emails, summaries, READMEs and other prose, use clear-writing instead. Points to the story check, holds the author's LinkedIn editor prompt with an editor-agent review, and the author's LinkedIn voice.
---

# Post writing

The reader is outside the field: a junior analyst, a recruiter, a manager. The goal: they understand every sentence on the first read and want to read on.

For a LinkedIn post, also follow the author's voice in [`voice.md`](voice.md) in this folder, run the story check in section 4, then the editor review in section 5 with the author's editor prompt.

When the author asks for "the mix style", follow [`style-mix.md`](style-mix.md) instead of `voice.md`. The post type and both checks stay.

## 1. Before you write

- **For a LinkedIn post, pick the type first:** Experience, Explainer or Built. [`post-types.md`](post-types.md) has the questions that
  find it, the pattern, what must be true and what to ask the author.
- **One message per text.** Write it as one sentence first. If you can't, the text isn't ready.
- **Collect the facts from the source.** Only these go in. Note where each one comes from.
- **Find the benefit of every point.** Fill in this table before you write a sentence, one row per point (a step, rule,
  check or page):

  | Point | Problem without it | Benefit for the reader | Key message, as a headline |
  |---|---|---|---|
  | Error or warning | Every failed test stops the project, and people stop listening | Only important failures stop the run | Stop the run only for what matters. |
  | A first debugging step per test | Alerts nobody acts on hide the one that matters | Every alert tells you what to do | Make every alert lead to an action. |

  - **Ask "so what?" until you reach something the reader feels:** time lost, wrong numbers, alerts nobody reads. "Sets
    the severity" is a function, not a benefit.
  - **The problem and the benefit need a source:** the material or the author. If neither gives one, ask the author. Never
    guess why a rule exists. No answer: merge the point into another one or drop it.
  - **An Experience post** may have one row only: what went wrong, and what the reader avoids by knowing it.
  - **Cut a point without a benefit,** or merge it into the point it supports.
- **Find the one benefit over all rows.** It is the storyline: the opening shows the problem, every point removes a part of
  it, the ending shows the result. Example: "7 checks for dbt tests your team can trust" opens with two ways to lose
  trust and ends with "A red test gets attention. A green test can be trusted."

## 2. Rules for every text

**Opening**
- Start with the strongest real moment or number. The first lines must work alone, before "see more".
- No announcement lines such as "Here's how", "Let me explain" or "A thread".

**Key message first** (for the points of an Explainer or Built post; an Experience post opens with the moment)
- Each point opens with its key message: the benefit, or the problem it removes. The how comes after it.
- A topic or a bare question is not a key message. "Who relies on these numbers?" hides the point. "Stop the run only for
  what matters." says it.
- Mark an example as an example. "Customers, finance or executives" as one way to set a priority must not read as the rule.

**Sentences**
- Short sentences, one idea each, active voice.
- Plain words. Explain a technical term the first time it appears, or leave it out.
- Normal hyphens, never long dashes. No buzzwords, no hype, no emojis or decorative icons.

**Structure**
- Short paragraphs. A list is fine for parallel items, introduced by a short line that ends in a colon.
- Show one concrete example instead of describing a whole process.

**Voice**
- Write as a person: "I", what you built, tested, saw and learned.
- Never invent feelings, scenes, quotes, numbers or results. If a human moment would help, ask the author for it.

**Ending**
- End on a memorable line, a practical result or a principle the post has earned. Then one question the reader can answer from their own work, never yes or no.
- At most 3 hashtags.

## 3. Patterns that sound machine-made

| Pattern | Example | Instead |
|---|---|---|
| Lesson frame | "The first lesson came fast:" | Say what happened. |
| Template header | "How it runs:", "Here's how I found out" | Cut it and start with the content. |
| "Not X, it's Y" as a formula | "The fix wasn't a better prompt. It was a better process." | Say what you did. Keep a contrast only when it carries the point, at most once per post. |
| Poster advice the post didn't earn | "Treat your AI tool like a data pipeline." | Cut it, or end on the story's own line. |
| Filler | "I wanted to know why." | Merge it into the next sentence. |
| Vague word | "got messy", "quietly" | Say what actually happened. |
| Product pitch | "No separate ticket tool needed." | Cut it. |
| Same idea across a series | the same handoff in posts B and D | Give each post its own facts. |

## 4. Story check

Run this after the first draft, before the editor review: load the skill `linkedin-posts:story-check` and follow it.
A fresh agent ranks what is wrong with each storyline and rewrites nothing. Make only the moves the author approves.

## 5. Editor review

Run this after the story check, before the fact check.

1. **Start a fresh agent.** It needs no tools.
   - **For LinkedIn posts:** give it the author's editor prompt in [`linkedin-editor-prompt.md`](linkedin-editor-prompt.md), with the posts pasted in at the end. Add the other posts of the series, so it can judge overlap.
   - **For any other text:** give it the short brief below.
2. **Sort its output:**
   - Take its final versions where they keep the facts and match the author's voice.
   - Send every inconsistency it flags and every question about a missing moment to the author.
   - Never add a fact, number or scene that the agent suggests and the source does not hold.
3. **Check, then show both versions.** Run the self-check in section 6. Keep the earlier version next to the new one, so the author can compare.

Short brief for other texts:

> You are a features editor who loves engaging, human-written newspaper pieces: a real moment in the first line, concrete detail, a voice you can hear, nothing that sounds corporate or machine-made. Readers: [who]. Target length: [length]. For each text give: (1) your first impression, and whether you would read on after two lines; (2) what works, at most 3 points; (3) phrases that sound machine-made or flat, quoted, with why and a concrete rewrite; (4) where a human moment or detail is missing. Do not invent facts, numbers, anecdotes or quotes: phrase each one as a question for the author; (5) a new hook built only from facts in the text; (6) a closing question this reader would actually answer. At most about 350 words per text.

## 6. Self-check

- Would the reader understand every sentence on the first read?
- Does each point open with its benefit or the problem it removes? Does the ending answer the problem in the opening?
- Does every sentence carry a fact or a message? If one can go without loss, cut it.
- Is every fact in the source? Is every number exact?
- Read the first two lines alone: would you click "see more"?
- For LinkedIn: does it sound like the author in `voice.md` (or follow `style-mix.md`, if asked for), and does its structure differ from the last post?
- Does any line match a pattern in section 3?

## Sources

- The author's writing rules and the editor review of the first three posts (December 2026).
- The author's LinkedIn editor prompt, stored unchanged in `linkedin-editor-prompt.md`.
