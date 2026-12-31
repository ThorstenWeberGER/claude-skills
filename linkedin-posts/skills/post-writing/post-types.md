# Three post types

Pick one type before you write. The type decides the opening, the order, the proof and the ending. These three fit the
author's work: building data and AI tools, testing them, and explaining what holds up.

| Type | The reader leaves with | It is made of |
|---|---|---|
| **1. Experience:** "This happened, and this is what I learned" | A mistake to avoid, or a result to compare with | One real event with a turn |
| **2. Explainer:** "This is why it works, and when it doesn't" | A rule or idea to use in their own work | One method or concept with a reason |
| **3. Built:** "I had this problem, so I built this" | Something to try, or an idea to copy | One thing the author made, shown on one real task |

## 1. Find the type

Look for the answers in the material first. Ask the author only what it does not answer, one question at a time.

1. **Did something happen that surprised you, went wrong or changed a number?** Yes, and you can say what was different
   afterwards: Experience.
2. **Can a colleague use a rule or idea from this tomorrow, without your tool?** Yes, and you can say why it works:
   Explainer.
3. **Did you make something that solves a problem others have too?** Yes, and it works today on a real task: Built.

**More than one yes:** decide by what the reader should leave with: a mistake to avoid (Experience), a rule to use
(Explainer) or something to try (Built). Still open: take the type that has more of its "What must be true" points proven. The other one becomes supporting
material. If both are strong, offer two posts with different messages.

**No yes:** there is no post yet. Tell the author what is missing: an event, a reason or something that works.

| Material | Type |
|---|---|
| A bug, a failed release, a wrong assumption, a test result, a before and after | Experience |
| A strategy document, a checklist, a rule, a concept borrowed from another field | Explainer |
| New advice from a vendor | Explainer if the author has tested it. If not, only as an open question: the post says that it isn't tested yet |
| A tool, plugin, skill, template or workflow of the author's own | Built |
| A new feature of someone else's tool | Experience if the author tried it, Explainer if the author can say who needs it and who doesn't. Otherwise no post |
| A small update of the author's own tool | No post of its own. Use it as the example in another one |

**A "What must be true" point is missing:** ask the author. Then:
- **The core is missing:** no post yet. The core is the event and what changed (Experience), the reason why (Explainer), or a
  working example (Built).
- **Something else is missing,** such as a cause, a number or a limit: the post says openly that it is unknown, or leaves the claim
  out. Never fill the gap.

## 2. Experience

**Good for:** trust, and showing how the author thinks. **Not for:** a full method, or a lesson without an event.

**Pattern**
1. The moment: a fact or number, then the turn.
2. What was at stake: what would have gone wrong.
3. What the author did, in order, with one dead end if there was one.
4. What changed, with the number and its caveat.
5. The lesson in one sentence, then the question.

**What must be true**
- It happened to the author, and the author can name what, where and what changed.
- The result has a number or an observable change. A cause that isn't proven is called a guess.
- The mistake is the author's own. No colleague or customer is blamed or recognisable. Products and vendors may be named, with
  facts only.
- The author is competent at the topic today. The failure is the evidence for the lesson, not a call for sympathy.
- The lesson follows from this one event. "Always" and "everyone" need more than one case.

**Ask the author**
- What did you expect, and what happened instead?
- When did you notice, and how?
- What would it have cost if nobody had noticed?
- What do you do differently now?

**Carousel:** the headlines are the events in order: moment, stakes, action, result, lesson. Here a middle page's headline says
what happened and why it matters, not a benefit.

**Fails when** the moral comes first, the event is vague ("we had some issues"), or the failure is a hidden boast.

**The author's examples:** A (15 tests passed, one bug), B (token use), E (3 to 94), K (untested rule).

## 3. Explainer

**Good for:** showing expertise, and posts people save. **Not for:** a topic the author has only read about.

**Pattern**
1. The problem the reader knows, or a belief that turns out wrong.
2. The idea in one plain sentence. The technical term comes after it.
3. The points, each with its benefit first, then how. Use the benefit table (section 1 of `SKILL.md`).
4. One worked example from real work.
5. The limit: when it doesn't apply, or what it costs. Then the question.

**What must be true**
- The author uses it, or has tested it, and says which of the two.
- The reason is known, not only the rule. An explainer answers "why?".
- One limit or exception is named. Without one it reads like advertising.
- Ideas from others are credited by name, and the author's own part is clear.
- An expert finds no error in the simplified version. Examples are marked as examples.

**Ask the author**
- What do people usually do instead, and what does it cost them?
- Why does this work? What breaks without it?
- When would you not do it?
- Which part is yours, and which comes from someone else?

**Carousel:** one point per page with the benefit as the headline. The last page holds the whole list, to save.

**Fails when** it lists rules without reasons, repeats the documentation, or covers more than one idea.

**The author's examples:** F (holdout questions), G (asking back), L (the word "never"), M (four questions for every dbt test).

## 4. Built

**Good for:** showing initiative and bringing people to the author's GitHub. **Not for:** an announcement. Posts that only promote or
launch something do worst in both studies below, so the problem leads and the tool comes second.

**Pattern**
1. The problem as a scene the reader knows. No product name yet.
2. What the author tried first, and why it wasn't enough.
3. The idea behind the tool in one sentence, then its name.
4. The tool on one real task: what goes in, what comes out.
5. What it can't do yet, or what it costs. Then the question. The link goes in the first comment.

**What must be true**
- The author made it and uses it. If AI helped, the post says so.
- It works today, and the shown example is real, with a real screenshot or output.
- A reader can try it without asking the author, or can copy the idea. For an internal tool, the idea is the offer.
- One limit is named. No "revolutionary", no list of features.
- Nothing internal is shown: no company data, customers or secrets.

**Ask the author**
- What annoyed you so much that you built this?
- What did you use before, and where did it fail?
- What is the one task you use it for most?
- What does it still do badly?
- Can someone else try it today? Where?

**Carousel:** problem, old way, idea, the tool on one task with a real screenshot, limit and question. Each headline says what gets
easier for the user, not what the feature is called.

**Fails when** it opens with "I'm excited to announce", lists features, or shows a tool nobody can see or try.

**The author's examples:** C (kanban board), D (shared whiteboard), H (post-writing skill), I (voice profile), J (AI in the
margin).

## 5. The mix

- **Check the last three posts** in `SCHEDULE.md`. If all have the same type, prefer another one when the material allows it.
- **The type is not the structure.** Two Experience posts can still differ: incident and lesson, or before and after. Keep the
  structure table in `series.md`.
- **Write the type into the post file's briefing,** as the row "Type".

## Where this comes from

Read on 24 December 2026. The numbers are from vendors of LinkedIn tools and show associations, not causes. The studies
partly disagree, so use them for direction only. The match to the author's work and the questions are Claude's judgement.

- **AuthoredUp,** 23,848 posts, compared with each author's own median reach: 57.1% of authors beat it with personal stories,
  42.9% with how-to posts, 39.0% with promotional posts. https://authoredup.com/blog/linkedin-post-ideas
- **Postiv,** 62,820 posts, engagement against each creator's own median: behind the scenes 1.20, personal journey 1.18,
  lessons learned 1.03, how-to 0.98, product launch 0.87. https://postiv.ai/blog/linkedin-post-study-2026
- **Tuuma,** 4,017 posts: stories got about 1.9 times the engagement per follower of advice. But among the 31 authors who wrote
  both, stories won only 32% of the time. https://tuuma.com/blog/personal-stories-vs-advice-linkedin-data/
- **LinkedIn staff** say the feed favours knowledge and advice in the author's own field, for a clear audience, with the author's
  own view. https://entrepreneur.com/science-technology/linkedin-changed-its-algorithms-heres-how-your-posts/454728
- **Sharing failures:** in an experiment with 1,843 adults, scientists who shared a failed project were rated higher on integrity,
  benevolence and openness, and no different on competence. https://journals.sagepub.com/doi/10.1177/10755470251322902
- **Explaining:** Diátaxis separates a how-to guide (reach a goal) from an explanation (answer "why?").
  https://www.diataxis.fr/start-here/
- **Showing something you built:** Hacker News asks for things people can try, without barriers, and no landing pages.
  https://news.ycombinator.com/showhn.html
