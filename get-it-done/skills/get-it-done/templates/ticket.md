# Ticket template

How to write a ticket spec, what each part must hold, and when it is ready. The same text goes on the board's ticket
page (the spec text and the table) and into the repo mirror, one `## Ticket <n>` section each. board.md, "A ticket
page", has the page layout.

## The parts

| Part | Must hold | Must not |
|---|---|---|
| Title | `Ticket <n>: <what a user gets or what works again>` | Name the activity ("Refactor gate") |
| Status row | Backlog, Doing, Review, Blocked or Done; Done names its version | |
| Needs row | Every ticket it builds on, or `Nothing`. `The owner's go` while the go is missing, `The owner's go: given <date>` once it comes. | Name a ticket that only shares a theme |
| Decided row | The one-line summary of the main choice, or the open question while one is open | |
| Epic row | `E<n>`, only for a ticket of an epic | |
| **Why** | The problem in the user's words: who has it and what goes wrong today. 1 to 3 sentences. A fix names the rule or `Done when` line it restores, and the proof that it is broken today. | Describe the solution |
| **Decided** | Each answer of the owner and each choice made before the build, with the date. What is out: `Not in this ticket: <...>`. | Hold an open question at the go |
| **Build** | The files and functions to start from and what changes in each. Tests first, each failing on today's code. A screen: the name of its wireframe frame. Notes from earlier tickets that touch the same code. | Decide what the user sees; that is Decided |
| **Done when** | 3 to 7 lines, each a result someone can check, each with its own test. For a fix: `The new tests fail on <version> and pass after.` | Cover two themes; split the ticket instead |
| **Review focus** | 3 to 5 states or inputs that no `Done when` line names, most likely first, each with what a user would expect. Or `None found`. | Repeat a `Done when` line |

Added later, never at the spec:

- **`Built in 0.NN` by <role>.** A checklist of what was built, the tests and how many failed before, and "Rulings: see
  the comment log". Claude adds it at the merge.
- **`Fix after the review (<date>)`.** The failed line, what the fix changed, and its tests. One block per fix.

## Ready for the go

A ticket goes to the builder check, and then to the owner for the go, only when every line holds:

- [ ] The title says what a user gets.
- [ ] `Needs` names every ticket it builds on, and each is Done or queued above it.
- [ ] `Decided` has no open question. An open one makes it Blocked, with the question in the Decided row.
- [ ] `Build` names the files. The gate can check them against the tickets in Doing and Review.
- [ ] Every `Done when` line can be tested, and all of them share one theme.
- [ ] `Review focus` has 3 to 5 lines, or says `None found`.
- [ ] A new or changed screen names its frame.
- [ ] One builder can finish it in hours. Larger: cut it in two.

A fix needs no go and no builder check, but the same parts.

## Skeleton

```markdown
## Ticket <n>: <what a user gets>

**Why.** <who has the problem and what goes wrong today>. <For a fix: it restores <rule>; <proof>.>

**Decided** (the owner, <YYYY-MM-DD>)
- <answer or choice>
- Not in this ticket: <what is out>.

**Build.** <file and function>: <what changes>. Tests first, under `# Ticket <n>`, each failing on today's code.

**Done when**
- <a result someone can check>
- <...>

**Review focus**
- <state or input>: <what a user would expect>.
- <...>
```

## Owner card skeleton

A step only the owner can do (board.md, "Owner cards"). Table rows: Status, Who, Needs. No Build, no Review focus.

```markdown
## Ticket <n>: <the step, as the owner would say it>

Who: Owner, on <where>. Needs: <tickets, or Nothing>.

**Why.** <what this step unblocks, and why only the owner can do it>.

**Steps**
1. <what to press or run, one line each>
2. <...>

**Done when**
- <a result the owner can check>
```

## Example

Ticket 24 of an evaluation app, a fix, shortened.

```markdown
## Ticket 24: MCP approves only what Release approves

**Why.** Release approves a round only when both rounds asked all questions. Over MCP, `approve_stage` marks a
screening round too. A fix: it restores "the same checks as the app's pages"; 3 review tests fail on 0.109.

**Decided**
- Release is the reference: MCP refuses exactly the pairs Release refuses, no more.
- Not in this ticket: the "screening" wording, which goes to Ticket 25.

**Build.** `compare` and `approve_stage` in `studio/control.py` use the list of rounds Release uses.
`approve_stage` refuses with one line that says why and marks nothing.

**Done when**
- Compare says no when the new round is a screening round.
- `approve_stage` refuses it, and the approved mark stays as it was.
- A pair Release approves still approves over MCP.
- The 3 review tests fail on 0.109 and pass after.

**Review focus**
- A project with no round of all questions: Release counts every round, so MCP must agree.
- A candidate marked before: the new refusal comes before "Marked before".
- The demo project: compare gives the same result as on 0.109.
```
