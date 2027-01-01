---
name: post-writing
description: Write and edit LinkedIn posts and carousel pages for readers outside the field, so they read as human, clear and worth finishing. Use when drafting or revising a post or carousel page. For emails, summaries, READMEs and other prose, use clear-writing instead. Points to the story check and holds the author's LinkedIn editor prompt with an editor-agent review. The author's voice and the shared writing rules come from the clear-writing plugin.
---

# Post writing

The readers are recruiters and data engineers. Write for someone outside the field, so the recruiter understands every sentence on the first read, and give the data engineer a lesson they can use. The goal: both want to read on.

## Load the shared rules first

The voice and the writing rules live in the plugin `clear-writing`, installed with this one. Load the skill
`clear-writing:clear-writing` and read these files from its folder. Do not run its modes or passes.

| File | What it gives |
|---|---|
| `voices/en/own.md` | The author's voice. For "the mix style", read `voices/en/mix.md` instead |
| `references/argument.md` | Reader profile and argument, for an Explainer or Built post |
| `inputs/readers.md` | The two LinkedIn readers: what they want, know and doubt |
| `references/benefits.md` | The problem and benefit table, the why helper, key message first |
| `references/headlines.md` | How to pick the hook |
| `references/foundations.md`, section "Plain wording" | Words, sentences, paragraphs |
| `references/humanizer.md` and `references/DONTS.md` | Patterns that sound machine-made |

**If the skill cannot be loaded,** say: "The plugin clear-writing is missing, so I don't have your voice or the writing
rules. Install `clear-writing@claude-skills`, or tell me to draft without them." Then wait.

For a LinkedIn post, also run the story check in section 4, then the editor review in section 5 with the author's editor
prompt. [`series.md`](series.md) holds the post length and the structures used so far.

## 1. Before you write

- **For a new post, agree a sketch first:** load `clear-writing:storyline-sketch`. It asks for voice and reader and offers two angles. Then follow "Two versions, one post" below. Skip both if the author asks for the text straight away, already agreed a sketch, or runs `/linkedin-posts:new-post`.
- **For a LinkedIn post, pick the type first:** Experience, Explainer or Built. [`post-types.md`](post-types.md) has the questions that
  find it, the pattern, what must be true and what to ask the author.
- **For an Explainer or Built post, fill in the reader profile and the argument** as `references/argument.md` of clear-writing says.
- **Fill in the problem and benefit table** as `references/benefits.md` of clear-writing says. Each point of an Explainer or
  Built post opens with its key message.
- **An Experience post** may have one row only: what went wrong, and what the reader avoids by knowing it. It opens with the
  moment.

### Two versions, one post

For every new post, unless the author asked for the text straight away. Sections 2 and 3 apply to all versions.

1. **Write both angles in full.** Same facts, same reader, same voice. Each gets its own opening and order. Check the story facts before writing: a made-up example is visible as one.
2. **Compare them yourself.** Answer two questions, each with the reason: Which is more interesting to read? Which gets more people to open and click? The first two lines decide the second one. This is a judgement, not a measurement: say so.
3. **Ask a test reader.** Start one fresh agent for each reader of the post (for LinkedIn usually two: recruiter and data engineer, from `inputs/readers.md` of clear-writing). Do not give it your judgement. Prompt:

   > You are this reader: [role, wants, what stops them, already knows, usually doubts]. You scroll LinkedIn and see these two posts. Text A: [...]. Text B: [...].
   > Which one is more interesting to you, and why? Which one would you open and click, and why?
   > For each post: quote the line where you would stop reading, and the part you would keep.
   > Rewrite nothing and invent no facts.

4. **Combine them into one post** that is more interesting and gets more clicks: usually the stronger opening of one and the stronger body of the other. Add no new fact. Where the readers disagree, say which one you followed and why. If no agent can be started, judge as that reader yourself and say so.
5. **Show, in this order:** the combined post; your two answers and the test readers' answers in a few lines each; three openings for the combined post (`references/headlines.md`), the used one first; then both versions, so the author can go back. Wait for the author.

Then run sections 4 to 6 on the version the author accepts.

## 2. Rules for posts

The voice file and the shared files set words and sentences. These rules are only for posts and carousel pages.

- **Opening:** start with the strongest real moment or number. The first lines must work alone, before "see more". No
  announcement lines such as "Here's how", "Let me explain" or "A thread".
- **Hook:** write it as `references/headlines.md` of clear-writing says: six, then the best three with one recommended. Show the other
  two below the draft.
- **Person:** write as "I", about what you built, tested, saw and learned.
- **Facts:** never invent feelings, scenes, quotes, numbers or results. If a human moment would help, ask the author for it. The one
  exception is a made-up example the author asks for, worded so the reader sees it is one (`clear-writing:storyline-sketch`).
- **Looks:** short paragraphs. A list is fine for parallel items, introduced by a short line that ends in a colon. No emojis
  or decorative icons, except in the mix style.
- **Ending:** end on a memorable line, a practical result or a principle the post has earned. Then one question that asks for the
  reader's own story from work, never yes or no. In the mix style the question is optional.
- **Hashtags:** at most 3.

## 3. Patterns that sound machine-made

Check the draft against `references/humanizer.md` and `references/DONTS.md` of clear-writing. One more for a series: **no
idea twice.** Give each post its own facts.

## 4. Story check

Run this after the first draft, before the editor review: load the skill `linkedin-posts:story-check` and follow it.
A fresh agent ranks what is wrong with each storyline and rewrites nothing. Make only the moves the author approves.

## 5. Editor review

Run this after the story check, before the fact check.

1. **Start a fresh agent.** It needs no tools. Give it the author's editor prompt in
   [`linkedin-editor-prompt.md`](linkedin-editor-prompt.md), with the posts pasted in at the end. Add the other posts of the
   series, so it can judge overlap.
2. **Sort its output:**
   - Take its final versions where they keep the facts and match the author's voice.
   - Send every inconsistency it flags and every question about a missing moment to the author.
   - Never add a fact, number or scene that the agent suggests and the source does not hold.
3. **Check, then show both versions.** Run the self-check in section 6. Keep the earlier version next to the new one, so the author can compare.

## 6. Self-check

- Would the reader understand every sentence on the first read?
- Does each point open with its benefit or the problem it removes? Does the ending answer the problem in the opening?
- Does every sentence carry a fact or a message? If one can go without loss, cut it.
- Is every fact in the source? Is every number exact? Is a made-up example visible as one?
- Read the first two lines alone: would you click "see more"?
- Does it sound like the author in `voices/en/own.md` (or follow `mix.md`, if asked for), and does its structure differ from the last post in `series.md`?
- Does any line match a pattern from section 3?

## Sources

- The author's writing rules and the editor review of the first three posts (December 2026).
- The author's LinkedIn editor prompt, stored unchanged in `linkedin-editor-prompt.md`.
