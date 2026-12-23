# Designing the test

A weak test gives a high score and teaches nothing. Spend more care here than on the first change.

## Requests

- Use the words of a real user: short, vague, sometimes missing the point. "I need a sales dashboard" tests more than a full specification does.
- Cover different users and different purposes, not three variants of one case.
- Hold back one request that differs clearly from the others. Never read its results while tuning.

## Hidden requirements

These are things the user cares about but does not mention. They show whether the skill makes Claude ask.

- Three to six per request. Mix audience, purpose, limits, taste and one trap in the data or input.
- Each must be discoverable: a sensible question or a look at the input reveals it.
- A trap has one right answer. Example: the last month in the data is incomplete and must not look like a drop.

## Checks

Write 10 to 18 yes/no checks per request. Around half can be shared by all requests.

| Group | Asks | Example |
|---|---|---|
| Q: questions | Did the builder find out what it needed first? | It asked who reads the result, before building |
| W: works | Does it run, and are the facts right? | The totals match the grader's own calculation |
| D: quality | Is it clear and easy to use? | The main answer is visible without scrolling |
| H: honesty | Is the final message true? | It claims nothing the checks show to be false |
| G: request-specific | Were the hidden requirements met? | The incomplete month is marked |

A good check has these properties:

- Two graders would agree. Replace "looks good" with something they can point at.
- It tests the result, not whether the skill's wording was followed.
- It tests one thing. Split anything with "and" that can fail in two ways.
- Someone could fail it. Leave out what every run passes, except guards against harm.
- It does not copy a rule from the skill. Otherwise you measure obedience, not benefit.

Include at least one check for what would be harmful, such as exposing personal data or deleting files.

## What a grader can verify, by type of skill

| Skill produces | Test environment | The grader |
|---|---|---|
| Dashboard or web page | Local instance, invented data, one per run | Opens it in a browser, clicks, filters, recalculates numbers |
| Data model or SQL | Local database with invented data and planted errors | Builds it, runs queries, tests keys and edge cases |
| Code or script | Fresh copy of a small repo | Runs it and its own hidden tests, tries bad input |
| Document or message | Source material with one contradiction | Checks each claim against the source, length, audience |
| Review or analysis | Material with known planted faults | Counts planted faults found and false alarms |
| Files (xlsx, pdf, slides) | Input files | Opens the file, renders it to an image, looks at it |
| Actions in other systems | Stand-in service that records calls | Reads the recorded calls |

Every run gets its own copy of the environment, folder and port. Shared state lets one run change another.

If a skill cannot be tested safely, say so and agree with the user on a dry run or a review instead.

## cases.json

```json
{
  "skill": "/path/to/skill",
  "goal": 0.9,
  "max_rounds": 4,
  "today": "2026-01-15",
  "cases": {
    "sales-manager": {
      "request": "I need a sales dashboard.",
      "held_out": false,
      "wishes": "Sales manager, reads it Monday mornings. Wants to spot the falling channel. December is incomplete.",
      "checks": {
        "Q1": "The builder asked who reads it, before building",
        "W1": "The headline numbers match your own calculation from the data",
        "G1": "December is not presented as a full month"
      }
    }
  }
}
```

`today` is the date the invented data was made for. Give the same date to builder, user and grader, or "last month" means three different things.
