---
name: get-it-done
description: Take work from idea to Done. Plan a product, epic or ticket, keep the tickets on a kanban board on a Whiteboard artifact, and run their delivery with builder and review agents, tests and versions. The board: One card per ticket, one page per ticket with its spec and discussion, each ticket page in the folder page of its column (Backlog, Doing, Review, Blocked, Done, Won't do). Use when asked to create a ticket board, to show tickets as a kanban or board, to add a ticket, to move a ticket to another status, to have a review agent update ticket status on the board, to plan a new product, epic or feature into tickets, to set up a new project (its CLAUDE.md with these rules, version, changelog, board and brief), or to run their delivery: builder and review agents, tests, versions and fixes.
---

# Get it done

One flow from idea to Done: plan the work at its size, keep it on the board, build it with agents, test it, review it, fix it.

**This skill's folder is `${CLAUDE_PLUGIN_ROOT}/skills/get-it-done`.** Every file this skill names (`board.md`,
`templates/`, `agent_costs.py` and the rest) is there. Use that full path: the variable is not set in the shell.

For people, the same flow on one page: [`explainer.html`](explainer.html) in this folder, a flow diagram with every
step, who does it, the agents and the skills. Open it in a browser. When a rule in this skill changes, change the page
with it.

A new project is set up with the command `/get-it-done:new-project`, which follows [`new-project.md`](new-project.md): the steps, and in `templates/` its `CLAUDE.md` with
the board upkeep, version, test, gate and agent rules, plus `VERSION`, `CHANGELOG.md`, a version test and the ticket
mirror. Every ticket follows [`templates/ticket.md`](templates/ticket.md).

The board is where the owner reads tickets and discusses them. The repo keeps a mirror of the status. Status flows from the board to the repo, never back.

## Where each part is

This file holds the rules for every session. Read the other files at the step that needs them, not before.

| File | Sections | Read it when |
|---|---|---|
| this file | Moving a ticket, Starting a ticket, Sorting fixes by risk, When a ticket is blocked, State and decisions, Chats and handoffs, Writing rules for the board, Where the board is | Always |
| [board.md](board.md) | Page structure, Creating a new board, The kanban page, A ticket page, Adding a ticket, Discussion on a ticket, Owner cards | You create a board, add or edit a ticket page or an owner card, or place a card |
| [planning.md](planning.md) | Planning new work: A new product, A finish line per phase, Asking in rounds, A new epic in four steps, Wireframes and mocks, Skills by step, Epics on the board | You plan a product, an epic or a ticket with open decisions |
| [delivery.md](delivery.md) | Agents, Review agent duties, Running the agents, Tests and versions | You brief a builder, a builder check or a review agent, run tests, or set a version |
| [new-project.md](new-project.md) | The setup of a new repo | The owner starts a new product |
| [templates/ticket.md](templates/ticket.md) | The five-part spec and the owner card skeleton | You write a ticket |

A reference such as ("Running the agents") names a section; this table says which file holds it.

## Moving a ticket

A move is one `db_write` that changes, together:

1. The card's `x` and `y`, into the new column.
2. The Status row on the ticket page (`rows.r1.c2`).
3. The ticket page's `parent` in `board/pages`: the folder page of the new column. Send the page's full entry (name, at, parent).

Then update the repo mirror (for example the ticket table in `docs/specs.md`) in the next commit. Never change the board from the repo.

## Starting a ticket

High-risk fixes start on their own, low-risk fixes are sorted, and everything else waits for the owner's go. A ticket starts only on reviewed code.

- **A high-risk fix starts on its own.** A fix makes a written rule or a `Done when` line hold again, whatever its age. When its risk is high ("Sorting fixes by risk"), Claude specs it and starts it as soon as it is ready. The comment log entry names the rule it restores.
- **A low-risk fix is sorted, not started.** It goes to Backlog or Won't do, as in "Sorting fixes by risk".
- **Everything else waits for the owner's go.** New behaviour, a choice between options, or a scope change found during a build or review. Claude asks the open questions first, at most 3 options each, writes the answers into `Decided`, runs the builder check, and starts it only after the go.
- **Builder check before the go.** A fresh agent that cannot ask anyone reads the spec and the code it names, and lists only the questions where a wrong guess would change what gets built, most important first. Claude sorts them: answered already (into the spec), minor (Claude settles it and logs a ruling), or the owner's (one round, as in "Asking in rounds"). Then Claude asks for the go. A part the owner adds after the check gets its own check, on that part only. Fixes skip the check. Brief for the agent, with the spec section pasted in: "You will build what this spec describes and cannot talk to its author. The spec is below; read the files it names in one turn. Report only the questions you would need answered before you could build it well: places where you would have to guess and a wrong guess would matter. For each, the question and why the answer changes the build. Skip what the spec leaves to the builder, what you could decide yourself, and wording. If nothing important is left, say so."

**Backlog is the ordered queue.** The top card starts next. Each ticket's Needs row names what must be Done first, and says "the owner's go" while the go is missing, and "the owner's go: given <date>" once it comes. A new ticket goes to its place in the order: a fix above the rest, a ticket that builds on another below it. In Backlog the card's row is its place: when a card leaves, the cards below move up one row.

**The gate.** Claude checks it once, when it would start a ticket, and starts the top ticket that is ready.

- **Ready** means: everything in its Needs row is Done (a review agent passed it; the owner's final acceptance is a separate step), it has the owner's go or is a high-risk fix, and it changes no file that a ticket in Doing or Review changes.
- **Ready: move it to Doing.** Tickets in separate files start side by side, also while others are in review.
  Ready tickets that share files start together, as one builder's batch ("Agents").
- **Not ready: it stays in Backlog.** Claude takes the next ready ticket, or waits. Waiting its turn is not blocked.
- **When a ticket reaches Done,** Claude checks the Backlog again from the top and starts what is now ready. If two ready tickets share a file, the higher one in the order starts first.

## Sorting fixes by risk

A review, a builder or Claude finds a defect: code that breaks a written rule or a `Done when` line. A failed line of
the ticket under review always goes back to its builder. Every other defect is sorted by its risk.

- **High risk: it starts on its own.** It can give a wrong result, verdict, approval or deploy, lose stored data or
  results, or block a step with no way out. Or it hits a step most users take. In doubt, it counts as high risk.
- **Low risk: Claude sorts it.** It needs a rare mix of steps, the next normal step repairs it, or only a text or a
  note is off. Claude makes it a ticket and puts it in Backlog (worth doing, waits for the owner's go) or in Won't do
  (not worth the cost). Its page gives the finding, a one-line reason and the rule it touches.
- **The rule it touches names the exception.** For a ticket in Won't do, that rule or `Done when` line in the repo
  mirror gets one line: "Exception: <case> (Ticket <n>, Won't do)." So the written rules still say what the code does.
- **Moving to Won't do** is one write, as in "Moving a ticket": card, Status row `Won't do`, the page into the
  `Won't do` folder, and a log entry with the reason. Cards in Won't do stay there.
- **Leaving Won't do:** the owner moves a card back to Backlog to have it built. That counts as the go.
- **Every report lists the moves.** One line per sorted finding: the ticket, its column and the reason. The owner
  can overrule any of them.

Example: a stopped Re-judge of a partial run drops a warning note, and the next finished Re-judge writes it again.
Only a note is lost and the next normal step repairs it: low risk, Won't do.

## When a ticket is blocked

Blocked is an alarm, not a waiting room. One question decides: does someone have to act to free it?

- **Blocked:** an open question only the owner can answer; a ticket in Doing that hit a defect in code it builds on; missing access or data.
- **Not blocked:** a ticket that waits for work already under way, such as a build or a review. It stays in Backlog, in order.
- **Moving to Blocked** is one write: card, Status row, folder, and the Needs row says who must act on what, for example "Owner: choose 2 or 3 runs for the baseline". The card gets a second line naming who must act, for example `Waits for the owner`. Add a comment log entry.
- **Leaving Blocked:** once the action is done, the ticket goes back to the column it came from, Backlog in its place or Doing, with the card's second line removed and a log entry.
- **Keep it short.** Claude names every card in Blocked in its next report to the owner.

## State and decisions

One page that a new session, or the owner after a break, reads first. It holds what is true today, not the history:
that lives in the ticket logs and in git.

- **Created at the setup** from the board skeleton: version 0.1, the branch, the board, and the rules as the first
  decision. It sits first in the page list, with no parent.
- **Left, the state table.** Two columns, What and State; the header row reads `State on <date>`. One row per thing
  a newcomer must know: the version and the newest commit, the branches, what runs in production and in test, the
  data or projects the work uses, where the owner works, the docs a person reads. Each row says when it was true if
  that differs from the header. The last row, `Next`, is the handoff to the next chat ("Chats and handoffs").
- **Right, "Decided, do not reopen".** One line per decision: what, who and the date. A decision that replaces an
  older one says so, for example "This replaces the decision of 14 Dec"; the old line goes. Rulings stay in the ticket
  logs; only what the owner decided for the whole project goes here.
- **Updated in the same step as the change.** A new version, an owner card or epic Done, a deploy, a merge, an owner's
  decision: Claude changes the rows it touches and the header date in the same write as the move. Read before you
  write, as for every board document.
- **Read first.** At the start of each session, before the first answer about the project. A brief for an agent that
  needs the project's context pastes in the rows it needs.

## Chats and handoffs

Every turn of a chat re-reads the whole chat, so a long chat costs more with each turn, also after it was summarised.
The board is the memory between chats: a new chat reads it, not the old chat.

### When Claude offers a new chat

Claude asks, as the last line of its report, at the first clean point after one of these:

- **A phase changes.** Before a product or an epic is framed. After the owner's go on an epic, before its build.
  After an epic is closed.
- **The chat has grown.** Five tickets reached Done in this chat, or the chat was summarised once.
- **The owner asks for work that fits its own chat.** Frame another epic, build a set of tickets, or any topic the
  open chat knows nothing about. For example: "Let's flesh out Epic 3" or "Build Tickets 12 to 14".

The question names the task: "Open a new chat to <task>? I write the handoff first, start the new chat, and stop
here." The owner says yes or no. On no, the work goes on in this chat, and Claude does not ask again for the same task.

A clean point: no agent running, nothing in Doing or Review, everything committed and pushed, the builder worktrees
removed. A batch in flight finishes first; a ticket in Blocked can stay, its page says who must act. A chat of a few
turns needs no new chat for a phase change.

### The handoff

On yes, Claude writes it in one board write and one commit:

1. **Every decision of the chat is on the board.** In the Decided parts and comment logs of its tickets and epics;
   the owner's decisions for the whole project also under "Decided, do not reopen". Normally done as each one is
   made; the handoff checks that none is missing.
2. **Open items are written down.** Questions not yet asked or answered go into the Open items of the epic page, or
   the Needs row of the ticket. Nothing open lives only in the chat.
3. **The State page row `Next`** says what the next chat does, the pages it reads after the State page, and the
   starter sentence.
4. **The starter sentence:** "Use get-it-done. Read State and decisions first: <board link to the page>. Then
   <task>, starting from <page>." For example: "Then frame Epic 3, starting from its epic page."

### Opening the new chat

After the handoff, Claude opens the new chat and stops.

- **Where Claude can start a session,** as in Claude Code on the web with the tool `create_session`: Claude starts
  it with the project's repository and its pushed working branch, the title `<project>: <task>`, and the starter
  sentence as the first message. The environment and the model stay those of this chat. Never in plan mode: nobody
  watches the new chat to approve a plan. Claude's report gives the new chat's link or id.
- **Where it cannot,** as in a terminal or the desktop app, or when the start fails: the report gives the starter
  sentence for the owner to paste into a new chat.
- **The old chat stops.** No more board writes, commits or agents in it. If the owner writes there again, Claude
  points to the new chat; it changes nothing unless the owner says the new chat is closed.

The new chat reads the State page, then the pages the `Next` row names, and goes on. No handoff file: a second
place would drift from the board. The old chat stays in the owner's history if a detail is ever missing.

## Writing rules for the board

- **Read before you write.** `db_get` or `db_query` gives each document's version. Elements may have moved pages since your last read.
- **Read few, read once.** Every read returns a fixed notice besides the data, so the number of calls counts.
  - A ticket, epic or State page: one `db_query` on `elements` with `where: {"page": "<page id>"}`.
  - The Tickets page is large: `db_get` only the cards and columns you change, all in one turn.
  - `board/pages`: once per task.
  - The version a write returns is a read. A next write to the same document uses it without reading again; read
    again only if a write is refused.
- **Every update of an existing document carries `ifVersion`.** If the call is refused, read again and resend.
- **Write only what changes.** Use `update` with the changed fields. Never `set` an existing element, never rebuild the board.
- **One write at a time.** At most 50 ops per call. Wait 2 seconds after a large call.

## Where the board is

Each repo names its board in its `CLAUDE.md`, section "Board": the link, the page ids and the repo mirror. The skill
itself holds no repo's facts, so every repo uses the same plugin. To find the section: `grep -rn "^## Board" --include=CLAUDE.md --exclude-dir=.claude .`

## Sources

- The review focus, the builder check, the ruling line and the framing habits (2 or 3 approaches, non-goals) are adapted from obra/superpowers (MIT, skills writing-plans, brainstorming and subagent-driven-development).
- Asking in rounds (every answerable question per round with a recommended answer, facts looked up rather than asked, questions that need a prototype) is adapted from mattpocock/skills (MIT, skill grilling).
