# Problem and benefit of every point

Use this for a text that argues for something: a post, an article, a recommendation, a pitch. Skip it for plain status notes and reference docs.

## Before you write

- **Fill in the reader profile** in `argument.md`. It says what this reader wants and what stops them.
- **One message per text.** Write it as one sentence first. If you can't, the text isn't ready.
- **Collect the facts from the source.** Only these go in. Note where each one comes from.

## The table

Fill it in before you write a sentence, one row per point (a step, rule, check or page):

| Point | Problem without it | Benefit for the reader | Key message, as a headline |
|---|---|---|---|
| Error or warning | Every failed test stops the project, and people stop listening | Only important failures stop the run | Stop the run only for what matters. |
| A first debugging step per test | Alerts nobody acts on hide the one that matters | Every alert tells you what to do | Make every alert lead to an action. |

- **Find the benefit with the helper below.** "Sets the severity" is a function, not a benefit.
- **The problem and the benefit need a source:** the material or the user. If neither gives one, ask. Never guess why a rule exists. No answer: merge the point into another one or drop it.
- **Cut a point without a benefit,** or merge it into the point it supports.
- **Find the one benefit over all rows.** It is the storyline: the opening shows the problem, every point removes a part of it, the ending shows the result. Example: "7 checks for dbt tests your team can trust" opens with two ways to lose trust and ends with "A red test gets attention. A green test can be trusted."

## Helper: ask why, up to five times

Start with the point and ask "why does this matter to the reader?". Ask it again about your answer. ("So what?" is the same question.)

| Step | Answer (reader: finance leadership) |
| --- | --- |
| Point | Vendor B costs 18% less |
| Why does that matter? | It frees up budget this quarter |
| Why? | They are over budget on tools and must cut somewhere |
| Why? | Without this cut, they have to cut people |

- **Stop when the reader would feel it or act on it:** money, time, risk, trouble. Here three rounds are enough. Five is the limit, not the target.
- **Go back one step if the answer turns general.** "So the company does well" fits every text and says nothing.
- **Every answer needs a source:** the material, the user or the reader profile. If you would have to guess, ask.
- **Check it backwards.** Read from the last answer to the point with "so" between the lines. If a step does not follow, fix it.
- **Another reader gets another chain.**

The method comes from Toyota, where it is used to find the cause of a fault ([Five whys](https://en.wikipedia.org/wiki/Five_whys), read 2026-12-31). Using it to find a benefit is this skill's own use. A known weakness: two people can reach different answers from the same start.

## In the text

- **Each point opens with its key message:** the benefit, or the problem it removes. The how comes after it.
- **A topic or a bare question is not a key message.** "Who relies on these numbers?" hides the point. "Stop the run only for what matters." says it.
- **Mark an example as an example.** "Customers, finance or executives" as one way to set a priority must not read as the rule.
