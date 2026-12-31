# Voice: Klartext (German magazine voice)

**Status:** draft. For German texts about work, leadership and business life. It is not the user's own voice.

**The mix:** Neue Narrative as the base (clear, friendly, useful), brand eins for storytelling, a small amount of Business Punk for punch.

**Built from:**
- brand eins: six free articles from the leadership issues 10/2025 and 2026.
- Business Punk: six free articles.
- Neue Narrative: **headlines and search excerpts only.** The site did not load, so no article was read. Treat the base rules as the weakest part.

Rules only, no text quoted. The German examples below were written for this file. Layout sits in `../../formats/`.

## Words

- Everyday German. "nutzen", not "implementieren". "Gespräch", not "Austausch auf Augenhöhe".
- A technical term gets a short explanation where it first appears.
- English words only if people say them at work (Meeting, Feedback, Team).
- Verbs over nouns: "wir entscheiden", not "die Entscheidungsfindung erfolgt".
- Say who did it. Avoid "man" and passive where a person is known.
- Numbers, names and places carry the claims.
- Gender: use a neutral word or both forms ("Chefinnen und Chefs"). Use the star ("Chef*in") only if the reader's company does.

## Sentences

- The median is 10 to 15 words. Few sentences go past 25.
- Short and long alternate. A very short one marks the turn: "Eigentlich."
- "Und", "Aber" and "Doch" may start a sentence.
- Paragraphs hold about 50 words.
- Quotes sound spoken. Keep them short and let the person answer a doubt.
- No dash as punctuation, neither the long one nor the short one, although German magazines use it.

## Address

- Pick one per text and keep it: "du" for one reader, "ihr" for a team, "wir" for shared experience. "Sie" for outside readers you do not know.

## Opening

Pick one:
- **A person in a moment** (from brand eins): a name, a place, one odd or physical detail. Then why it matters.
- **The problem in one line** (from Neue Narrative and Business Punk): what goes wrong, and what the reader gets.

The teaser under the headline ends on a turn: the plan was one thing, then something else happened.

## Headlines and subheads

- How-to or real question: "So ...", "Wie ...", "Warum ...".
- A story may play on a word from its own world. One pun per text.
- Subheads are short and say what the part is about.

## Tone and interest

- Friendly and direct. Say what is hard and what is not proven.
- Raise the doubt the reader has, then answer it.
- Show the person first, then name the idea.
- Close with something to try, a quote or a picture. One dry punch line is fine (from Business Punk).
- No swearing, no youth slang, no mockery of people. In a work email, drop the pun and the punch line.

## Checking a draft

`check.py` reads English only, so its word and grammar checks mean nothing for German. Check by hand: no dashes (`grep -nP '[\x{2013}\x{2014}]' DRAFT.md` prints nothing), sentence length, one form of address, every number from a source.
