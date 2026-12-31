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

- **Ask "so what?" until you reach something the reader feels:** time lost, wrong numbers, alerts nobody reads. "Sets the severity" is a function, not a benefit.
- **The problem and the benefit need a source:** the material or the user. If neither gives one, ask. Never guess why a rule exists. No answer: merge the point into another one or drop it.
- **Cut a point without a benefit,** or merge it into the point it supports.
- **Find the one benefit over all rows.** It is the storyline: the opening shows the problem, every point removes a part of it, the ending shows the result. Example: "7 checks for dbt tests your team can trust" opens with two ways to lose trust and ends with "A red test gets attention. A green test can be trusted."

## In the text

- **Each point opens with its key message:** the benefit, or the problem it removes. The how comes after it.
- **A topic or a bare question is not a key message.** "Who relies on these numbers?" hides the point. "Stop the run only for what matters." says it.
- **Mark an example as an example.** "Customers, finance or executives" as one way to set a priority must not read as the rule.
