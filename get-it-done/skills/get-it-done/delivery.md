# Get it done · Delivery: agents, reviews, tests and versions

Part of the skill `get-it-done`. The core rules and the index of all sections are in [SKILL.md](SKILL.md).

## Agents

Claude coordinates: it specs, merges, runs the tests and keeps the board. Agents build, check and review. Pass the
model and the effort when you start one.

| Agent | Job | Model | Effort |
|---|---|---|---|
| Builder | Builds one ticket in its own worktree, commits on a local branch, reports rulings; type `get-it-done:ticket-builder` | `opus` | default |
| Builder check | Reads a spec and lists the questions where a wrong guess matters; type `get-it-done:ticket-checker` | `sonnet` | `medium` |
| Review agent | Checks a batch of tickets and reports; type `get-it-done:ticket-reviewer` | `opus` | default |
| Any other agent | For example a walkthrough of the app | `opus` | default |

- **Reviews go in batches.** One review agent checks every ticket that is in Review when it starts. A ticket that
  reaches Review later waits for the next batch.
- **Tickets that share files go to one builder.** In queue order, one commit each, in one worktree. They are merged
  together and get one full run and one review. Separate builders on the same files would wait for each other.
- **Claude builds tiny fixes itself.** About 20 changed code lines or fewer, in one module, plus tests. Every other
  ticket goes to a builder. The review still goes to a review agent.
- **Builders, builder checks and review agents use lean agent types:** `get-it-done:ticket-builder`, `get-it-done:ticket-checker` and
  `get-it-done:ticket-reviewer`, from this plugin's `agents/` folder. Each has only the tools its
  job needs, and its job's rules in its own prompt. Fewer tools make every turn cheaper, because each turn re-reads
  the agent's whole setup. An agent type loads when a session starts; until then use `general-purpose` with the same
  brief and the type's prompt pasted in.
- **Every brief carries what the agent would read first, and asks for few turns.** Paste in the spec sections, and
  for a review the diff. The agent reads every other file in one turn, as parallel calls, and runs all tests in one
  command. The agent types hold this rule; a `general-purpose` agent gets it in the brief.
- **Measure what agents cost.** `python3 <skill folder>/agent_costs.py --match "review agent"` (the folder `SKILL.md` names) prints
  time, turns, setup size and list-price cost per agent run of the newest session.
- **Builder and reviewer are never the same agent.** The builder check is always a fresh agent that did not write
  the spec.

## Review agent duties

A review agent checks one or more tickets against their `Done when` and `Review focus` lines. It never changes the repo.

- **Its report sets the status.** Review → Done if every line holds. Review → Doing if one fails. Claude moves the card, the Status row and the page's folder in one write, as above.
- **Claude writes one comment log entry per ticket from it.** What held, what failed, and the test or steps that prove it.
- **It names what is now ready.** In its report, it lists the Backlog tickets whose Needs are now all Done. Claude starts them, as in "Starting a ticket".
- **A failed line goes back as a fix.** A line of the ticket itself fails: the ticket goes back to Doing, the fix is built in it, and a re-review follows. The review finds a defect in older code: it names the risk it sees, and Claude sorts the finding as in "Sorting fixes by risk".

## Running the agents

What Claude puts in each brief, and what it does between them. An agent knows only its brief.

- **Builder brief.** The base commit and a local branch `t<n>-build` in its own worktree, at `.worktrees/t<n>` in the repo. One ticket, or a batch of
  tickets that share files, in queue order with one commit each. The spec section pasted in, and the files and functions to start from. Tests first, each failing on today's code, under a `# Ticket <n>`
  heading. Which tests to run: as in "Picking the tests of what changed", plus the version test; the full suite only if it
  changed shared code. The
  commit message starts with `Ticket <n>:` and ends with the session's attribution lines. Files it must not touch:
  `VERSION`, `CHANGELOG.md`, the specs mirror, `.claude/`. The repo's hard rules, for example no production data,
  no real CLIs in tests, no secrets. Its report: commit, files, test commands with result lines, new tests and that
  each failed before, changed existing tests and why, rulings, texts a user sees that changed, notes for other tickets. It also lists
  every `Done when` and `Review focus` line with the test that proves it, and reports only when each line has one.
- **Merge.** Claude takes the builder's commit onto the working branch (cherry-pick), then one commit with the
  version, the changelog and the specs mirror. It copies the builder's rulings into the comment log. The builder's
  worktree stays until the ticket is Done: a failed line goes back to that builder, and it cannot be resumed
  without its worktree. At Done, Claude removes the worktree and its branches. After the batch's last merge it starts the full suite once, in parallel, moves the
  cards to Review and starts the review agent at the same time. A red run stops the review: Claude tells the agent,
  fixes the break, and the review goes on with the fixed commit.
- **Review brief.** The tickets and their commits, the commit the full run checks (the agent runs no full suite), the
  diff of each code commit and the spec sections pasted in, so the agent starts with them, the builder's rulings to
  judge, any known gap to judge, the tests to run, and the report: one line per `Done when` and `Review focus` line with
  its proof, and what is now ready.
- **Re-review.** After a fix, Claude sends the fix commit to the same review agent (SendMessage), so it keeps its
  context. It checks only the failed line and the fix, and runs the tests of the changed files. The other lines
  already held. A fresh review agent gets the failed line and its finding only if the first one is gone.

## Tests and versions

The default for every repo. A repo's own `CLAUDE.md` wins where it says otherwise. The full suite is slow, so it runs
once per batch; everything else runs only the tests of what changed.

### Which tests, when

| When | What runs | Who | In parallel |
|---|---|---|---|
| Building a ticket | The tests of what changed, plus the version test | Builder | If the run takes over a minute |
| A fix | First its new test, which must fail; then as above | Builder, or Claude for a tiny fix | Same |
| Shared code changed | The full suite | Whoever changed it | Always |
| End of a batch | The full suite, once | Claude | Always |
| Review and re-review | The tests of the changed files and the agent's own checks | Review agent | If the run takes over a minute |
| One failing test | That test alone, stopping at the first failure | Anyone | Never |

- **Nothing reaches Done or the owner without a full green run.** The review starts with the full run, not after
  it; a red run stops the review.
- **Review: no second full run on the same commit.** The review brief names the commit the full run checks. The
  review agent runs the full suite only if code or tests changed after it.

### Picking the tests of what changed

- **By name and by import.** For a changed module `foo`: its test file (`test_foo.py`) and every test file that
  imports it (`grep -lE "(import|from) .*\bfoo\b" tests/*.py`). For a changed screen: the tests of that screen.
- **Shared code runs the full suite.** The shared test setup (fixtures, fakes, `conftest.py`), the dependencies, the
  test config, or a module that about half the test files import. Parts would miss what breaks.
- **When the parts are unclear, run the full suite.** A wrong guess costs more than one full run.
- **The repo's `CLAUDE.md` names its own map:** which folder's changes map to which test files, and its shared files.

### Running in parallel

- **The full suite runs in parallel,** one worker per core (pytest: `-n auto`, from `pytest-xdist`). Without the plugin
  installed it runs serial; say so in the report.
- **Small runs stay serial.** Starting the workers costs seconds: in one project, one test file of 31 tests took 0.5 s
  serial and 2.7 s in parallel. Go parallel once a run takes more than about a minute.
- **Debug serial.** Run the one failing test alone and stop at the first failure (pytest: `-x`), so the output reads.
- **Parallel needs independent tests.** Each test uses its own temporary folder and fakes; no shared files, ports or
  global state. A test that fails only in parallel is a finding: rerun it alone, report both results, fix the shared
  state.

### Batches

- **A batch is the tickets that run together.** Claude merges each ticket when its builder reports, and runs the full
  suite once, after the last merge. A ticket that starts later joins the next batch.
- **No waiting for a ticket that has not started.** If nothing else is in flight, one ticket is a batch.
- **One full run and one review agent for the whole batch, started together.**
- **A break at batch end gets a fix commit.** The failing test's file points to the ticket that caused it. Fix it,
  run that test file, then the full suite again; the review goes on with the fixed commit. Tests alone keep the
  version.
- **Fixes after a review are the next batch.** Their tests while building; once merged, a full run and the
  re-review, started together.

### Versions

- **The version stays below 1.0** until the owner calls the product market ready. Each ticket that changes what the
  app does or shows raises the number after the dot by one, as a whole number: 0.9, 0.10, 0.11. Docs or tests alone keep it.
- **Once per ticket.** A fix inside the same ticket keeps the ticket's version and corrects its changelog entry if
  needed. The tag goes on the commit that sets the version.
- **Version, changelog and tag together.** `VERSION` holds the number. `CHANGELOG.md` gets an entry on top,
  `## 0.NN · YYYY-MM-DD`, with 1 to 5 bullets in business words that say what the user can do now. The tag is
  `<tag prefix>-v0.NN`, the prefix from the repo's `CLAUDE.md`. If the session may not push tags, give the owner the commit hash and the commands.
