![improve-skill-in-rounds: a Claude Code plugin. Better skills, tested, not guessed. On the right, a loop of four steps: test with realistic requests, grade blind, find the cause, change at most three things. It repeats until the goal is reached](../docs/improve-skill-in-rounds-banner.png)

# improve-skill-in-rounds

A Claude Code plugin that improves an existing skill with tests instead of opinion.

You name the skill and the goal. Claude tests the skill on realistic requests, changes it and tests it again, until it reaches the goal or your limit.

## One round

1. **Test:** Claude builds a result for each request. A simulated user answers its questions and mentions hidden wishes only when asked.
2. **Grade:** a separate agent answers fixed yes/no checks. It does not know which version it sees.
3. **Find the cause:** Claude looks for the reason behind each failed check.
4. **Change:** at most three things. A change stays only if the score rises by more than graders differ.

After two rounds without a gain, Claude stops changing and looks for the root cause. At the end, it tests the skill on a request it never used for tuning.

## Start

Install the plugin, then ask in your own words:

```
Improve my skill <name>. It should pass 90 % of the checks.
```

Claude asks for what is still open and shows you the checks and the number of agent runs before it starts. It works on a copy, and changes your skill only after your OK.

You need Python 3.9 or later and the `claude` command. If the skill works with another tool, you also need a test copy of that tool with invented data.

## Limits

- **It costs time and tokens.** The first measurement uses 12 test builds and 3 graders by default. Claude can plan a smaller test.
- **Scores are a signal, not proof.** The tests are small, and Claude plays every role.
- **Not proven yet:** whether this process gives better skills than simply asking Claude to improve one.

## Install

- **On claude.ai,** for cloud sessions: open your plugin settings, add the marketplace `ThorstenWeberGER/claude-skills`
  with "Sync automatically" on, then add **improve-skill-in-rounds**.
- **On your computer:** run `/plugin marketplace add ThorstenWeberGER/claude-skills`, then
  `/plugin install improve-skill-in-rounds@claude-skills`, and restart Claude Code.

## Licence

MIT, see [LICENSE](../LICENSE).
