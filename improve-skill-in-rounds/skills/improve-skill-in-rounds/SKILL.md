---
name: improve-skill-in-rounds
description: Improve an existing skill with evidence instead of opinion - agree a goal, test it on realistic requests with simulated users and blind graders, change at most three things per round, search for root causes when scores stall, and stop at the goal. Use whenever someone wants to improve, optimise, benchmark, harden, slim down or fix a skill, asks whether a skill actually works or helps, says a skill gives poor or uneven results, or wants to compare two versions of a skill. Not for writing a brand-new skill or for a one-line wording fix.
---

# Improve a skill in measured rounds

Test the skill on the same requests before and after each change, so the user can see whether a change helped. The result is a better skill, a score table and an honest account of what the numbers do and do not show.

The work rests on three separate roles. Mixing them is the most common way to fool yourself, because whoever wrote a change also wants it to work.

| Role | Does | Must not know |
|---|---|---|
| Builder | Carries out the request with one version of the skill | The checks, the hidden requirements, that other versions exist |
| Simulated user | Answers questions, reveals a hidden requirement only when asked | The checks |
| Grader | Answers each yes/no check from evidence | Which version made which result |

You are the fourth: you design the test, change the skill and report. Never build or grade yourself.

## Scope and permission

- Change only the skill the user named. If you notice faults in others, mention them in one line and leave them.
- Work on copies in a workspace outside the skill's repo. Commit, push, merge or overwrite the installed skill only after the user's OK.
- Use throwaway environments and invented data. Skills under test do real things, so never point a builder at production, real messages or real accounts.

## Phase 1: agree the goal

Take answers from the conversation and the skill's files first. Ask only what is still open, one question at a time, each with an example answer and your recommendation. Start with the goal, because it decides everything else.

1. What should be better at the end, and which score counts as reached? (Suggest 90 % of checks.)
2. When do we stop trying: rounds, time or cost? (Suggest 4 rounds.)
3. Who uses the skill, what are three typical requests in their own words, and do they answer questions while it runs? If the skill usually runs unattended, test it without a simulated user, because questions would hide its faults.
4. What does each of them care about but rarely say?
5. What would make a result wrong or harmful?
6. What can a grader open, run or recalculate to check a result?
7. What may change, and what needs an OK?

Read the target skill completely, including its references and scripts, before questions 3 to 6, so you can propose answers.

Then show a short summary: goal, limits, requests, checks, and the number of agent runs a round needs (formula in Phase 2). Runs cost money and time, so get a clear yes before the first one. If nobody is there to answer, use the suggestions, write down each assumption and keep the first round small.

## Phase 2: measure before changing anything

Read `references/test-design.md` now. It covers requests, checks and test environments by type of skill. Use the briefs in `references/agent-briefs.md` as they are, because each line closes a leak that once spoiled a result.

1. Create the workspace: `python3 scripts/rounds.py init <workspace> --skill <path>`. It copies the skill as version `v0` and writes a `cases.json` to fill in.
2. Write three tuned requests and one held-out request with their hidden requirements and checks. Show them to the user. The held-out request stays untouched until the end; if you tune on it, it proves nothing.
3. Run each tuned request twice with `v0` and twice without a skill (version name `none`). Two builds show how much results vary by luck. That is 12 builds and 3 graders. If the user capped the number of runs, plan the whole budget first with the table below.
4. Have the results graded blind. Read the failed checks, not only the score.

The commands for one run, one grading and one score are under "Commands".

**Tight budget.** Count every agent: builders, graders, and the final check. Cut in this order and name each cut in the report:

| Cut | You lose |
|---|---|
| 1. The run without a skill, if nobody doubts the skill is needed | Proof that the skill beats no skill |
| 2. The third tuned request | Breadth |
| 3. The second build | Any idea of how much results vary by luck |

Never cut the grader, the old version in the same round, or the held-out request.

**Earlier tests exist.** Continue with their requests, checks and scores if you can get the files. If they are missing, ask for them. Otherwise build a new baseline and say that old and new scores cannot be compared.

Before you go on, check the test itself:

- **The skill already reaches the goal:** tell the user. Offer harder requests, or stop.
- **A check passes in every run, with and without the skill:** it measures nothing here. Keep it only as a guard against damage.
- **A check fails in every run:** open one result yourself. The check or the environment may be wrong.
- **The skill is no better than no skill:** say so plainly. Deleting it is a valid outcome.

Freeze the checks once the baseline is done. If one must change later, grade all compared versions again.

## Phase 3: improve in rounds

Each round:

1. **Find causes.** List every failed check and the likely cause. Read the builder's conversation and output, not only the grade.
2. **Propose at most three changes** with a large expected effect. For each, note the cause, the change, the checks it should fix, and when you will keep or undo it. Read `references/changing-skills.md` first. Skip cosmetic edits: they cost a round and cannot be measured.
3. **Make the change** in a new version: `rounds.py snapshot <workspace> --from v0 --name v1`, then edit the copy. Test every script on a known good and a known broken case.
4. **Build** each tuned request twice with the new version.
5. **Grade old and new together.** Put the new runs and the best version's runs into one blind round. Graders differ, so a score from an earlier round is not a fair comparison.
6. **Decide by the rule** you wrote down. Keep, undo or rework each change.
7. **Report in five lines:** score per request, what was kept, what was undone, cost, next step.

`rounds.py score` prints the comparison and the next step. It calls a difference a gain only when it is larger than the differences between graders and between repeated builds. This is a rule of thumb for small tests, not a statistical proof.

### When to stop

| Situation | Do |
|---|---|
| Goal reached | Stop changing. Go to Phase 4. |
| Two rounds in a row without a gain | Stop changing. Do the deep dive. |
| The round after the deep dive brings no gain | Stop and report what is still open. |
| Round, time or cost limit reached | Stop and report. |

**Deep dive.** Read `references/root-cause.md`. Reproduce each remaining failure, prove its cause by switching it on and off, and show the user cause, proof and fix before the next round. More advice in the skill rarely fixes what two rounds of advice did not.

## Phase 4: confirm and hand over

1. Run the held-out request with `v0` and with the final version, twice each. Grade blind. Report the result unchanged, even if it is worse. Do not tune afterwards; if you must, write a new held-out request.
2. Show the user the difference between `v0` and the final version, and ask how to deliver it.
3. Offer to store `cases.json` with the skill, so the test can be repeated. Check first that it holds no real names or data.

Report in this order:

1. **Result** in one sentence: old score, new score, both from the same round.
2. **Table** with one row per version and round, one column per request, held-out request separate.
3. **Changes** kept and undone, each with cause and effect. If several changes came together, say that their single effects are unknown.
4. **Limits.** Number of builds per version, who played users and graders, invented data, what was not tested.

Take every number from the workspace files. If a figure such as a duration was not recorded, say that it is unknown.

## Commands

`<ws>` is the workspace. Builders work in `<ws>-runs`, next to it. All commands need only Python 3.9 or later; the simulated user also needs the `claude` command.

```bash
python3 scripts/rounds.py init <ws> --skill <path-to-skill>
python3 scripts/rounds.py check <ws>                         # validates cases.json
python3 scripts/rounds.py start <ws> <case> <version>        # prints the run folder with outputs/ and a private skill/ copy
python3 scripts/simulate_user.py <ws> <case> --port 9001 --log <run-folder>/conversation.jsonl
python3 scripts/rounds.py finish <ws> <run-folder>           # records the end time
python3 scripts/rounds.py blind <ws> --round 1 --runs all:v0 all:none   # shuffled folders for graders
python3 scripts/rounds.py score <ws> --round 1 --new v0 --old none
python3 scripts/rounds.py snapshot <ws> --from v0 --name v1
```

Start one simulated user per run, each on its own port, in the background, and stop it after the run. Skills that never ask the user anything do not need one. Without the `claude` command, relay the builder's questions to a separate agent that holds the user brief.

## Reference files

| File | Read it |
|---|---|
| `references/test-design.md` | In Phase 2, before writing requests and checks |
| `references/agent-briefs.md` | Before starting any builder or grader |
| `references/changing-skills.md` | Before proposing changes |
| `references/root-cause.md` | After two rounds without a gain, or for one stubborn failure |
