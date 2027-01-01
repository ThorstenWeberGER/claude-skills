---
name: storyline-sketch
description: |
  Talks through an article, LinkedIn post or other longer text before it is
  written. Asks about voice and reader, offers two angles, shows the storyline
  as one short statement per part and three openings to pick from, and writes
  only after the author agrees. Use when asked
  to discuss, brainstorm, plan, sketch or outline a piece, when the author
  has a topic or loose notes, and before writing a new article or post. Not
  for short notes, chat replies or editing an existing text.
---

# Storyline sketch

Agree on what the text says before you write it. A wrong point is cheap to fix in one line and costly to fix in a full draft.

**Write no full text until the author agrees to the sketch.** No opening paragraph, no sample section. A LinkedIn post is the exception: it is short, so after the choices in section 2 it goes straight to two versions (section 6).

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
- **Ask for the moment.** "What happened, and what surprised you?" finds more than "What do you want to say?"

### Offer two angles, the voice and the reader

Your first reply always holds these choices, also when the material is clear. The author picks before you show a sketch.

- **Two angles.** An angle is one claim or one story about the topic. Make them really differ, for example a story against an argument, or two different claims. Two wordings of one claim are one angle. For each, give the claim in one sentence, how the text would open (the first line or two) and how it would end. Recommend one.
- **Voice.** Name the one you suggest and one or two others (`voices/README.md`, and for a LinkedIn post also the mix style).
- **Reader.** Name the one you suggest and one or two others. Saved readers are in `inputs/readers.md`.

Keep it short enough to answer in one line, such as "angle 2, my voice, reader 1". A voice or reader the author already named is not asked again.

For a LinkedIn post, the author does not pick an angle here, because both get written. Ask for voice and reader, and whether an angle should change. Then go to section 6 and skip sections 3 to 5, except the checks in section 3.

### A made-up example

If a concrete moment is missing, ask for a real one. If the author has none and asks you to make one up:

- Mark it **(made up)** in the sketch.
- Word it in the text so the reader sees it is an example ("Say a team asks ...", "Imagine ...").
- Never tell it as something the author or their company did or saw, and give it no real names.

## 3. Challenge the message

Check it yourself and tell the author only what fails.

- **So what?** The reader gets something from it (`references/benefits.md`).
- **One sentence.** If it needs "and", it may be two texts.
- **Says what changes.** "X is not dead" only defends X. Say what is different now, or who has to do what.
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
- **Open with the concrete moment,** if there is one.
- **End on something the reader can use.** In a post, that is a question that asks for their own story ("When did this last happen to you?"), which a yes or no cannot answer.
- **List what you left out,** so the author can bring it back.
- **Show three openings under the sketch:** hooks, or headlines where the text has a title (`references/headlines.md`). Recommend one. The author picks before you write.

## 5. Agree

Ask what to change. After each change, show the whole sketch again with the changed lines marked. Say where you disagree, once, with the reason. Then the author decides.

Move on only after a clear yes and a picked opening. A new fact or a comment is not a yes. A yes without a pick means the recommended one.

## 6. Write

Hand over to the writing skill: `linkedin-posts:post-writing` for a LinkedIn post, otherwise full mode of `clear-writing:clear-writing`.

- **A LinkedIn post** continues with "Two versions, one post" in `post-writing`. The two angles, the voice and the reader are the plan.

- **The agreed sketch is the plan.** Its message, reader, voice, format and opening count as answered, so do not ask again.
- **Add no new point.** If writing shows a gap or a better order, say so and ask.

## Sources

- A written outline before drafting improved letter quality in [Kellogg's experiments with college students](https://scholarsmine.mst.edu/psysci_facwork/286) (1987). It did not save time overall.
- [The Open Notebook](https://www.theopennotebook.com/2014/04/29/nailing-the-nut-graf/) describes how science writers draft the paragraph that states the point early, and write from it.
- [Barbara Minto](https://barbaraminto.com/concept): work out the thinking until a single thought holds it together, then guide the reader down from it.
- The steps and limits here are our own. No one has measured whether this skill gives better texts.
