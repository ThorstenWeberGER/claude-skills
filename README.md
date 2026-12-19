![get-it-done: a Claude Code plugin. From idea to Done, on one shared board. The problem: long AI chats forget the plan, skip the spec and call work done without proof. The benefits: one command sets up every new project, the board holds the plan from chat to chat, nothing is Done without spec, tests and review. A small mouse holds a checked clipboard. On the right, the flow driven by Claude: 1 set up with /new-project, 2 frame the epic in question rounds, 3 spec the ticket with Done when lines, 4 check the spec with ticket-checker, 5 build with ticket-builder, 6 review with ticket-reviewer; below it the board columns Backlog, Doing, Review and Done, one card per ticket](docs/hero-banner.png)

# get-it-done

A Claude Code plugin that runs small app projects on a Jira-like board, with Claude doing the work.

This repo is a plugin marketplace with two plugins: **get-it-done**, described on this page, and **linkedin-posts**, which turns your work into LinkedIn posts with carousels (see [Second plugin: linkedin-posts](#second-plugin-linkedin-posts)).

You plan, review and discuss every ticket on a Claude Whiteboard. Claude writes the tickets, builds them, tests them and keeps the board current. You need no Jira and no other tool.

## Why I built it

I wanted to know if Claude Code can run agile development on its own board. This plugin is the proof of concept, and it works.

These were my goals:

1. See where every ticket stands. The board shows what is in planning, in progress, in review and done, one card per ticket.
2. Inspect what the AI planned. Each ticket has its own page on the board. It shows why the ticket exists, what is in scope, and the checks that prove it is done.
3. Discuss a ticket where it lives. You comment on the ticket page and send the comment to Claude. Claude answers in the same thread and writes the decision into the ticket.
4. Keep the project's state between chats. A long chat gets slow and forgets. A new chat should pick up exactly where the last one stopped.
5. Use nothing but Claude. No Jira, no project tool, no copied files.

The Whiteboard is the heart of it. It is the place where you and Claude look at the same plan.

get-it-done is free to use under the MIT licence.

## How Claude keeps the state

Claude keeps the project's memory on the board, not in the chat. Four things make that work.

- **A "State and decisions" page.** It says what is true today: the version, the branches, what runs where. It also lists the decisions not to reopen, each with who decided and when. Every new chat reads this page first.
- **A page for each ticket.** It holds the ticket's status, its definition, the decisions made about it and a dated log of what happened.
- **An Epics page.** Each epic, a feature of several tickets, has its own page: why, goals, non-goals and the tickets that build it. Its folder is its status: Open, Closed or Won't do. A priority matrix on the Epics page sorts the open epics by business value and effort.
- **A handoff at the end of each chat.** When a phase changes, when the chat has grown (five tickets Done, or the chat was summarised once), or when you ask for another epic or a set of tickets, Claude asks to open a new chat. On yes it writes what the next chat should do into the State page, with a starter sentence. In Claude Code on the web it starts the new chat with that sentence itself. Elsewhere you paste the sentence into a new chat.

The code repository keeps a copy of the ticket status in a file. The board always wins if the two differ.

## How a ticket gets done

Each ticket goes through the same steps. You give the go once the plan is clear; Claude does the rest.

```mermaid
flowchart LR
    A["1 Set up<br/>new project"] --> B["2 Plan the epic<br/>questions in rounds"]
    B --> C["3 Write tickets<br/>with checks for done"]
    C --> D["4 Check the ticket<br/>checker agent"]
    D -->|"your go"| E["5 Build<br/>builder agent"]
    E --> F["6 Review<br/>reviewer agent"]
    F -->|"a check fails"| E
    F -->|"all checks pass"| G["Done<br/>new version"]
```

Three agents share the work, so no agent judges its own result.

- The checker reads a ticket cold and lists the questions a builder would have to guess.
- The builder writes the tests first, then the code.
- The reviewer checks the result against every "done when" line and reports what fails.

Every finished ticket that changes the app raises its version by one step and adds a line to the changelog.

## What you get

The plugin contains six parts.

| Part | What it does for you |
|---|---|
| Skill `get-it-done` | The rules Claude follows for planning, the board and delivery |
| Skill `karpathy-guidelines` | Coding rules for the builder: think first, keep it simple, change only what the ticket needs |
| Command `/get-it-done:new-project` | Sets up a new project with its rules, version, changelog, board and a one-page brief |
| Agent `ticket-checker` | Finds open questions in a ticket before anyone builds it |
| Agent `ticket-builder` | Builds one ticket, tests first |
| Agent `ticket-reviewer` | Passes or fails the build against the ticket |

A one-page explainer of the whole flow is in `get-it-done/skills/get-it-done/explainer.html`. Open it in a browser.

## Install

You install a plugin once. After that, every new project uses it.

### On claude.ai

Use this for Claude Code sessions in the cloud.

1. Open your plugin settings on claude.ai.
2. Add the marketplace `ThorstenWeberGER/claude-skills`. Leave "Sync automatically" on.
3. Add **Get it done**, and **linkedin-posts** if you want it. Each then shows "Added".

New cloud sessions load the plugin from your account.

### On your computer

Use this for Claude Code on your own machine.

1. Run these two commands in Claude Code:

   ```
   /plugin marketplace add ThorstenWeberGER/claude-skills
   /plugin install get-it-done@claude-skills
   ```

   For linkedin-posts, also run `/plugin install linkedin-posts@claude-skills`.

2. Restart Claude Code.

To update later, run `/plugin marketplace update claude-skills`, then `/plugin update get-it-done@claude-skills`.

## Start a project

Open an empty repository and run:

```
/get-it-done:new-project My App
```

Claude asks a few questions: what the app does, how to run its tests, and which rules it must never break. Then it writes the project files and creates the board. Last, it writes a one-page brief with you. Once you approve the brief, Claude plans the first epic in a new chat.

## Skills from other authors

At some steps Claude uses skills from other authors. They are not part of this plugin. If one is missing, Claude downloads it for that step and reads it from there.

| Step | Skill | Author's repository | Licence |
|---|---|---|---|
| Plan | grilling | mattpocock/skills | MIT |
| Plan, write tickets | brainstorming, writing-plans | obra/superpowers | MIT |
| Sketch screens and flows | user-flow-diagram, state-machine, wireframe-spec | owl-listener/designer-skills | MIT |
| Design screens | impeccable | pbakaus/impeccable | Apache-2.0 |
| Write texts | humanizer | blader/humanizer | MIT |

## Second plugin: linkedin-posts

`linkedin-posts` turns your work into LinkedIn posts with PDF carousels. It holds the tools; your own repo holds the
results.

| Part | What it does for you |
|---|---|
| Command `/linkedin-posts:new-post` | Seven steps with a stop after each: ideas, full drafts, an editor review, a ChatGPT round, a fact check, the carousel and the commit |
| Skill `clear-writing` | Writing rules for readers outside the field, the author's LinkedIn voice, patterns that sound machine-made, and an editor review with a LinkedIn editor prompt |
| Skill `carousel` | The Night Desk Coral design system and the builder: 1080 × 1350 px PDF pages from a pages file |

Your posts repo needs two things: `source/pages.py` (the carousel pages, your name and title) and `posts/` (your
earlier posts). The author's voice profile ships with `clear-writing` in `voice.md`; replace it to write in yours. To install the plugin, see [Install](#install). A one-page explainer of
the steps is in `linkedin-posts/skills/new-post/explainer.html`. Open it in a browser.

## Banner

The banner at the top is `docs/hero-banner.png`. To change it, edit `docs/hero-banner.html` and run `python docs/render_banner.py`. That script needs Playwright.

## Licence

MIT, see [LICENSE](LICENSE). One exception: `get-it-done/skills/karpathy-guidelines/` is an unchanged copy of the skill by forrestchang, from [forrestchang/andrej-karpathy-skills](https://github.com/forrestchang/andrej-karpathy-skills), also MIT. Its source and licence sit next to it.
