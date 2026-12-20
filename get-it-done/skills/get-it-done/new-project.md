# Set up a new project

Run by `/get-it-done:new-project` when the owner starts a new product (planning.md, "A new product"). The result is a repo that runs this skill from
its first ticket: its rules in `CLAUDE.md`, version 0.1, a changelog, a version test, a board and a brief for the
owner's go. Claude creates a repo only when the owner asks.

## 1. Ask first

One message with the questions the conversation has not answered yet. Each answer fills a placeholder in
`templates/CLAUDE.md`. A placeholder with a hint, `{{NAME: hint}}`, is replaced whole, braces and hint included; when
the answer is "none", delete its line. Every `templates/` path below is in the skill's folder, which `SKILL.md` names.

| Question | Fills |
|---|---|
| The app's name, and the repo's if it differs | `{{APP}}`, `{{TAG_PREFIX}}` (short, lowercase, for example `my-app`) |
| What it does and for whom, in one line | `{{PURPOSE}}` |
| Language, the test command and the parallel full-suite command | `{{TEST_COMMAND}}`, `{{FULL_SUITE_COMMAND}}` |
| The branch work goes to | `{{BRANCH}}` |
| Hard rules: systems only the owner touches and where, data never shown, who approves a deploy, files never committed | `{{HARD_RULES}}` |
| The owner's reply-style skill, if any | `{{REPLY_SKILL}}` |
| A skill that coaches the owner step by step, if any | `{{COACH_SKILL}}` |

## 2. The repo

- **Create it only when the owner asks,** private, for example `gh api user/repos -f name=<repo> -F private=true`.
  Or use the empty repo the owner names.
- **Work on the branch the owner named.** Everything below goes in one commit at the end.

## 3. Turn the plugin on

- **Write `.claude/settings.json`** from `templates/settings.json`. It names this plugin's marketplace and turns the
  plugin on, so everyone who opens the repo in Claude Code on a laptop is offered it. A claude.ai cloud session ignores
  this file and loads plugins from the person's account: there, each person adds the marketplace once.
- **Copy no skill and no agent.** They come from the plugin: the skill, the three agent types
  (`get-it-done:ticket-builder`, `get-it-done:ticket-checker`, `get-it-done:ticket-reviewer`) and the skill
  `karpathy-guidelines`. The owner's reply-style skill, if named, comes from where the owner keeps it.
- **The skill stays the same in every repo.** The repo's own facts (the board, its rules, its commands) go in
  `CLAUDE.md`, never into a skill.

## 4. Write the files

| Template | Becomes | Fill in |
|---|---|---|
| `templates/CLAUDE.md` | `CLAUDE.md` | Every placeholder from step 1. The board ids come in step 5. |
| `templates/VERSION` | `VERSION` | Nothing, it says 0.1. |
| `templates/CHANGELOG.md` | `CHANGELOG.md` | `{{DATE}}` (today, `YYYY-MM-DD`) and `{{APP}}`. |
| `templates/test_version.py` | `tests/test_version.py` | Nothing in Python. Another language: the same two checks in its test tool. |
| `templates/specs.md` | `docs/specs.md` | Nothing; tickets come with the first epic. |
| `templates/settings.json` | `.claude/settings.json` | Nothing. Merge it into the file if one exists. |
| `templates/gitignore` | `.gitignore` | Add the language's build and cache folders if it is not Python. |

- **A rule that does not fit gets changed, not dropped.** For example a repo without worktrees: say where builders
  work instead. Tell the owner each change.
- **The version on screen comes later.** When the app gets its first screen, it shows the version, and the version
  test checks it there too.

## 5. The board

- **Create it** as in board.md "Creating a new board", titled "<App> tickets".
- **Write `templates/board-skeleton.json` in one batch write,** with `{{APP}}` and `{{URL}}` (the board's link)
  filled in, and `{{DATE}}` and `{{BRANCH}}`. It holds the kanban with its six folders, the `Brief` page, the `Epics`
  page with its folders Open, Closed and Won't do and the empty priority matrix ("Epics on the board"), and the page
  `State and decisions` with the first state rows and the rules as the first decision ("State and decisions").
- **Record the link and every page id** in `CLAUDE.md`, section "Board".

## 6. The brief

- **Write it with the owner,** in rounds as in planning.md "Asking in rounds", with the parts of "A new product": the problem and who has it,
  why now, one measure of success (the finish line, planning.md "A finish line per phase"), what is out, the riskiest unknown, the first usable slice, and "Later" with one
  line per later epic.
- **Put it in two places:** `docs/brief.md` and the board's `Brief` page.
- **The owner gives the go on the brief.** No epic is framed before it.

## 7. Check, commit, push

- **No placeholder left:** `grep -rn "{{" CLAUDE.md CHANGELOG.md docs/` prints nothing.
- **The version test passes:** run the test command on `tests/test_version.py`.
- **One commit,** for example `Set up <app>: rules, version 0.1, board, brief`, then push the branch.
- **Tag it** `<tag prefix>-v0.1`. If the session may not push tags, give the owner the commit hash and the commands.
- **Report to the owner:** the board link, the brief, the rules you changed in step 4, and the question for the go on
  the brief. After the go, the first epic is framed in a new chat: the State page row `Next` holds its starter
  sentence (skill `get-it-done`, "Chats and handoffs").
