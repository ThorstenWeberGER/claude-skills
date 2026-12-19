# Night Desk Coral

The visual style for LinkedIn images and carousels. Open `night-desk-coral.html` in this folder in a browser for the full sheet, or see `night-desk-coral.png`.

A newspaper column set inside a code editor: bright lime carries the message of each headline, warm coral marks one or two supporting words, terminal symbols give the rows a rhythm.

## Colours

| Name | Hex | Job |
|---|---|---|
| Ground | `#0F110E` | Page background |
| Paper white | `#ECEAE2` | Text |
| Lime | `#C8F03C` | Headline key words; the block on title pages |
| Coral | `#FF8A65` | 1 to 2 supporting words, values or row labels per page |
| Coral dark | `#B0563C` | Filled shapes: bars, kanban Done cards |
| Ash | `#8A8C82` | Notes, labels, page numbers |
| Panel | `#1B1E19` | Boxes for data lines and quotes |

## Fonts

- **Fraunces** (Google Fonts): headlines 600, body 400, quotes italic.
- **JetBrains Mono** (Google Fonts): labels, symbols, data lines, footer. Write arrows as `->`: the font draws them as an arrow and has no `→`.

## Colour order

1. **Title page only:** the hook word on a lime block with dark text. It stops the scroll.
2. **Every headline:** the key phrase in lime text. It is the message of the page.
3. **Content:** one or two words, values or row labels in coral. They support the headline.

## Terminal symbols

One symbol before each row label, light grey; coral when the row is highlighted. All symbols are in JetBrains Mono.

| Symbol | Label | Symbol | Label |
|---|---|---|---|
| `?` | CHECK | `◆` | STATE |
| `{}` | BUILD | `->` | HANDOFF, RESUME |
| `✓✓` | REVIEW | `$` | START |
| `▸` | DECIDE | `!` | FIX NOW |
| `#` | PLAN, FEATURE | `>>` | SORT |
| `×` | RESET | `…` | WAIT |
| `[]` | CARD | `//` | LOG |
| `@` | ROLES, SHARE | | |

## Diagrams

Only where the content has a real fact or number, at most one per page:

- **Flow:** boxes joined by `->`, for example build -> review × -> fix + new check -> review -> done. A failed step gets a coral border.
- **Bar:** a proportion, for example chat history re-read >99% (coral dark) against new work <1% (white sliver).
- **Kanban strip:** columns with empty cards; Done cards in coral dark.

## Rules

- Lime for the message, coral for the support, white for the rest.
- Never lime in the content. Never more than two coral spots per page.
- No stock icons, glow, gradients, emoji or photos.
- Carousel pages are 1080 × 1350 px (4:5). Footer: name · title on the left, page count on the right.
