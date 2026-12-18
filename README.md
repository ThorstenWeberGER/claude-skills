![get-it-done: a Claude Code plugin. From idea to Done, on one shared board. The problem: long AI chats forget the plan, skip the spec and call work done without proof. The benefits: one command sets up every new project, the board holds the plan from chat to chat, nothing is Done without spec, tests and review. A small mouse holds a checked clipboard. On the right, the flow driven by Claude: 1 set up with /new-project, 2 frame the epic in question rounds, 3 spec the ticket with Done when lines, 4 check the spec with ticket-checker, 5 build with ticket-builder, 6 review with ticket-reviewer; below it the board columns Backlog, Doing, Review and Done, one card per ticket](docs/hero-banner.png)

# claude-skills

A Claude Code plugin marketplace. It holds one plugin so far: **get-it-done**.

get-it-done takes work from an idea to Done. Claude plans the work at its size, keeps every ticket on a kanban
board, builds each ticket with an agent, tests it, and has a second agent review it. You decide scope and give the
go; Claude does the rest and keeps the board current.

## Key messages

- **The board is the memory.** Plans, decisions and ticket status live on a Claude Whiteboard, not in a chat. A new
  chat reads the board and goes on where the last one stopped.
- **One command sets up a new project.** `/get-it-done:new-project` writes the rules, version 0.1, changelog,
  version test, specs, settings, board and brief. Nothing is copied by hand.
- **Nothing is Done without proof.** Every ticket has checkable "Done when" lines. A review agent passes or fails
  the build against them, with the test that proves each line.
- **Builder and reviewer are never the same agent.** A checker reads the spec cold first, a builder writes tests
  first, a reviewer checks the result. Each agent type has only the tools its job needs.
- **You stay in control of scope.** New work waits for your go. Only high-risk fixes start on their own.

## What it is useful for

| Without it | With it |
|---|---|
| A long chat forgets what was decided an hour ago | Decisions and status live on the board; each new chat starts from it |
| Every new project means copying skills and rules by hand | One plugin, one command, every project the same |
| Tickets are a title and a vague idea | Each ticket has a why, a scope, "Done when" lines and a review focus |
| An agent says "done" and nobody checked | A separate review agent passes or fails each line, with evidence |
| Versions and changelogs drift | One version step per ticket, changelog and tag in the same commit |

## What is inside

| Element | What it does |
|---|---|
| `get-it-done` (skill) | The rules: planning in rounds, the board, starting and moving tickets, fixes by risk, versions, handoffs between chats |
| `karpathy-guidelines` (skill) | Coding rules the builder follows: think first, keep it simple, change only what the ticket needs |
| `/get-it-done:new-project` (command) | Sets up a new repo and its board, then writes the brief with you |
| `get-it-done:ticket-checker` (agent) | Reads a spec cold and lists only the questions where a wrong guess would change the build |
| `get-it-done:ticket-builder` (agent) | Builds a ticket in its own worktree, tests first, one commit per ticket |
| `get-it-done:ticket-reviewer` (agent) | Checks the build against every "Done when" line and sorts findings by risk |
| `explainer.html` | The whole flow on one page for people, with who does what |

## The flow

```mermaid
flowchart LR
    A["1 Set up<br/>/new-project"] --> B["2 Frame the epic<br/>question rounds"]
    B --> C["3 Spec tickets<br/>Done when lines"]
    C --> D["4 Check spec<br/>ticket-checker"]
    D -->|"your go"| E["5 Build<br/>ticket-builder"]
    E --> F["6 Review<br/>ticket-reviewer"]
    F -->|"a line fails"| E
    F -->|"all lines hold"| G["Done<br/>version + changelog"]
```

## Install

### On claude.ai (cloud sessions)

1. Open your plugin settings and add the marketplace `ThorstenWeberGER/claude-skills`. Keep "Sync
   automatically" on.
2. Add **Get it done**. It shows "Added".

New cloud sessions load the plugin. A repo's `.claude/settings.json` does not install plugins in cloud sessions;
there, the plugin comes from your account.

### In Claude Code on your machine

```
/plugin marketplace add ThorstenWeberGER/claude-skills
/plugin install get-it-done@claude-skills
```

Restart Claude Code. To update later:

```
/plugin marketplace update claude-skills
/plugin update get-it-done@claude-skills
```

A repo set up with `/get-it-done:new-project` names this marketplace in `.claude/settings.json`, so Claude Code
offers the plugin to everyone who opens the repo.

## Start a project

In an empty repo, run:

```
/get-it-done:new-project My App
```

Claude asks what the app does, the test command, the branch and the hard rules. It writes the files and the board,
then works out the one-page brief with you. After your go on the brief, the first epic is framed in a new chat.

## Other skills it uses at some steps

These are not part of the plugin. Each ships as a plugin from its own GitHub repo. Add it on claude.ai or in Claude
Code if you like; otherwise Claude clones its repo read-only when a step needs it and reads the skill from there.

| Step | Skill | Repo | Licence |
|---|---|---|---|
| Frame | grilling | mattpocock/skills | MIT |
| Frame, cut | brainstorming, writing-plans | obra/superpowers | MIT |
| Draw | user-flow-diagram, state-machine, wireframe-spec | owl-listener/designer-skills | MIT |
| Mock, build | impeccable | pbakaus/impeccable | Apache-2.0 |
| Build | humanizer | blader/humanizer | MIT |

## Banner

`docs/hero-banner.png` is rendered from `docs/hero-banner.html` with `python docs/render_banner.py` (needs
Playwright).

## Licence

MIT, see [LICENSE](LICENSE). Except `get-it-done/skills/karpathy-guidelines/`: an unchanged copy of the skill from
[forrestchang/andrej-karpathy-skills](https://github.com/forrestchang/andrej-karpathy-skills), MIT. Its source
commit is in its `SOURCE.md`, its licence in its `LICENSE`.
