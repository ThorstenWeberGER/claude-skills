# Choosing changes that matter

## Order of preference

Take the first one that fixes the cause.

1. **Remove** advice that is wrong, contradicts another line or tells Claude what it does anyway. Wrong advice does more harm than a missing rule.
2. **Move** a rule to where it is read. A rule in a side file is skipped if the main file does not say when to open it.
3. **Script** steps that must be exact or that every run writes again. Code gives the same result each time.
4. **Verify**: give the skill a way to check its own result, such as a script that opens and clicks through it.
5. **Explain why** next to a rule that is ignored. A reason lets Claude apply it to cases you did not list.
6. **Add** a rule, if nothing above fits. State the wanted result, not every step.

## Rules for good changes

- Fix the cause, not the test request. If a change names something that only occurs in one test, it is overfitted.
- Change what several runs got wrong before what one run got wrong once.
- Before you add a line, look for one to delete. Every line competes for attention in every use.
- Keep the main file short: purpose, workflow, decisions and pointers. Put details in files with a clear "read this when".
- Prefer reasons over capital letters. ALWAYS and NEVER suit real safety limits only.
- An example is copied closely. Use one that is right in every detail, or show two different ones.
- Check that the description still says what the skill does and when to use it.

## Slimming a skill

A shorter skill at the same score is a real improvement: it costs less in every use. Treat it like any other change:

1. Take out whole blocks that no failed or passed check depends on, then test.
2. Report main file length before and after, together with the score.
3. "No loss" needs the same evidence as a gain. If the score stays within grader differences, say "no loss measured".

## Current guidance

Model guidance changes. If you have web access, read the current version before the first change, and tell the user which pages you could not read.

- Skill authoring: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- Prompting: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices, which links to a guide per model
- Context for newer models: https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/

Use the guide for the model that runs the skill. Guidance gives you ideas for changes; the test decides whether they stay.
