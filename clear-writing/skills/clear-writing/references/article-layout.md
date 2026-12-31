# Article layout: headline, subheads, bullets

Use this on top of a format when a text is half a page to a full page. It is not a format of its own.

## Short article (half page to full page)

For a standalone piece read on its own terms. Governs layout on top of `foundations.md`'s heading and bullet rules, which still apply at sentence and list level.

| Length | Headline | Subheadings | Bullets |
|---|---|---|---|
| Half page (~150-300 words) | One, the point in miniature | None: a subhead at this length is clutter, not navigation | At most one list, and only for a genuine 3+ item parallel set |
| Full page (~400-700 words) | One | 2-4 (see the trade-off below) | Any section with 3-6 parallel items; the majority stays prose |

**Subhead count and section length trade off against each other.** Divide total length by the number of subheads you actually need, and don't force each section to hit a fixed word count independently. At 450 words, four sections run ~110 words each; at 700 words with two sections, ~350 each. Both are fine. If a section comes out thin, cut its subheading and fold it into the neighbour; never pad to reach a target.

Add a subheading when a real topic shift happens, not because the piece got long. A full-page piece on one continuous idea can run with zero subheadings; a half-page piece genuinely covering three topics can earn two.

**How it will be read decides the subheads.**

- **Scanned** (docs page, internal write-up, status report): use the subhead counts above, and consider a summary block.
- **Read start to finish** (narrative, essay): subheads are optional and often wrong. Signpost inside the prose instead.

**Subheads run short: 5-6 words.** A chosen voice does not change these layout rules.

**Headline:**
1. **5-10 words.** Specific enough to be informative, short enough to scan at a glance.
2. **Front-load the claim**, not a generic label. "Vendor migration slips three weeks after data bug" beats "Migration status update."
3. **It works like a miniature nut graf.** Someone who reads only the headline should know what the piece says and roughly why it matters. The headline does at article scale what the lead sentence does in `foundations.md`'s pyramid principle.

**Pick the headline type by where it travels.**

- **One line only** (doc heading, email subject, PR title): informational. That line must carry the claim.
- **Headline plus standfirst** (a second line under the headline): the headline may pose a puzzle. The standfirst then says why it matters, in a full clause.

**Subheadings** (full-page only):
1. **One per genuine topic shift.** A section under ~40 words means the subheading isn't earning its place.
2. **Each previews its section.** A reader decides whether to read on from the subhead alone.
3. **One heading level only.** Sub-subheadings under a page mean the piece should be split or the sections are sliced too finely.

**Bullets vs. prose:**
1. **Same 3-6 item cap as `foundations.md`.** At half-page length one list is usually all the piece needs; don't add a second for variety.
2. **Open and close on prose.** The opening paragraph (carrying the point) and the closing line (takeaway or ask) are never bulleted. Bullets are for the scannable middle, not the frame.

**Skeletons:**
> **Half page:** Headline → paragraph opening with the point → one or two supporting paragraphs (optionally one short list) → stop. No closing subhead.
>
> **Full page:** Headline → opening paragraph with the point → 2-4 subheaded sections sized by the trade-off above, prose with bullets where a section has a real parallel list → short prose closing paragraph with the takeaway or ask.

---

## Sources

**Short article.** Subheading cadence and headline length generalized from short-form web-writing guidance (subheads roughly every 100-300 words; headlines around 5-10 words, front-loaded), scaled down proportionally. That source guidance addresses full blog posts of 1,500-2,500 words, and nothing found addresses sub-page pieces directly. The headline-as-nut-graf framing ties to the journalism convention cited in `foundations.md`.

All rules here are original synthesis, not reproduced source text.

**Status:** based on general web-writing guidance. The length ratios are a proportional guess, not checked against real short pages. Headline counts from measured publications are in `../voices/en/`.

---

**This file is not self-enforcing.** The checks described above are gated by `CHECKLIST.md`. Run it, and `check.py`, before returning any draft.
