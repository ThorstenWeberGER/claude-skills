# Format: short article (half page to full page)

A standalone piece: project write-up, internal blog post, docs page, one-pager.

## Short article (half page to full page)

For a standalone piece read on its own terms. Governs layout on top of `foundations.md`'s heading and bullet rules, which still apply at sentence and list level.

| Length | Headline | Subheadings | Bullets |
|---|---|---|---|
| Half page (~150-300 words) | One, the point in miniature | None: a subhead at this length is clutter, not navigation | At most one list, and only for a genuine 3+ item parallel set |
| Full page (~400-700 words) | One | 2-4 (see the trade-off below) | Any section with 3-6 parallel items; the majority stays prose |

**Subhead count and section length trade off against each other.** Divide total length by the number of subheads you actually need, and don't force each section to hit a fixed word count independently. At 450 words, four sections run ~110 words each; at 700 words with two sections, ~350 each. Both are fine. If a section comes out thin, cut its subheading and fold it into the neighbour; never pad to reach a target.

Add a subheading when a real topic shift happens, not because the piece got long. A full-page piece on one continuous idea can run with zero subheadings; a half-page piece genuinely covering three topics can earn two.

**Genre overrides the subhead count, and the table above is written for the scanning case.** Measured across three publications, the split is sharp:

| | Subheads | Bullets | Why |
|---|---|---|---|
| **Economist, FT** (features, leaders, news) | none | none | Read start to finish. Paragraph breaks and ordinal signposting carry the structure: "There are three reasons… One is… The second reason…" |
| **Reuters** (wire copy) | yes, 5-6 words | yes, a summary block | Written to be scanned and re-cut by subscribing editors |

So decide by how the piece will be read:

- **Scanned**: docs page, internal write-up, status report, anything a reader will skim for the part they need: use the subhead counts above, and consider a summary block.
- **Read start to finish**: a narrative piece, an essay, a story-shaped update: subheads are optional and often wrong. Signpost inside the prose instead.

Getting this backwards produces the two familiar failures: a narrative chopped into administrative sections, or a reference page written as an undifferentiated wall.

**Crossheads run short: 5-6 words**, measured across four Reuters examples. Do not copy the all-caps styling, which is a wire-service convention and reads as shouting anywhere else.

**Headline:**
1. **5-10 words.** Specific enough to be informative, short enough to scan at a glance.
2. **Front-load the claim**, not a generic label. "Vendor migration slips three weeks after data bug" beats "Migration status update."
3. **It works like a miniature nut graf.** Someone who reads only the headline should know what the piece says and roughly why it matters. The headline does at article scale what the lead sentence does in `foundations.md`'s pyramid principle.

**Rule 1's range holds.** Four measured Economist headlines run **4, 8, 9 and 10 words**: median 8.5, three of four inside the 5-10 range. (An earlier version of this file over-corrected from the single 4-word outlier. Four data points put it back.)

**But a headline usually travels with a standfirst, and the pair divides the labour.** All four samples have one, at 8-13 words (median 11):

| Headline | Standfirst |
|---|---|
| Why everybody hates Palantir | Beyond America, the company risks becoming a victim of its own hype |
| A military junta is consolidating power in Iran | That is bad news for Iranians and a possible peace deal with America |
| Why the world's richest country can't defend vital infrastructure | Washington continues to move more slowly than hackers |
| The big democracy where lawmakers are mightier than the executive | A too-weak president can be a threat to democracy, too |

**The division is consistent: the headline states the fact or poses the puzzle; the standfirst delivers the "so what."** The Iran pair does it in the open, where the standfirst literally begins "That is…". Two headlines are declarative facts, two are "Why X" puzzles; in every case the standfirst supplies the implication the headline withholds.

That is the same move as the "so what?" test in `foundations.md`, promoted to page furniture.

**Two publications split the labour differently, and the choice is yours to make deliberately.** Four measured FT headlines run 7, 10, 11 and 14 words (median 10.5) against the Economist's 4-10 (median 8.5):

| | Headline does | Example |
|---|---|---|
| **Informational** (FT) | Tells the whole story. Longer. Works with no standfirst at all. | "Russian 'double-tap' attack on Ukrainian shopping mall kills at least 16" |
| **Allusive** (Economist) | Poses the puzzle or names the oddity. Shorter. **Depends** on the standfirst. | "Why everybody hates Palantir" |

Informational is the safer default, and the right one whenever the headline may travel alone: a subject line, a Slack post, a doc that gets linked without its subtitle. Allusive earns attention but fails silently when separated from its standfirst.

So:

- **One line only** (doc heading, email subject, PR title) → informational, rules 1-3 as written. That line must carry the claim, because nothing else will.
- **Headline plus standfirst** → either style works. Allusive headline takes the puzzle and the standfirst must then carry the implication in a full clause. Never let both be vague, and never write a bare-label headline with no standfirst to rescue it.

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

**Management summary.** Patterns drawn from Harvard Business Review's coverage of BLUF-style executive communication (lead with the point so a reader knows what's needed within the first 30 seconds) and Bloomberg/wire-service inverted-pyramid convention (most important fact first, supporting detail in descending order). Email-specific rules drawn from BLUF-for-email guidance on word-count caps (~125-150 words), category-tagged subject lines, and mobile-first skimming, plus the "three-sentence email" convention. Rules 6-8 (length target independent of source length, triage over flattening, preserving genuine uncertainty) came from dry-running this skill against a multi-page source analysis with competing findings, where no documented rule covered any of the three.

**Short article.** Subheading cadence and headline length generalized from short-form web-writing guidance (subheads roughly every 100-300 words; headlines around 5-10 words, front-loaded), scaled down proportionally. That source guidance addresses full blog posts of 1,500-2,500 words, and nothing found addresses sub-page pieces directly. The headline-as-nut-graf framing ties to the journalism convention cited in `foundations.md`.

All rules here are original synthesis, not reproduced source text.

**Status: partly derived from secondary sources.** HBR, Bloomberg and WSJ are paywalled or block automated fetching, so those publication-convention rules still come from write-ups *describing* them rather than analysis of published sentences. **The Economist is no longer in that group:** a full feature supplied by the user was measured directly, and the short-article subhead rule above was corrected as a result. See `foundations.md` sources for the measurements. The short-article length ratios are a proportional extrapolation, not verified against real sub-page examples. See the v2 checklist for what primary sourcing has since been substituted in.

---

**This file is not self-enforcing.** The checks described above are gated by `CHECKLIST.md`. Run it, and `check.py`, before returning any draft.
