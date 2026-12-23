---
name: schedule-posts
description: Plan when LinkedIn posts go live and name their files after that date. Sets the order from what the posts say about each other, asks the author for the cadence, writes SCHEDULE.md, gives each post, notes file and carousel a YYYYMMDD_ prefix, and sets a reminder for each posting day. Use after new posts are stored, when the author asks for a posting plan, or when a date moves or a post goes live.
argument-hint: "[which posts, 'move <post> to <date>', or 'posted <post> <link>']"
---

# Schedule posts

Decide the order and the dates of the posts in the author's posts repo, write them into `SCHEDULE.md` and name the
files after their date. Run it in the posts repo: $ARGUMENTS.

## When

- **After new posts are stored,** at the end of step 7 of `linkedin-posts:new-post`: the new posts get dates after
  the last scheduled one.
- **When the author asks for a posting plan:** all posts that are not live yet.
- **When a date moves, or a post goes live:** see "Changes" below.

## 1. Set the order

The posts decide most of the order themselves. Read every post text that gets a date, and its briefing.

- **A reference to another post** fixes the order: "the board from my last post" means that post goes directly
  before it.
- **A series** keeps the order its briefing names, for example "Publish order E, G, F".
- **A claim that needs earlier posts to be live** goes after them, for example "the first seven posts use seven
  different structures".
- **A post that introduces the author, the team or the tool** goes before the posts that build on it.
- **A post already live** keeps its date.

Give each rule with the quote that sets it. Where nothing fixes the order, keep the order of `SCHEDULE.md`, then the order the posts were written in.

## 2. Ask for the cadence

One question, up to three options, the recommended one first, each with its first and last date:

1. Twice a week, Tuesday and Thursday, from the next Tuesday that leaves a week to prepare (recommended).
2. Once a week, on Tuesdays.
3. Three times a week, Monday, Wednesday and Friday.

Work out the weekdays and dates with code (Python `datetime`), never by hand. Set no time of day unless the author
gives one. If the author already named a cadence, skip the question.

## 3. Write SCHEDULE.md

In the repo root. Keep the rows of posts already live.

- **One line on top:** the cadence, the first and the last date.
- **The table:** Sent (☐ until the post is live, then ☑), #, date with weekday, post (letter and short title), text file, carousel file with its document
  title (the title in `source/pages.py`, `POSTS`), and the first comment. The first comment comes from the post
  file, for example "Put the link to the repo … in the first comment"; otherwise "none".
- **What the boxes mean:** one line under the table: ☐ not posted yet, ☑ live on LinkedIn.
- **Why this order:** one bullet per rule from step 1.
- **If a date slips:** move every later post by the same number of slots and keep the order.
- **On the day:** copy the text (from the post file's "Post text" part where it has one), add the PDF as a document
  with its title, post the first comment, tick the post's "Check before posting" list first, and change ☐ to ☑ once it is live.
- **A log:** one row per post with "Posted on" and "Link", empty until it goes live.

Link `SCHEDULE.md` from the README's "How to post" section. It is the only list of posts: the README holds no post table,
no dates and no count, because they go out of date.

## 4. Name the files

- **The rule:** a scheduled post is `posts/YYYYMMDD_<name>.md`, its notes `posts/YYYYMMDD_<name>-notes.md`, its
  carousel `carousels/YYYYMMDD_<name>.pdf`, and its entry in `POSTS` in `source/pages.py` has the same name. The date
  is the day it goes live. No "-v2": the date marks the final version.
- **No date, no prefix.** A post without a date, and an older draft, keep their names without one. The README's
  folder list says so.
- **Rename with the script,** a dry run first:

  ```
  python3 <this skill's folder>/rename.py . post-a-quality-control=20270105 post-b-token-use=20270107 --dry-run
  ```

  `<name>` is the post's name without date and without "-v2". The script finds the current files (dated, "-v2" or
  plain), moves them with git and rewrites the references in `README.md`, `SCHEDULE.md`, `source/pages.py`,
  `source/hero.html` and the post files. Run it without `--dry-run` once the list is right.
- **Check the names build.** Build and render the carousels as the skill `linkedin-posts:carousel` says, check that
  `carousels/` holds only the new names, then restore the renamed PDFs (`git checkout -- carousels/`) so their
  content doesn't change. If the banner shows a renamed post, render it too and look at it.

## 5. Set reminders

One reminder per scheduled post, on its posting day, so the author knows what to post without opening the repo.

- **Ask once,** up to three options, the recommended one first:
  1. Yes, at 07:45 in the author's time zone (recommended).
  2. Yes, at another time the author names.
  3. No reminders.

  Ask for the time zone if it is not known. If the author already said, skip the question.
- **Each reminder is a scheduled task in the author's Claude account.** It fires once, on the posting day at that
  time (`run_once_at`, for example `2027-01-05T07:45:00[Europe/Berlin]`), starts a fresh session, sends a push
  notification and stores no connectors. Name it `LinkedIn post <letter> · <weekday> <day> <month>`, for example
  "LinkedIn post A · Tue 5 Jan", so the author finds it in the list.
- **The prompt holds the whole reminder,** because the fresh session knows nothing else. It starts with "Do not run
  tools. Reply with only this reminder." Then: the post and its date, the text file to copy, the PDF and its
  document title, the first comment or "none", the open "Check before posting" items, "tick the box and log the
  link in SCHEDULE.md", and the next post with its date.
- **Write one line into SCHEDULE.md** under the table: how many reminders, the time and zone, the name pattern, and
  "if a date moves, ask Claude to move the reminder too".
- **No scheduling tool in this session** (for example Claude Code on a laptop without the cloud tools): say so,
  skip the reminders and leave the line out.
- **Report the task ids** to the author in the chat, one per post.

## 6. Store

Commit and push to `main`. Show the author the schedule table in the chat, and the open "Check before posting"
items of the scheduled posts.

## Changes

- **A date moves:** a post that is live never moves. Shift the later posts by slots, keep the order, run
  `rename.py` with the new dates and update `SCHEDULE.md`. Move each shifted reminder to its new day and rename it
  (find it by name in the list of scheduled tasks). Also fix the "next post" line in the reminder before each moved
  post.
- **A post goes live:** change its ☐ to ☑ in the table and write the date and the link into the log. If it went live on another day than planned,
  correct the date in the table and in the file names with `rename.py`. If it went live before its reminder fired,
  delete that reminder.
- **New posts later:** they get the next free slots after the last scheduled post, unless a rule from step 1 puts
  them elsewhere. They get reminders as in step 5, and the reminder of the post before them gets the new "next
  post".
- **A post is dropped:** delete its reminder, and fix the "next post" line in the reminder before it.
