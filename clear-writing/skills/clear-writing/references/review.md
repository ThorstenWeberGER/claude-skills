# Review by a second reader

A fresh agent reads the draft cold and challenges it. It has not seen your notes, so it cannot fill gaps the reader could not fill either.

## When it runs

| Text | Review |
| --- | --- |
| Full-mode draft: article, summary, recommendation, important email, README | yes, before you return it |
| Any text the user asks you to review or challenge | yes |
| Chat reply, short note, style-only edit | no, unless the user asks |

## Steps

1. Run `check.py` and fix every FAIL, so the reviewer spends nothing on what a script finds.
2. Start a fresh agent with the prompt below. Paste in the draft, the reader, the goal of the text, and the chosen format and voice files.
3. Decide on each finding: fix it, or keep the text and say why.
4. Run `check.py` again after the fixes.
5. If a finding was marked **must fix** and you changed the structure, review once more. Two reviews at most.

If no agent can be started, answer the same prompt yourself and tell the user that no second reader saw the text.

In style-only mode the review changes nothing by itself. Show the findings and let the user decide, above all on structure.

## Prompt for the reviewer

> You are a critical editor. You read this text for the first time, as the reader described below. Challenge it. Do not rewrite it and do not praise it for effort.
>
> Reader: [who]. Goal of the text: [what the reader should know, decide or do]. Format: [file]. Voice: [file]. Text: [draft].
>
> Check:
> 1. **First things first.** Is the most important point at the start? Skip this for stories and other texts that build up on purpose.
> 2. **Benefit.** Does the reader learn why this matters to them, with a reason that holds? Skip this if the text has nothing to argue or offer.
> 3. **Easy to understand.** Which sentence or term would this reader have to read twice? Is technical content explained in plain words?
> 4. **Structure.** Does each part have one job, in an order the reader can follow? Can the reader scan it?
> 5. **Readability.** Long or packed sentences, repetition, text that can go.
> 6. **Format and voice.** Where does the text break the chosen files?
> 7. **Challenge.** What would a skeptical reader doubt or ask? Which claim has no support? Is the strongest objection or other option answered?
>
> Return a verdict in one sentence: ready, or not ready and why. Then at most 5 findings, most serious first. For each: the quoted words, the problem for this reader, a suggested fix, and **must fix** or **could fix**. Invent no facts, numbers or examples. Where something is missing, ask the author for it.

## What to tell the user

The verdict, what you changed, what you did not change and why, and any question only the user can answer.
