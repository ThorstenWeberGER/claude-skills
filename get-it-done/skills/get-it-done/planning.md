# Get it done · Planning new work: products, epics, rounds and wireframes

Part of the skill `get-it-done`. The core rules and the index of all sections are in [SKILL.md](SKILL.md).

## Planning new work

One flow for every size; only the first step scales. A product starts with a one-page brief, an epic (a feature of
several tickets) with an epic page, and a single ticket goes straight onto the board.

| Level | Size | Starts with | The owner's go |
|---|---|---|---|
| Ticket | Hours, one change | The five-part spec, as in `templates/ticket.md` | Per ticket; fixes skip it |
| Epic | Days, about 3 to 8 tickets | An epic page | Once, for the epic and its tickets |
| Product | Weeks, several epics | A new repo, a brief and a new board | On the brief, then on the first epic |

### A new product

- **A new product starts with a new repo.** Never a folder in an existing repo. Claude creates a repo only when the
  owner asks for it.
- **Set it up with [`new-project.md`](new-project.md).** Run as `/get-it-done:new-project`, it turns this plugin on for the repo,
  writes the repo's `CLAUDE.md` from `templates/` (board upkeep, version, tests, gate, agents), `VERSION` at 0.1,
  `CHANGELOG.md` and a version test, and builds the board and the brief.
- **A one-page brief comes first.** The problem and who has it, why now, one measure of success (the finish line, as in
  "A finish line per phase"), what is out, the
  riskiest unknown and the first usable slice. Claude writes it with the owner, as in "Asking in rounds". It is the
  board's `Brief` page and `docs/brief.md` in the repo. The owner gives the go on the brief.
- **A test ticket first if an unknown could kill the product.** It is time-boxed, and its output is a finding in the
  comment log, not code. For example: does the API return the data the product needs.
- **Only the first epic is planned in detail.** Later epics stay one line each in the brief, under "Later". Plans
  further out go stale.
- **The first usable slice is drawn before it is cut.** A screen map and wireframes of its screens, as in step 1
  below, so the owner sees what the product does before any code exists.

### A finish line per phase

- **Each phase gets one finish line:** one sentence that says what must be true, and by when, for the phase to have
  done its job. It is the brief's measure of success and the phase's stop rule. An epic's `Done when` is narrower.
- **It meets four criteria.**
  1. A result, not a feature: "I send good applications faster", not "the app drafts letters".
  2. Checked with yes or no: a number and a date. A date can count from an event, such as "8 weeks after the first
     draft", when the start is not known yet.
  3. Within the product's reach. What the product cannot control, such as a hiring decision, is tracked, not targeted.
  4. It says when to stop building.
- **Claude drafts it, the owner decides.** Claude explains the four criteria with one weak and one good example,
  then proposes one sentence that meets all four, with one line of reason for each number. It asks it as one question
  that "yes" accepts. When the owner's wording misses a criterion, Claude names the criterion and offers a fix.
- **On its date:** met means building stops and the product only runs; missed means fixing what exists, not adding
  features. The next phase gets its own brief and finish line.
- **Example.** Weak: "The app finds jobs and drafts my letters" (a feature, no number, no date). Good: "Within 8 weeks
  of my first app draft, I have sent 10 applications built from app drafts, and at least 6 needed only light or no
  edits."

### Asking in rounds

How Claude asks the owner while it plans a product, an epic, or a ticket with two or more open decisions.

- **Map the open decisions as a tree.** Each decision opens the ones that hang off it.
- **One round asks every question that can be answered now.** These are the questions whose prerequisites are
  settled; at most 5, the most blocking first. Each is numbered, has at most 3 options and Claude's recommended
  answer, worded so that "yes" accepts it. A question that depends on another open one waits for the next round.
- **Facts are Claude's job.** What the repo, the data or a tool can tell, Claude looks up, with a fresh agent where
  it takes reading. The owner gets only decisions.
- **Some questions can't be settled by talking,** for example how a screen should feel. Claude stops asking, draws a
  wireframe or mock ("Wireframes and mocks"), and the owner settles it in one line after seeing it.
- **Done when nothing is open.** Every branch visited, nothing silently assumed, and the owner confirms the shared
  picture before anything is cut or built.
- **For a single ticket,** the builder check finds the questions, and those only the owner can answer go out as
  one round.

### A new epic in four steps

1. **Frame.** Claude asks the owner in rounds, as in "Asking in rounds", until the epic page holds: Why,
   Goals, Non-goals, Constraints, Approaches (2 or 3, one recommended) and Open items. If the epic adds or changes a
   screen, Claude draws it before the go, as in "Wireframes and mocks". The owner gives one go for the epic and its
   wireframes.
2. **Cut.** Claude maps the files the epic touches and slices it into tickets that each deliver something a user can
   see. Split test: a ticket whose `Done when` lines cover two themes becomes two tickets. The tickets go into the
   Backlog in dependency order. Coverage check: every goal has a ticket, and every ticket serves a goal.
3. **Flesh out.** A five-part spec for every ticket, as in `templates/ticket.md`, and its "Ready for the go" check.
   One builder check for the whole epic, and the owner's questions in one message. The epic's go covers its tickets as cut; a ticket that changes the epic's scope needs its own go.
4. **Run and close.** The tickets run as in "Starting a ticket". When the last one is Done, Claude walks the goals:
   each one met, dropped or moved to a later epic, in a log entry on the epic page. The owner accepts the epic.

Steps 1 to 3 run in one chat and step 4 in a new one, with a handoff between them ("Chats and handoffs").

### Wireframes and mocks

Draw the screen first, so the owner corrects the plan, not the code.

- **Wireframes first, for every new or changed screen.** Grey boxes for what sits where, real labels, and one frame
  per step a user takes. Before them: the user's steps (user flow) and, if a screen changes with the state of the
  work, its states (state machine). A single ticket gets a wireframe only if it changes a layout.
- **A visual mock when the look matters.** For example a new page, a chart or a changed layout. Only after the owner
  agreed the wireframe. It is an HTML page in the app's own look, rendered to an image with the test browser. Skip
  it for text-only and back-end changes.
- **Where they sit.** On a page `E<n> · Wireframes` under the epic page; for a single ticket, on its ticket page.
  Each ticket that builds a screen names its frame in Build.
- **The review compares.** The review agent puts a screenshot of the built screen next to its frame and names every
  difference that the spec did not decide.

### Skills by step

Load the skill at the step that needs it. `karpathy-guidelines` is part of this plugin. The
other skills ship as plugins in their own GitHub repos. If a step's skill is not loaded, clone its repo read-only
outside the project (`git clone --depth 1`) and read its `SKILL.md`:

| Skill | File in its repo |
|---|---|
| `grilling` | mattpocock/skills: `skills/productivity/grilling/SKILL.md` |
| `brainstorming`, `writing-plans` | obra/superpowers: `skills/<name>/SKILL.md` |
| `user-flow-diagram`, `wireframe-spec` | owl-listener/designer-skills: `prototyping-testing/skills/<name>/SKILL.md` |
| `state-machine` | owl-listener/designer-skills: `interaction-design/skills/state-machine/SKILL.md` |
| `impeccable` | pbakaus/impeccable: `plugin/skills/impeccable/SKILL.md` |
| `humanizer` | blader/humanizer: `skills/humanizer/SKILL.md` |

| Step | Skills | Used for |
|---|---|---|
| Frame | `grilling` rounds (mattpocock/skills) and `brainstorming` ideas (obra/superpowers): questions in rounds, 2 or 3 approaches, non-goals | The brief, the epic page |
| Draw | `user-flow-diagram`, `state-machine`, `wireframe-spec` (owl-listener/designer-skills) | Steps, states, wireframes |
| Mock | `impeccable` (pbakaus/impeccable); `dataviz` for charts | The look of a screen or chart |
| Cut and flesh out | `writing-plans` ideas (obra/superpowers), this skill | Tickets, builder check |
| Build | `karpathy-guidelines`; `impeccable` and `dataviz` for UI; `humanizer` (blader/humanizer) for texts | Code, screens, wording |
| Review | `artifact-emulator` for published pages; the test browser for screenshots | Compare with the frames |
| Close | A walkthrough agent that uses the app as a newcomer | Find what the owner would trip on |

The skills the repo's `CLAUDE.md` names apply at every step, for example a reply-style skill.

### Epics on the board

- **The `Epics` folder page** sits under `Tickets`. Its line: "The epics, one page each: why, goals, non-goals and
  the tickets that build them. The folder is the status. The matrix below sets the priority of the open epics."
- **Three folders under `Epics`, and the folder is the status.** `Open` (Framing or Running), `Closed` (the owner
  accepted it) and `Won't do` (the owner dropped it, with the reason and what it takes to bring it back). A move is
  one write: the page's `parent` and the Status row together. Moving a page back to `Open` reopens the epic.
- **The priority matrix on the `Epics` page.** Four `container` sections, 360 × 260, gap 24, at `x` 120 and 504,
  `y` 200 and 484: Plan next (high value, large effort), Do first (high value, small effort), Drop (low value, large
  effort), Quick win (low value, small effort). Axis labels: "↑ Business value" left, "Effort in tickets: large ← →
  small" below. Next to it a short text on how to use it.
- **One card per open epic on the matrix,** like a ticket card: `[@E<n> · <title>](<artifact url>#page-<id>)`, the
  status as second line. A new epic's card goes in as Claude's starting guess, logged on the epic page; the owner
  drags it. Closed and Won't do epics leave the matrix.
- **The order is the position.** Do first from top to bottom, then Plan next, then Quick win. Drop means the owner
  moves the epic to `Won't do`. Claude reads the order when it would frame or cut the next epic.
- **An epic page has the layout of a ticket page.** Title `Epic <n>: <title>`. Table rows: Status (Framing, Running,
  Closed or Won't do), Tickets (for example T26 to T30) and Source. The text holds Why, Goals, Non-goals, Constraints,
  Approaches and Open items; the comment log sits on the right.
- **Each ticket of an epic** gets an `Epic` row in its table, for example `E1`. Tickets outside an epic have none.
- **Repo mirror:** an `Epic <n>` section in the ticket mirror, above its tickets' sections.
