# Get it done · Board: pages, cards and tickets

Part of the skill `get-it-done`. The core rules and the index of all sections are in [SKILL.md](SKILL.md).

## Page structure

Pages nest through the `parent` field in the board's `board/pages` document.

| Page | Parent | Holds |
|---|---|---|
| `Tickets` | none | The kanban: title, description, six column sections, one card per ticket |
| `Backlog`, `Doing`, `Review`, `Blocked`, `Done`, `Won't do` | `Tickets` | One folder page per column: a title and one line, for example "Tickets being built now, one page each. Their cards are in the Doing column on [@Tickets](…)." |
| `T<n> · <title>` | the folder of its column | The ticket's spec and discussion |
| `Brief` | none | A product board only: the one-page product brief (see "Planning new work") |
| `Epics` | `Tickets` | The priority matrix of the open epics; created at the setup |
| `Open`, `Closed`, `Won't do` | `Epics` | One folder page per epic status: a title and one line |
| `E<n> · <title>` | the folder of its status | The epic's frame, its tickets and its discussion |
| `State and decisions` | none | First in the page list, created at the setup: what runs where today and the decisions not to reopen (see "State and decisions") |

The page list mirrors the kanban: a ticket page sits in the folder of the column its card is in. A folder may be empty.

## Creating a new board

1. **Find the Whiteboard type.** With the Artifact tool: `quickstart`, or `list` with scope `types`. On an artifact server with its own tools: `guide`, `list_types`, `describe_type`. Read the type's instructions for the element fields and how pages work.
2. **Create the artifact** from the type's `type_url` (or `create_from_type`), titled after the project, for example "<Project> tickets".
3. **Write the skeleton in one batch write** (`ArtifactData` with action `batch`, or `db_write`); every op is a `set`, since the documents are new: [`templates/board-skeleton.json`](templates/board-skeleton.json), with
   `{{APP}}` and `{{URL}}` filled in. It holds:
   - `board/pages`: `Tickets` (no parent), then `Backlog`, `Doing`, `Review`, `Blocked`, `Done`, `Won't do` with parent `Tickets`, `at` in that order.
   - On `Tickets`: the title, the description and the six column sections, as in "The kanban page".
   - On each folder page: a title at (0, 0), `size: "title"`, and one line at (0, 76), `size: "body"`, `wrap: 900`.
   - `Brief`, and `Epics` with its folders `Open`, `Closed`, `Won't do` and the empty priority matrix, as in
     "Epics on the board".
   - `State and decisions` with its first rows, as in "State and decisions". Fill in `{{DATE}}` and `{{BRANCH}}` too.
4. **Add the tickets** one by one, as in "Adding a ticket".
5. **Give the owner the link** and record it in the repo's `CLAUDE.md`, section "Board", as in "Where the board is".

The six folder lines:

| Folder | Line |
|---|---|
| Backlog | The ordered queue of specced tickets, one page each: the top one starts next once what it needs is Done. Their cards are in the Backlog column on [@Tickets](…). |
| Doing | Tickets being built now, one page each. Their cards are in the Doing column on [@Tickets](…). |
| Review | Tickets that a review agent checks now, one page each. Their cards are in the Review column on [@Tickets](…). |
| Blocked | Tickets that cannot go on until someone acts, for example the owner answers a question, one page each. Their cards are in the Blocked column on [@Tickets](…). |
| Done | The finished tickets, one page each. Their cards stay in the Done column on [@Tickets](…). |
| Won't do | Findings Claude decided not to fix because their risk is low, one page each with the reason and the rule that names the exception. Their cards stay in the Won't do column on [@Tickets](…). Move one back to Backlog to have it built. |

## The kanban page

- **Six columns, and the column is the status.** Backlog, Doing, Review, Blocked, Done, Won't do. Each is a `container` element (a section) with the column name as its text.
- **Column geometry.** All columns at `y: 200`. Width 268, gap 24: `x` 0, 292, 584, 876, 1168, 1704. Done is 512 wide, so its cards sit two per row; Won't do follows it.
- **Column height grows with the longest column.** `h = 24 + rows × 124`, with at least 644. Set every column to the same height.
- **One card per ticket.** A `shape`, `kind: "rounded"`, `color: "gray"`, `size: "body"`, `textAlign: "left"`, 220 × 100.
- **Card position.** `x = column x + 24` (Done: also `+ 268` for the second card of a row). `y = 224 + row × 124`, row counted from 0.
- **The card text is a page mention with the title.** `[@T<n> · <title>](<artifact url>#page-<page id>)`. A click on it opens the ticket page. The artifact url is the board's `https://claude.ai/artifact/<id>` link. A blocked card has a second line naming who must act (see "When a ticket is blocked").
- **Title and description on top.** Title text at (0, 0), `size: "title"`. Description at (0, 76), `size: "body"`, `wrap: 1400`. It says how to read the board: click a title to open the ticket; the column is the status; in the page list each ticket page sits in the folder of its column; comment on a ticket page to send a question to Claude.
- **No colours on the kanban.** Cards are gray. Status is shown by the column alone.

## A ticket page

| Element | Position | Settings |
|---|---|---|
| `Back to [@Tickets](<artifact url>#page-<tickets id>)` | (0, 0) | `size: "body"` |
| Title `**Ticket <n> spec: <title>**` | (0, 48) | `size: "body"`, bold, `wrap: 420` |
| Table: Status, Needs, Decided or Open question | (0, 130) | two columns, `cols: {c1: {at: 1, w: 130}, c2: {at: 2, w: 290}}` |
| Spec text | (0, 280) | `size: "body"`, `wrap: 420` |
| `Comments` | (520, 130) | `size: "large"` |
| Comment log text | (520, 180) | `size: "body"`, `wrap: 420` |

- **The title stays small and short.** Never `size: "large"` for a ticket title: a long title runs into the table below. It may use at most two lines; shorten it if it needs more. The page sizes: page titles (Backlog, Doing, Review, Done) `title`, the ticket title `body` bold, the `Comments` heading `large`, spec and comments `body` with `wrap: 420`.
- **The spec text has five parts.** `**Why**`, `**Decided**`, `**Build**`, `**Done when**`, `**Review focus**`. Short sentences, business words. What each part must hold, the check before the go, a skeleton and an example: [`templates/ticket.md`](templates/ticket.md).
- **Review focus: what the Done-when lines do not name.** 3 to 5 states or inputs the ticket touches that no `Done when` line mentions, most likely first, each with what a user would expect. For example "while a round still runs: the setup waits" or "a change of the view file alone: the texts of a change". Each line gets a test in the build. "None found" means you checked.
- **The comment log is one text element.** Each entry is a paragraph: `17 Dec 2026, Review agent: <finding>`. New entries go at the end.
- **Every decision made without asking is a ruling.** Claude or a builder agent decided something the spec left open: log it as `17 Dec 2026, Claude: Ruling: <what>. Why: <reason>. If wrong: <what it costs to undo>.` Builder briefs ask for rulings in this form, and Claude copies them into the log when it merges. The owner reads them and can overturn any.
- **Use roles, not names.** Write owner, Claude, Review agent. Never a person's name.
- **Table rows are `rows: {r1: {at: 1, c1: "Status", c2: "Review"}, ...}`.** The Status row is always `r1`.

## Adding a ticket

1. Read `board/pages` and the elements of the Tickets page.
2. Add the page `T<n> · <title>` under the folder of its column, with `at` above the highest `at` of the ticket pages.
3. Add the page's six elements and the card, in one `db_write`. New element ids are `e<N>`, above the highest id in use.
4. Put the card in Backlog at its place in the order, in Doing if it starts now, in Blocked if someone must act first, or in Won't do for a low-risk finding Claude decided not to fix. Grow the columns if the card does not fit.
5. Update the count in the Tickets description ("Eleven tickets …").

## Discussion on a ticket

- **The owner comments on a ticket page and sends it to Claude.** Read the comment, then answer with a reply to that comment.
- **A decision from the discussion goes into the spec.** Change the `Decided` part of the spec text and the `Decided` row. Add an entry to the comment log.
- **A change of scope is a new ticket.** Do not grow a ticket in review.

## Owner cards

All open work is on the board, also the steps only the owner can do, for example on a laptop with production access
Claude must not use. No separate plan or next-steps file.

- **An owner card is a ticket with the next number.** The card's second line names who acts and where, for example
  `Owner · laptop`.
- **Its page has a Who row and three parts:** `**Why**`, `**Steps**` (what to press or run, one line each) and
  `**Done when**`. No Build and no Review focus: no agent builds or reviews it. The Who row says `Owner`, or
  `Owner and Claude` for a step done together in one session.
- **It moves Backlog → Doing → Done** when the owner says it started or is done. Claude moves it and logs the
  owner's words. It skips Review, and the gate counts it as Done like any ticket.
- **Not blocked while it waits.** An owner card in Backlog is the owner's queue. A ticket that needs it names it in
  its Needs row and waits in Backlog too.
- **Claude names the next owner card** in each report while one is open, with the step to take.
