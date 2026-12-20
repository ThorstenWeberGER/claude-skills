# {{APP}}

{{PURPOSE: one line, what the app does and for whom.}}

Rules for all work in this repo. The owner decides scope, the go on new work and the version 1.0.

## Always on

- **`get-it-done`** for planning, the board and delivery: tickets, agents, tests, versions.
- **`get-it-done:karpathy-guidelines`** before you write, review or refactor code.
- {{REPLY_SKILL: the owner's reply-style skill, for example "`plain-replies` for every reply". Delete this line if none.}}
- **Ask the owner in rounds:** at most 5 questions, only ones answerable now, each with a recommendation "yes"
  accepts. No epic before the go on the brief.
- {{COACH_SKILL: the skill that coaches the owner step by step, as "`how-to` only coaches owner cards, never a ticket Claude Code builds." Delete this line if none.}}

## Hard rules

They hold in every session, wherever it runs.

- {{HARD_RULES: one bullet each, the key message in bold. Systems only the owner touches and where (for example
  production data only on the owner's laptop), data never shown, who approves a deploy and how, files a test run
  changes that are never committed.}}
- **Tests fake every outside system.** Databases, paid APIs and other services get a fake in tests. No test calls the
  real thing.
- **Never read, print or commit secrets.** Keys and passwords stay out of the repo, the board and the chat.
- **No deploy or release before the owner names the target.**
- **Branch `{{BRANCH}}` only.** Push there. Open a pull request only when the owner asks.
- **A refused push is not worked around.** If the session may not push tags or delete a remote branch, give the
  owner the commit hash and the commands.
- **No personal names in repo files.** Write the owner, Claude, Review agent; examples use a role such as "Analyst".

## Board

- Whiteboard "{{APP}} tickets": {{BOARD_URL}}
- Tickets page `{{P_TICKETS}}`. Folders: Backlog `{{P_BACKLOG}}`, Doing `{{P_DOING}}`, Review `{{P_REVIEW}}`,
  Blocked `{{P_BLOCKED}}`, Done `{{P_DONE}}`, Won't do `{{P_WONTDO}}`, Epics `{{P_EPICS}}` with
  its folders Open `{{P_EPICS_OPEN}}`, Closed `{{P_EPICS_CLOSED}}` and Won't do `{{P_EPICS_WONTDO}}`. Brief `{{P_BRIEF}}`.
- Repo mirror: `docs/specs.md`, the ticket table at the top.
- **All open work is on the board,** also the owner's own steps (owner cards). No separate plan or next-steps file.
- **State and decisions `{{P_STATE}}`: read it first** in a new session, before the first answer about the project. It
  says what runs where today and lists the decisions not to reopen. Claude updates it in the same write as the change:
  a new version, an owner card or epic Done, a deploy, a merge, an owner's decision (skill `get-it-done`, "State and
  decisions").
- **One chat per phase.** Claude asks to open a new chat when a phase changes, the chat has grown, or the owner asks
  for another epic or a set of tickets. On yes it writes the handoff (every decision and open item on the board, and
  the State page row `Next` with the starter sentence), starts the new chat where it can, and stops (skill
  `get-it-done`, "Chats and handoffs").

Upkeep, the steps are in the skill `get-it-done`:

- **The board leads.** Status changes on the board first. The repo mirror follows in the next commit. Never change the
  board from the repo.
- **One write per move.** The card into the new column, the Status row and the page's folder, together ("Moving a
  ticket").
- **Read before you write.** Every update carries the version you read. If it is refused, read again and resend.
- **Decisions go in the ticket's comment log.** The owner's answers, rulings and the start and end of each step.
- **Blocked is an alarm.** Every report to the owner names the tickets in Blocked and who must act.

## Version

The version is in `VERSION`, one line, for example `0.21`.

- **Below 1.0 until the product is market ready.** Only the owner decides that. Never propose or set 1.0 on your own.
- **One small step per ticket.** Each ticket that changes what the app does or shows raises the number after the dot
  by one, as a whole number: 0.1, 0.2 … 0.9, 0.10, 0.11. Compare versions by that number, not as decimals. A large
  change is still one step.
- **Once per ticket, not per commit.** A ticket with three commits gets one new version, in one commit after its code (skill `get-it-done`, "Merge"). A
  fix inside the same ticket keeps that version.
- **Docs or tests alone keep the version.**

With every new version, in the same commit:

1. `VERSION`: the new number.
2. `CHANGELOG.md`: a new entry on top, `## 0.NN · YYYY-MM-DD`, with 1 to 5 bullets in business words. Each bullet
   names what the user can do now or what works better, not the activity.
3. Git tag `{{TAG_PREFIX}}-v0.NN` on that version commit, pushed after the branch. If the session may not push tags, do not
   work around it: give the owner the commit hash and the commands.

Name the new version in the final report to the owner. `tests/test_version.py` checks that `VERSION` and the newest
changelog entry agree and that the version stays below 1.0.

## Tests

Run them with `{{TEST_COMMAND}}`. The full suite runs once per batch; everything else runs only the tests of what
changed. Details: skill `get-it-done`, "Tests and versions".

- **Per ticket: the tests of what you touched.** The test files of the changed modules and screens, plus
  `tests/test_version.py`. A fix comes with a test that failed before it.
- **The test map.** A changed module `foo`: `tests/test_foo.py` and every test file that imports it
  (`grep -lE "(import|from) .*\bfoo\b" tests/*.py`). Add a line here when a folder maps to other test files, for
  example the screens.
- **Shared code runs the full suite.** The shared test setup (fixtures, fakes, `conftest.py`), the dependencies, the
  test config, or a module that about half the test files import. When the parts are unclear, run the full suite.
- **Per batch: the full suite once, in parallel.** A batch is the tickets that run together. After the last merge,
  run `{{FULL_SUITE_COMMAND}}` and start the review at the same time; a red run stops it. Nothing reaches Done or the
  owner without a full green run. A test that fails
  only in parallel is a finding: rerun it alone and report both results.
- **Small runs serial, long runs parallel.** Parallel workers take seconds to start, so go parallel once a run takes
  over a minute. Debug one failing test alone, serial, stopping at the first failure.
- **A break found at batch end gets a fix commit,** then the full suite again. Tests alone keep the version.
- **Review: no second full run on the same commit.** The review brief names the commit the full run checks. The
  review agent runs its own tests and the test files of the changed modules. It runs the full suite only if code or
  tests changed after that commit.

## Starting a ticket

High-risk fixes start on their own. Low-risk fixes go to Backlog or Won't do. Everything else waits for the owner's
go. No ticket starts on code that has not passed review. The board steps are in the skill `get-it-done`, "Starting a
ticket" and "Sorting fixes by risk".

- **A failed line of the reviewed ticket goes back to its builder.** It is fixed in the same ticket, whatever its risk.
- **A high-risk fix starts on its own.** A fix makes a written rule or a "Done when" line hold again, for example a
  defect a review found in older code. High risk: it can give a wrong result, verdict, approval or deploy, lose stored
  data or results, or block a step with no way out; or it hits a step most users take. In doubt, high risk. Claude
  specs it and starts it as soon as the gate passes; its log entry names the rule it restores.
- **A low-risk fix is sorted, not started.** Low risk: it needs a rare mix of steps, the next normal step repairs it,
  or only a text or a note is off. Claude puts it in Backlog (worth doing, waits for the owner's go) or in Won't do
  (not worth the cost), each with a one-line reason on its page.
- **The rule it touches names the exception.** For a ticket in Won't do, the rule or "Done when" line it breaks gets
  one line in the specs mirror: "Exception: <case> (Ticket <n>, Won't do)." So the rules say what the code does.
- **Every report lists the moves.** One line per sorted finding: the ticket, its column and the reason.
- **Everything else asks.** New behaviour, a choice between options, or a scope change waits for the owner's go.
  Claude asks the open questions first, at most 3 options each, and writes the answers into the spec. An epic's go
  covers its tickets as cut.

The gate runs once, when Claude would start a ticket:

- **Ready only on Done tickets.** Everything in its Needs row is Done, and it changes no file that a ticket in Doing
  or Review changes. Done means the review agent passed it; the owner's final acceptance is a separate step.
- **Check the files with git.** For each ticket in Doing or Review, list the files its commits changed:
  `git log --name-only --format= -E --grep "Ticket 20\b" {{BRANCH}} | sort -u`. For a ticket still being built, take
  the files its Build part names. Compare them with the files the new ticket's Build part names.
- **Every commit of a ticket names it.** `Ticket 20` in the message, so the check finds it.
- **Not ready: it stays in Backlog, in order.** Claude takes the next ready ticket or waits. When a ticket reaches
  Done, Claude starts what is now ready.
- **Blocked only when someone must act.** For example an open question for the owner. Waiting for a build or a review
  is not blocked.
- **Separate files run side by side.** A ticket that shares no file and needs no open ticket starts at once, also
  while others are in review. Ready tickets that share files start together, as one builder's batch.

## Agents

Claude coordinates: it specs, merges, runs the full suite and keeps the board. Agents build, check and review.

- **Reviews go in batches.** One review agent checks every ticket that is in Review when it starts. It starts
  together with the full run on the merged batch; a red run stops it. Builder and reviewer are always two agents.
- **Tickets that share files go to one builder.** In queue order, one commit each, in one worktree; merged
  together, with one full run and one review.
- **The builder proves every line.** Its report lists each `Done when` and `Review focus` line with the test that
  proves it. It reports only when each line has one.
- **Re-review by the same review agent.** Claude sends it the fix commit, so it keeps its context. A fresh agent
  only if the first one is gone.
- **Claude builds tiny fixes itself.** A fix of about 20 changed code lines or fewer, in one module, plus its tests.
  Every other ticket goes to a builder agent in its own worktree. The review still goes to a review agent.
- **Models by job.** Builders, review agents and every other agent: model `opus`, effort left at its default.
  Builder checks: model `sonnet`, effort `medium`.
- **Lean agent types, few turns.** Builders use the agent type `get-it-done:ticket-builder`, builder checks
  `get-it-done:ticket-checker`, review agents `get-it-done:ticket-reviewer`. Each brief pastes in the spec sections, and for a review the diff; the agent
  reads every other file in one turn and runs all tests in one command.
