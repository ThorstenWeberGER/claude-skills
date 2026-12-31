# How the publication voices were measured

Read this only when a publication voice is asked for.

## What voice is made of

Shape is measurable in one pass. Voice turns out to be six things, and each is recorded per publication below:

1. **The opening move.** What sentence one does before it does anything else.
2. **The signature move.** The device you would notice if it were missing.
3. **Register.** Which words the outlet reaches for, including the ones our own anti-slop list bans.
4. **Punctuation signature.** Dashes, semicolons, fragments, and their rates.
5. **Attribution.** How a claim is sourced, and what happens when it cannot be.
6. **Refusals.** What the outlet never does, which is as diagnostic as what it does.

## Evidence grading, and why it is on every rule

Every rule below carries a grade, because voice rules are far more tempting to invent than shape rules:

| Grade | Meaning | How to use it |
|---|---|---|
| **measured** | counted across the whole sample | Follow it. Enforceable |
| **recorded** | a verbatim fragment captured from the sample, n=1 | Imitate the *move*, never the wording. One instance does not prove a habit, and counting the HBR sample demoted one such rule from house signature to 1 of 5 |
| **inferred** | reasoned from a measured fact, not observed directly | Weakest. Say so if a draft leans on it |

Nothing here is graded higher than the evidence supports. Where a publication's voice feature was never captured, the row says **not captured** rather than guessing.


## The same fact in four voices

One fact: a routing fault in a support platform doubled response times, and the fix is a one-week patch now with a rewrite next quarter.

| Voice | Opens with | Because |
|---|---|---|
| **Economist** | "When a contractor leaves, the code stays. Usually nobody notices." then the fault | Concrete anchor first, general point by sentence 5 |
| **FT** | "Support platform routing fault doubles response times to 9.6 hours" as the headline, lead does not withhold | Headline tells the whole story |
| **Reuters** | Four summary bullets, then a 30-word lead packing fault, effect, period and cause | Written to be scanned and re-cut |
| **HBR** | "The platform did not fail. The rules nobody owns did." | Names the wrong diagnosis, then corrects it |

Full worked drafts live in `tests/fixtures/voice-*.md`, each passing its own profile and failing at least one other.

## What is enforced, and what is not

`check.py --house NAME` checks the measurable half of the voice:

| Enforced | How |
|---|---|
| Punctuation signature | dash rate, semicolon rate per profile |
| Subhead and bullet policy | presence or absence per profile |
| Sentence median | prose sentences only, excluding bullets and headings |
| Headline length and type | word count, plus whether it opens allusively |
| Economist lowercase acronyms | a glossed acronym used bare in caps afterwards reviews |
| Reuters attribution | an attribution phrase must appear |
| Reuters spelling | British forms review under the Reuters profile |
| HBR register density | the management words must appear, and stay near 1 per 700 |
| HBR antithetical dek | a two-sentence dek where the second corrects the first |

**Not enforced, and not enforceable by counting:** wit, the quality of a concrete anchor, whether a rhetorical question sits at a real hinge, whether an antithesis names two genuinely different diagnoses. Those are judgment, and `CHECKLIST.md` step 4 carries them.

## The limit that does not go away

These profiles were built from 25,000 words of one sample per publication, and the voice features are thinner evidence than the shape features: several are n=1 verbatim fragments, graded as such above. **Imitating a recorded move is legitimate; reproducing a recorded sentence is not.** No fragment quoted in this file should appear in a draft.

A voice profile also cannot supply what these publications actually have: editors, house training, and in the Economist's case a century of accumulated habit. What it can supply is the opening move, the punctuation, the register band and the refusals, which is most of what a reader uses to place a piece.
