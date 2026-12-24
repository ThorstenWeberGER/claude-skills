# Carousel design brief

The brief goes to ChatGPT together with the post, in step 4 of `linkedin-posts:new-post`. It holds the final wording of
every page and the decisions the author has made, so ChatGPT reviews exactly what will be built.

## 1. Write the brief

Write it from the post the author picked in step 3, one brief per post. Follow [`design-system.md`](design-system.md).

- **Final wording only.** Every word that will stand on a page is in the brief: headlines, labels, panel lines, notes.
  No placeholders, no "something like", no alternatives to choose from.
- **Benefit first.** Follow "The storyline" in [`SKILL.md`](SKILL.md): the headline of each middle page is its benefit. Fill
  in the storyline and the problem and benefit of each page before you write its wording.
- **Same facts as the post.** A fact that stands only on a page needs a source. Name it under "Decisions".
- **Decisions the author has made** go in as fixed: confirmed facts, corrections, wording and visuals they chose. Add
  what must not come back, for example an outdated status. Write "none" if there are none. A decision of yours is not
  one of theirs: leave it out of the list.
- **Open points** are statements the author still has to confirm.
- **Grids and tables:** name each cell with its row and column, for example "customers + yes: error". ChatGPT sees only
  the text, not the rendered page.

Format, one block per page:

```
CAROUSEL DESIGN BRIEF: [post title]
Document title: [title shown on LinkedIn]
Pages: [number], 1080 x 1350 px, read on a phone
Style: Night Desk Coral, fixed. Dark background, serif headlines, monospace labels. Lime marks the message of each
headline, coral marks one or two supporting words per page.

Storyline: [the problem on page 1] -> [the one benefit over all pages] -> [the result on the last page]

Decisions (fixed):
- [decision or confirmed fact, with who confirmed it or its source]

Page 1 · [top-right label]
Problem: [what goes wrong without this point]
Benefit: [what the reader gains; this is the key message]
Headline: [final wording]  (lime: [words])
Text: [final wording, line by line]  (coral: [words])
Visual: [type, every word in it, and what it shows; or "none"]

Page 2 · ...

Open points:
- [statement the author has to confirm, or "none"]
```

## 2. The review prompt

Copy the text between the two lines unchanged, and put the briefs in place of `[PASTE DESIGN BRIEFS HERE]`. It is the
author's own carousel review prompt of 24 December 2026, with the parts about one single post taken out and the checks
for storyline and benefit added.

---

# Second task: review the carousel design brief

Do this after the posts. Each post above has a carousel. Its design brief is below, with the wording planned for every page.

Act as an experienced editorial designer and technical content editor for data engineering, analytics engineering and LinkedIn carousels. Improve the carousel without unnecessarily redesigning it.

## Objectives

* Preserve my personal voice and technical credibility.
* Make the content easy to understand, especially for junior data analysts and analytics engineers.
* Make every page contribute something meaningful to the story.
* Put the key message first: the headline of each middle page says the benefit, or the problem it removes.
* Make sure the carousel and your final version of the post do not contradict each other. Pages may hold detail the post leaves out. If you changed the wording of the post, carry the change into the pages.

It should feel like practical experience shared by a data professional, not marketing material.

## Facts and decisions

* Everything under "Decisions" is final. Do not reopen it. All other wording is open for improvement.
* Preserve the technical concepts and examples. Do not simplify them until they become inaccurate.
* Do not invent facts, metrics or improvements.
* Flag technical statements that need confirmation instead of silently changing them.

## Check every page for

* Benefit: is it clear why the reader should care, already in the headline?
* Storyline: do the headlines alone, read in order, tell the story? Does the last page answer the problem on page 1?
* Clarity of the headline and strength of the central message.
* Amount of text and readability on a phone.
* Visual hierarchy.
* Whether the visual helps explain the concept.
* Whether the page gives a reason to continue reading.

## Editorial principles

* Straightforward, natural English in short sentences.
* No buzzwords, generic AI language or unnecessary explanations.
* Keep technical terminology where it adds value.
* Normal hyphens, no long dashes. No emojis or decorative icons.
* Keep the visual style. Do not redesign pages just to demonstrate creativity.

## Output for each carousel

1. Assessment: what already works and what genuinely needs improvement.
2. Content changes: original and suggested wording, with the reason, only where a change is needed.
3. Design changes: specific recommendations for layout, spacing and visuals.
4. Statements I should confirm, in the post or on the pages. List them under "Open points" in the final brief too.
5. Final design brief: the complete brief in the same format, with the final wording of every page, also the pages you did not change.

If a page is already good, say so.

Here are the design briefs:

[PASTE DESIGN BRIEFS HERE]

---

## 3. When it comes back

- **Take the "Final design brief"** as the new wording. If a page is missing or shortened to "unchanged", take that page
  from the brief you sent, and tell the author.
- **Check it with the post,** in step 5 of `linkedin-posts:new-post`: every claim against the material, the pages against
  the returned post, and the decisions still in place.
- **Design advice that breaks the design system** is not taken over. Tell the author which advice, in one line.
- **The brief the author approves is final.** The pages are built from it word for word.
