![improve-skill-in-rounds: a Claude Code plugin. Better skills, tested, not guessed. On the right, a loop of four steps: test with realistic requests, grade blind, find the cause, change by fixing or deleting first. It repeats until the goal is reached](../docs/improve-skill-in-rounds-banner.png)

# improve-skill-in-rounds

A Claude Code plugin that improves an existing skill with tests instead of opinion.

You name the skill and the goal. Claude tests the skill on realistic requests, changes it and tests it again, until the goal is reached or two rounds bring no gain.

## How it works

1. **Agree:** Claude asks what is unclear, then shows you three requests with a pass/fail checklist each. It waits for your OK.
2. **Test:** it keeps a copy of the original skill and runs it on two of the requests.
3. **Grade:** a separate agent grades the results. It is not told which version made them.
4. **Change:** Claude finds the cause of each failure first. It prefers fixing or deleting a rule over adding one. Then it runs the same requests again.
5. **Confirm:** at the end, the original and the final version run on the third request, which was not used before.

You get the scores before and after, what changed and why, and what is still weak or untested.

## Start

Install the plugin, then fill in the brackets:

```
Improve my skill: [name or path]

Goal: [what should be better, e.g. "dashboards need no rework"]
Problems I have seen: [1 to 3 real examples, or "none yet"]
Must not change: [e.g. company colours, export script]
```

## Limits

- **Scores are a signal, not proof.** Three requests are a small test.
- **Not proven yet:** whether this process gives better skills than simply asking Claude to improve one.

## Install

- **On claude.ai,** for cloud sessions: open your plugin settings, add the marketplace `ThorstenWeberGER/claude-skills`
  with "Sync automatically" on, then add **improve-skill-in-rounds**.
- **On your computer:** run `/plugin marketplace add ThorstenWeberGER/claude-skills`, then
  `/plugin install improve-skill-in-rounds@claude-skills`, and restart Claude Code.

## Licence

MIT, see [LICENSE](../LICENSE).
