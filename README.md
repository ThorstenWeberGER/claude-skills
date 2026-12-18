# claude-skills

A Claude Code plugin marketplace. It holds one plugin so far.

## get-it-done

Takes work from idea to Done: plan a product, epic or ticket, keep the tickets on a kanban board on a Claude
Whiteboard, and deliver them with builder and review agents, tests and versions.

It brings:

- the skill `karpathy-guidelines`, which the builder follows for code;
- the skill `get-it-done` (core rules, step files, templates and an explainer page, `explainer.html`);
- three agent types: `get-it-done:ticket-builder`, `get-it-done:ticket-checker`, `get-it-done:ticket-reviewer`;
- the command `/get-it-done:new-project`, which sets up a new repo: `CLAUDE.md`, version 0.1, changelog, version
  test, specs, `.claude/settings.json`, the board and the brief.

### Install on claude.ai (cloud sessions)

Add the marketplace `ThorstenWeberGER/claude-skills` and install `get-it-done`. New cloud sessions load it. A repo's
`.claude/settings.json` does not install plugins in cloud sessions.

### Install in Claude Code on a laptop

```
/plugin marketplace add ThorstenWeberGER/claude-skills
/plugin install get-it-done@claude-skills
```

A repo set up with `/get-it-done:new-project` lists this marketplace in `.claude/settings.json`, so Claude Code offers
the plugin to everyone who opens it.

### Other skills it uses at some steps

Each ships as a plugin from its own GitHub repo; install it when the step needs it. All are MIT, except impeccable
(Apache-2.0).

| Step | Skill | Repo |
|---|---|---|
| Frame | grilling | mattpocock/skills |
| Frame, cut | brainstorming, writing-plans | obra/superpowers |
| Draw | user-flow-diagram, state-machine, wireframe-spec | owl-listener/designer-skills |
| Mock, build | impeccable | pbakaus/impeccable |
| Build | humanizer | blader/humanizer |

## karpathy-guidelines

The skill in `get-it-done/skills/karpathy-guidelines/` is an unchanged copy of the skill from [forrestchang/andrej-karpathy-skills](https://github.com/forrestchang/andrej-karpathy-skills),
MIT. The commit it was copied from is in its `SOURCE.md`, its licence in its `LICENSE`.

## Licence

MIT, see [LICENSE](LICENSE), except `get-it-done/skills/karpathy-guidelines/` (MIT, forrestchang).
