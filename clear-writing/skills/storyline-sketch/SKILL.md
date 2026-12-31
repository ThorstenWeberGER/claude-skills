---
name: storyline-sketch
description: |
  Talks through an article, LinkedIn post or other longer text before it is
  written. Finds the message, offers angles, shows the storyline as one short
  statement per part, and writes only after the author agrees. Use when asked
  to discuss, brainstorm, plan, sketch or outline a piece, when the author
  has a topic or loose notes, and before writing a new article or post. Not
  for short notes, chat replies or editing an existing text.
---

# Storyline sketch

Agree on what the text says before you write it. A wrong point is cheap to fix in one line and costly to fix in a full draft.

**Write no full text until the author agrees to the sketch.** No opening paragraph, no sample section.

Paths below are relative to `${CLAUDE_PLUGIN_ROOT}/skills/clear-writing`. Use the author's language in the conversation.

## 1. Take what the author has

Notes, a topic, a link or a rough idea are all enough to start. Read them and the material they point to. Do not ask for what they already hold.

## 2. Find the message

A topic is not yet a message. "Our dbt tests" is a topic. "Three tests catch most of our broken reports" is a message.

Work out four things:

| Item | Question |
| --- | --- |
| **Reader** | Who reads it, and where? |
| **Change** | What should they know or do afterwards? |
| **Message** | What is the one sentence they should remember? |
| **Proof** | What happened that shows it: a moment, a number, a source? |

- **Ask at most three questions per round,** only about what the material does not answer. With each question, offer your guess and mark it as a guess.
- **If only a topic is there, offer three angles,** one sentence each, and recommend one. An angle is one claim or one story about the topic.
- **Ask for the moment.** "What happened, and what surprised you?" finds more than "What do you want to say?"

## 3. Challenge the message

Check it yourself and tell the author only what fails.

- **So what?** The reader gets something from it (`references/benefits.md`).
- **One sentence.** If it needs "and", it may be two texts.
- **New to this reader.** They would not have said it themselves.
- **Proof.** Something the author has backs it. If not, ask for it or make the claim weaker.
- **Objection.** You know the strongest doubt this reader would raise (`references/argument.md`).

## 4. Show the sketch

Pick the format first: `formats/README.md`, or `post-types.md` of the skill `linkedin-posts:post-writing` for a LinkedIn post. Its parts give the order.

Show it like this:

> **Reader:** data team leads, on LinkedIn
> **Message:** three tests catch most broken reports
> **Format:** project story
>
> 1. A report showed wrong revenue on a Monday. *(proof: author)*
> 2. Nobody noticed until the sales team asked. *(proof: author)*
> 3. We added three tests to the key tables. *(proof: repo)*
> 4. Broken loads now stop before the report. *(MISSING: since when, how often?)*
> 5. Start with the tables people make decisions from.
>
> **Left out:** how the tests are set up.

The example is made up.

- **One statement per part,** about 15 words at most. It says the point. "Background" or "Results" is a label and does not count.
- **Show the source of each fact,** and write **MISSING** where there is none. Never fill a gap with an invented fact.
- **Read the statements top to bottom.** Together they must tell the story and pay off the first one.
- **List what you left out,** so the author can bring it back.
- **Add the title or hook last,** once the parts are agreed (`references/headlines.md`).

## 5. Agree

Ask what to change. After each change, show the whole sketch again with the changed lines marked. Say where you disagree, once, with the reason. Then the author decides.

Move on only after a clear yes. A new fact or a comment is not a yes.

## 6. Write

Hand over to the writing skill: `linkedin-posts:post-writing` for a LinkedIn post, otherwise full mode of `clear-writing:clear-writing`.

- **The agreed sketch is the plan.** Its message, reader and format count as answered, so do not ask again.
- **Add no new point.** If writing shows a gap or a better order, say so and ask.

## Sources

- A written outline before drafting improved letter quality in [Kellogg's experiments with college students](https://scholarsmine.mst.edu/psysci_facwork/286) (1987). It did not save time overall.
- [The Open Notebook](https://www.theopennotebook.com/2014/04/29/nailing-the-nut-graf/) describes how science writers draft the paragraph that states the point early, and write from it.
- [Barbara Minto](https://barbaraminto.com/concept): work out the thinking until a single thought holds it together, then guide the reader down from it.
- The steps and limits here are our own. No one has measured whether this skill gives better texts.
