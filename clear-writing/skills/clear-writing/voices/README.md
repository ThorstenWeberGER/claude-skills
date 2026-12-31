# Voices: how it sounds

A voice sets words, sentence building, sentence length, humour and suspense. A format (`../formats/README.md`) sets the parts, order and length. Pick one of each.

**Priority.** The format wins on structure. The voice wins on wording. The user's fixed bans (`references/DONTS.md`, `inputs/voice-sample.md`, no em dashes) always win.

**Default.** If the user names no voice, use `en/own.md`.

**Draft voices** have fewer than three texts behind them. Say so when one is used.

## English (`en/`)

| Voice | File | Based on |
|---|---|---|
| Your own | `own.md` | short notes, plus your wishes (draft) |
| The Economist | `economist.md` | 9 excerpts, 6 articles, 1 newsletter |
| Financial Times | `ft.md` | 6 articles |
| Reuters | `reuters.md` | 10 articles |
| Harvard Business Review | `hbr.md` | 5 articles |
| Psyche | `psyche.md` | 3 articles |
| Longreads | `longreads.md` | 3 pieces |
| IBM Think | `ibm-think.md` | 3 articles |
| The Pragmatic Engineer | `pragmatic-engineer.md` | 2 texts (draft) |
| Boris Cherny | `boris-cherny.md` | 4 blog posts |

`check.py --house economist|ft|reuters|hbr` checks what can be counted for those four. Add `--format NAME` so the format decides bullets and subheads. See `choosing-a-publication.md` and `publication-method.md`.

A new voice is one new file and one row here. Another language gets its own folder next to `en/`.
