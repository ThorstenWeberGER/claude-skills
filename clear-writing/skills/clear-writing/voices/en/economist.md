# Voice: Economist

> A voice sets words, sentences and tone. Where this file also gives headlines, subheads or bullets, use them only if the chosen format leaves that open.

## Economist

*Six full articles, 5,286 words, 269 sentences: two political reports, a business analysis, a business news piece, a data-journalism explainer and a news-brief roundup. Plus the nine excerpts behind `voices/choosing-a-publication.md`.*

**Full articles, not excerpts, and that changes the strongest claim in this project.** The nine-excerpt sample produced "zero subheadings and zero bullets in all nine", labelled the dataset's most consistent result. It was measured on excerpts. Full articles carry crossheads.

| Measure | From excerpts | From six full articles |
|---|---|---|
| Sentence median | 13-26 by register | **16-23**, pooled 19 |
| Over 25 words | 20% | **23%**, range 8-36% |
| Em dashes | 1 per 348, absent from 6 of 9 | **zero in all six** |
| Semicolons | about 1 per excerpt | 0-2 per article |
| Headline words | 4, 8, 9, 10 | **7, 8, 9, 10, 10**, median 9. Confirmed |
| Subheads | none, in any excerpt | **crossheads in 2 of 5 articles** |

### The devices, counted

**The standfirst turns against the headline. (measured, 4 of 5)** The headline states; the standfirst adds the qualification that makes the piece worth reading. Two open on *But*. One appends *, too*. One runs a *just as* symmetry between two parties. The exception is the data-journalism piece, whose standfirst is a bare number. So this is where the argument's tension lives, not in the headline.

**A short flat sentence lands early. (measured, 4 of 6)** Three to six words, inside the opening paragraph, doing the work a long sentence set up: *The market shrugged.* *And so he swiftly sidestepped it.* *Which is in Munich.* One article opens on one outright: *Mark Carney is governing through paradox.* The effect is deadpan rather than punchy, and it is the clearest single marker of this voice.

**Crossheads, where they appear, are 3-4 words and allusive. (measured, 2 of 2 articles that use them)** *How to spend it* borrows an FT magazine title. *Can't touch this* is an MC Hammer joke. *Stoppable force, movable object* inverts the immovable-object cliché. Three of three are a joke or a reference, none is a navigation label. The data-journalism piece is the exception that proves the split: its one crosshead is *Methodology*, purely functional.

So the honest rule is **register-dependent, not absent**: news briefs carry none, reports and analysis carry two or three allusive ones, data journalism carries functional labels.

**Enumeration stays in prose.** (measured, from the excerpt sample) *There are three reasons… One is… The second reason… The third reason…* across three paragraphs, with no list. Confirmed by the absence of a single bullet in any of the six full articles.

**The institutional "we" is gated to data journalism. (measured, 14 hits in one article, 0-4 in the other five)** *The Economist has parsed all of these new rules, line by line.* *We find that…* *Our calculations are based on…* Plus a full Methodology section naming the paper the method comes from. In reports and analysis the publication is invisible; in data journalism it becomes the actor and shows its working.

**Register.** Acronyms glossed once then used bare and **lowercase**: `irgc`, `afd`, `llms`, `oecd`. (measured) Numeric density is genre-calibrated: 3.0 figures per 100 words in news against 0.4 in a Leader. (measured)

**Attribution.** Named sources arrive with an institution and a one-clause gloss: an economist at a named university, the boss of a named polling firm. Claims are hedged with *may*, *might*, *reportedly*, *is expected to*. (recorded across the six; not counted per article, so treat the pattern and not a rate.)

**Refusals.** No bullets, in any of six full articles or nine excerpts. No headline that tells the whole story: the headline poses the puzzle in 4-10 words and the standfirst delivers the point. No navigation-label crossheads outside data journalism.

### The generators

**G1. Write the standfirst against the headline.** State the fact in the headline. Then write the standfirst as the objection, the cost or the twist: start it with *But*, end it with *, too*, or run a *just as* symmetry. If the standfirst restates the headline, you have written the headline twice.

**G2. Plant one short flat sentence in the first paragraph.** Three to six words, no adjectives, immediately after your longest sentence. It should state a consequence or a correction, not an opinion. *The market shrugged.* Not *This was remarkable.*

**G3. Make every crosshead a joke.** If a piece needs crossheads, use two or three of three to four words, each a pun, a title, or an inverted cliché related to the section. If you cannot make it allusive, the section probably does not need a crosshead. Functional labels belong only in a methods section.

**G4. Signpost in prose, never in bullets.** When you have three reasons, write *There are three reasons. One is… The second… The third…* across paragraphs.

**G5. Gloss an acronym once, then lowercase it.** *Islamic Revolutionary Guard Corps (irgc)*, then `irgc`. Or appositive: *a Brandmauer, or firewall*.

**G6. Show the method only when the method is the story.** In a data piece, use *we* and add a Methodology section naming the paper the technique comes from. Everywhere else, keep the publication out of the prose.

### What is enforced

`--house economist` now checks the standfirst turn, the short flat sentence in the opening paragraph, crosshead length where crossheads exist, plus sentence median, dash and semicolon rates, bullet ban, UK spelling, lowercase acronyms and headline type. Subheads are reported rather than failed, because presence is a genuine choice.

Validated against the source: the three new checks reproduce the hand counts exactly, including flagging the data-journalism piece as the one standfirst that does not turn.

## Newsletter in the first person

One sample, an editor's newsletter (469 words, 27 sentences, median 16, range 6 to 34). Nothing from it is quoted.

- Median about 16 words, range 6 to 34. Mix short and long.
- Write in the first person and own the judgement.
- Ask a direct question now and then to move to the next step (2 in the sample).
- Joke at your own expense, lightly, often in parentheses (2 pairs in the sample).
- State the worry plainly, then say how sure you are. Do not predict more than you know.
- **Words:** educated and witty. In the sample 16% of words have three or more syllables, a little above the story essays. Keep the wit, drop the rare words.
- **Sentences:** the main point comes early, with the doubt or the joke after it. A short question follows a run of longer statements.
- **Interest:** name a hope or fear early, then show late in the piece how it has changed.
- **Rare words and idioms.** The sample has many. Use the common word, so every reader follows.
- **Its facts, names, jokes and phrases.** Borrow the moves, never the wording.
