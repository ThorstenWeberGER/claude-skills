---
name: clear-writing
description: Write and edit short texts for readers outside the field, so they read as human, clear and worth finishing. Use for LinkedIn posts, carousel pages, README intros and explainers, when drafting or revising. Holds a story check that ranks what is wrong with a draft's storyline, the author's LinkedIn editor prompt with an editor-agent review, and the author's LinkedIn voice.
---

# Clear writing

The reader is outside the field: a junior analyst, a recruiter, a manager. The goal: they understand every sentence on the first read and want to read on.

For a LinkedIn post, also follow the author's voice in [`voice.md`](voice.md) in this folder, run the story check in section 4, then the editor review in section 5 with the author's editor prompt.

## 1. Before you write

- **One message per text.** Write it as one sentence first. If you can't, the text isn't ready.
- **Collect the facts from the source.** Only these go in. Note where each one comes from.

## 2. Rules for every text

**Opening**
- Start with the strongest real moment or number. The first lines must work alone, before "see more".
- No announcement lines such as "Here's how", "Let me explain" or "A thread".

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

Run this after the first draft, before the editor review. It ranks what is wrong with the storyline and rewrites nothing. The editor review then works on the sentences.

1. **Start a fresh agent.** It needs no tools. Give it the drafts, each post's briefing (central message, structure, readers), the structure table of earlier posts in [`voice.md`](voice.md), and the brief below.
2. **Pass its report to the author,** next to the drafts. Add your proposed move to each issue. A missing fact or moment goes to the author as a question, never filled in.
3. **Make only the moves the author approves,** then go on to the editor review.

Brief:

> You check the storyline of short posts. Diagnose only: no rewrites, no replacement sentences. For each post answer: (1) Promise: what do the first two lines promise, and does the ending pay that or a different point? (2) Message: state it in one sentence. Does it match the briefing's central message? (3) Moment: does the post show one real moment, or only summarise a process? (4) Stakes: what goes wrong for the reader without this, and is that in the text? (5) Open question: does the hook raise a question the post never answers? (6) Order: could a block move without loss? Does one delay the payoff? (7) Series: does it repeat a line, motif or idea from an earlier post? Report per post in at most about 150 words: the dominant problem in one line; the top 3 issues ranked by what they cost the reader, each with a move (cut, move, expand or reframe); a missing fact or moment only as a question for the author; one thing that works. Never suggest a feeling, number, quote or scene that is not in the text. Each post stands alone: don't ask for a hook into the next post.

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
- Does every sentence carry a fact or a message? If one can go without loss, cut it.
- Is every fact in the source? Is every number exact?
- Read the first two lines alone: would you click "see more"?
- For LinkedIn: does it sound like the author in `voice.md`, and does its structure differ from the last post?
- Does any line match a pattern in section 3?

## Sources

- The author's writing rules and the editor review of the first three posts (December 2026).
- The author's LinkedIn editor prompt, stored unchanged in `linkedin-editor-prompt.md`.
- The story check adapts ideas from two public skills: story-review in haowjy/creative-writing-skills (Apache-2.0) and story-analysis in jwynia/agent-skills (MIT). The questions are rewritten for short posts; no text is copied.
