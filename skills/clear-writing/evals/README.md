# Evaluations

`evals.json` holds six cases, each built on a real failure from development. They have not been run yet, because each case needs a fresh session per run: one with the skill available and one with it disabled.

The cases use the format the Anthropic skill-authoring docs specify: `skills`, `query`, `files`, `expected_behavior`. Each also carries a `gap` field, which is not part of the standard format. It names the development failure behind the case, for the reason given under "Why each case exists".

## Running them

The docs explain why each run needs a **fresh session**:

> A fresh session matters because leftover context from authoring the skill will mask gaps in the written instructions.

Every test in `tests/test.sh` runs inside the authoring session, which is exactly the condition the docs warn masks gaps. So these evals and that suite measure different things, and neither substitutes for the other.

There are two ways to run them:

1. `/plugin install skill-creator@claude-plugins-official`, then ask Claude to evaluate this skill. It spawns a subagent per case, grades each assertion, and writes `benchmark.json` comparing pass rate, tokens and time with the skill against without it.
2. By hand: open a new session, paste the `query` with the `files` attached, and check the output against each assertion.

**The number that matters is the with-skill against without-skill difference**, not the with-skill pass rate on its own. A case both sides pass is telling you the skill is not what fixed it.

## What they measure

The docs separate two questions, and so do these cases:

- **Output quality**, five cases: does the result match what the skill promises when it runs?
- **Trigger accuracy**, one case: `should-not-trigger-on-a-code-question` fails if the skill loads on a request that is not about prose. That is a cost question, because a skill's body stays in context across turns once loaded.

## Why each case exists

The docs are firm about the order of work:

> Create evaluations BEFORE writing extensive documentation. This ensures your Skill solves real problems rather than documenting imagined ones.

This skill was built the other way round, so these evals were written afterwards. To keep them from being imagined requirements dressed as tests, every case's `gap` field names a failure that actually happened during development and is recorded in `docs/v2-checklist.md`. Nothing here tests a problem we invented.

Two are the founding cases. In one, an em dash shipped in a client note while the pass that bans it was reported as run. In the other, a source reading "approximately last Tuesday" came back as a specific date and survived two review passes. The case tests the same failure with a source that reads "toward the end of last month".

## Assertions are written to be gradeable

Each assertion is checkable against the output without knowing what the author intended. "Contains zero em dashes and zero en dashes" is gradeable. "Reads well" is not, and is deliberately absent. Where an assertion needs a number it names it, so two graders reach the same verdict.
