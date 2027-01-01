---
name: publish-posts
description: Publish a scheduled LinkedIn post from the posts repo. Builds the publish packet from SCHEDULE.md and the post file, runs the "Check before posting" list, shows the exact text, PDF carousel, document title and first comment for the author's go-ahead, publishes to the author's profile, adds the first comment, verifies it is live, and writes the result back into SCHEDULE.md. Use on a posting day, when a post is overdue, or when the author asks to publish a scheduled post.
argument-hint: "[which post, or 'today']"
---

# Publish posts

Take one scheduled post in the author's posts repo from "due" to "live and ticked off". Run it in the posts
repo: $ARGUMENTS. The schedule, order, document titles and first comments live in `SCHEDULE.md`; the
procedure and timing log live in `PUBLISHING.md` where the repo has one.

## 1. Build the packet

- Read `SCHEDULE.md` fresh. A post is due when its date is today or past and its Sent box is ☐.
- Run `python3 <skill folder>/linkedin_posts.py packet --schedule SCHEDULE.md --repo . --today <YYYY-MM-DD>`
  and work from its JSON: due and overdue posts, the publishable text (only under "Post text" where the
  file has that section), the check list and the first comment.
- The packet is one unit: exact post text, PDF carousel file, document title from `SCHEDULE.md`, exact
  first comment (or none), and the check results.
- Verify the PDF: page count, file size, and that its text matches the post. A carousel rendered before a
  text change is stale.
- Prepare the packet the day before where possible. Posting day then needs only the checks that can
  change overnight, the go-ahead and the publish step.

## 2. Run the checks

- Perform every item on the post file's "Check before posting" list and report each result with its
  source. A failed check means the post is not ready, even when the date is due.
- Re-verify any number in the text that depends on a living repo or page on the posting morning. Numbers
  frozen at writing time go stale silently. (Post L, 1 Jan 2027: "never" had moved from 38 to 41.)
- Open every link that goes into the first comment and confirm it loads.
- Check the author's profile activity for the exact opening line. A post already live but not ticked off
  in `SCHEDULE.md` must never be posted twice.

## 3. Get the go-ahead

- Show the author the full post text, the PDF name and document title, the exact first comment and the
  check results in one message.
- Publish only the version the author approved. Any change to text, PDF, title, comment or audience needs
  fresh approval.
- When a date slips, name the consequence: every later post moves by the same number of slots, order
  kept, unless the author picks another order.

## 4. Publish

- Start the composer from the author's profile ("Create a post"), not from the feed and not from a group
  page. Explicitly select audience "Anyone" and confirm no group name appears anywhere before clicking
  Post. (1 Jan 2027: a feed composer showing "Post to Anyone" was routed to an unnamed group admin for
  approval instead of the profile, and the submission could not be found or withdrawn.)
- Add the PDF as a document with the document title from `SCHEDULE.md`.
- Publish once. If the result is uncertain, check the profile activity before any retry. Never repost
  blindly.
- Add the first comment immediately after the post is live. Remove any link preview LinkedIn attaches
  when the comment is meant as plain text with a link.
- Verify the post is live on the profile with the document attached and the comment present. Keep the
  live URL. A submitted composer is not proof.
- Record the start and end time of the publish step for the timing log.

## 5. Write back

- In `SCHEDULE.md`: change ☐ to ☑, correct the date if the post went live on another day, and write the
  date and live link into the log table.
- For a slip, run `python3 <skill folder>/linkedin_posts.py reschedule --schedule SCHEDULE.md
  --sent-letter <letter> --sent-date <YYYY-MM-DD> --next-date <YYYY-MM-DD> --link <live URL>` as a dry
  run first. It re-dates every unsent post onto Tuesday and Thursday slots in schedule order.
- Add a timing-log row to `PUBLISHING.md`: post, date, publish duration, what slowed it down, the fix
  for next time.
- Commit and push the text changes. File names carry the planned date; renaming after a slip is
  `schedule-posts` housekeeping, and `SCHEDULE.md` dates govern publishing.
- Report the live link to the author, plus anything that went wrong on the way, such as a group-admin
  submission that could not be withdrawn.

## Destination: profile or group

- One destination per post, named in the Destination column of `SCHEDULE.md`. Plan from 1 Jan 2027:
  about two thirds profile, one third Enterprise AI & Analytics Group
  (https://www.linkedin.com/groups/40057/), split by topic. Profile for voice, craft and personal
  posts. The group for enterprise AI topics such as governance, token cost and evaluation. Series
  stay in one destination. The Data Analytics group is not used: a non-member check on 1 Jan 2027
  showed group copies as duplicates in the profile activity, so cross-posting the same text to
  profile and groups makes visible duplicates for everyone.
- A group post waits for admin approval in Enterprise AI & Analytics. Report it as submitted, not
  live. When the daily check finds it approved, add the first comment then and report the URL.
- Check group approvals daily: search the group for the opening line of every post submitted in the
  last 14 days that is not yet confirmed live there. After 14 days without appearing, report it as
  not approved and stop checking. Never resubmit while a copy is unconfirmed.
- At most two posts per week in the group; the Tuesday/Thursday cadence already satisfies that.
- If `SCHEDULE.md` has no Destination for a due post, ask the author where it goes before presenting
  the packet. Never guess the destination and never default silently to the profile.
