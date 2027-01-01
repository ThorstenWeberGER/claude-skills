#!/usr/bin/env python3
"""Deterministic helpers for publishing LinkedIn posts from a schedule repo.

Subcommands:
  packet      Parse SCHEDULE.md + a post file into a publish packet (JSON).
  reschedule  Mark a post sent and re-date the remaining posts on Tue/Thu slots.

The script never talks to LinkedIn or GitHub. It only transforms local copies
of the repo files, so every step can be checked before anything is published
or pushed.
"""
import argparse
import datetime
import json
import pathlib
import re
import sys

ROW_RE = re.compile(
    r"^\|\s*(?P<sent>[☐☑])\s*\|\s*(?P<num>\d+)\s*\|\s*(?P<date>[^|]+?)\s*\|"
    r"\s*(?P<post>[^|]+?)\s*\|\s*(?P<text>[^|]+?)\s*\|\s*(?P<carousel>[^|]+?)\s*\|"
    r"\s*(?P<comment>[^|]+?)\s*(?:\|\s*(?P<destination>[^|]+?)\s*)?\|$"
)
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def parse_schedule(text):
    rows = []
    for line in text.splitlines():
        m = ROW_RE.match(line.strip())
        if not m:
            continue
        d = m.groupdict()
        date = datetime.datetime.strptime(d["date"].strip(), "%a %d %b %Y").date()
        text_link = LINK_RE.search(d["text"])
        car_link = LINK_RE.search(d["carousel"])
        title = d["carousel"].split("·", 1)[1].strip() if "·" in d["carousel"] else ""
        letter = d["post"].split("·")[0].strip()
        rows.append({
            "sent": d["sent"] == "☑",
            "num": int(d["num"]),
            "date": date.isoformat(),
            "letter": letter,
            "post": d["post"].strip(),
            "text_file": text_link.group(2) if text_link else "",
            "carousel_file": car_link.group(2) if car_link else "",
            "document_title": title,
            "first_comment": d["comment"].strip(),
            "destination": (d.get("destination") or "Profile").strip(),
            "raw": line,
        })
    return rows


def section(text, heading):
    """Return the body under a '## heading' up to the next '## ' heading."""
    m = re.search(rf"^## {re.escape(heading)}\s*$", text, re.M)
    if not m:
        return ""
    rest = text[m.end():]
    nxt = re.search(r"^## ", rest, re.M)
    return (rest[:nxt.start()] if nxt else rest).strip()


def post_text(file_text):
    body = section(file_text, "Post text")
    if not body:
        return file_text.strip()
    # Drop the instruction line(s) before the first --- separator.
    parts = re.split(r"^---\s*$", body, flags=re.M)
    parts = [p.strip() for p in parts if p.strip()]
    # The publishable text is the longest block between separators.
    return max(parts, key=len) if parts else body


def checks(file_text):
    body = section(file_text, "Check before posting")
    items = []
    for line in body.splitlines():
        line = line.strip()
        if line.startswith("- "):
            items.append(re.sub(r"^\[[ x]\]\s*", "", line[2:]).strip())
    return items


def first_comment(file_text, schedule_value):
    body = section(file_text, "First comment")
    if body:
        return body
    if schedule_value.lower() == "none":
        return ""
    return schedule_value


def cmd_packet(args):
    schedule = pathlib.Path(args.schedule).read_text()
    rows = parse_schedule(schedule)
    today = datetime.date.fromisoformat(args.today) if args.today else datetime.date.today()
    due = [r for r in rows if not r["sent"] and datetime.date.fromisoformat(r["date"]) <= today]
    upcoming = [r for r in rows if not r["sent"] and datetime.date.fromisoformat(r["date"]) > today]
    packet = {"today": today.isoformat(), "due_or_overdue": [], "next": upcoming[0] if upcoming else None}
    repo = pathlib.Path(args.repo)
    for row in due:
        entry = dict(row)
        entry.pop("raw", None)
        post_path = repo / row["text_file"]
        if post_path.exists():
            ft = post_path.read_text()
            entry["post_text"] = post_text(ft)
            entry["checks"] = checks(ft)
            entry["first_comment_text"] = first_comment(ft, row["first_comment"])
        else:
            entry["error"] = f"post file not found locally: {row['text_file']}"
        packet["due_or_overdue"].append(entry)
    print(json.dumps(packet, indent=2, ensure_ascii=False))
    return 0


def tue_thu_slots(start, count):
    slots, cur = [], start
    while len(slots) < count:
        if cur.weekday() in (1, 3):
            slots.append(cur)
        cur += datetime.timedelta(days=1)
    return slots


def cmd_reschedule(args):
    """Mark --sent-letter sent on --sent-date, then re-date every still-unsent
    post, in schedule order, onto Tue/Thu slots starting at --next-date.
    Prints the new SCHEDULE.md; writes it only with --write."""
    path = pathlib.Path(args.schedule)
    text = path.read_text()
    rows = parse_schedule(text)
    by_letter = {r["letter"]: r for r in rows}
    if args.sent_letter not in by_letter:
        print(f"unknown post letter {args.sent_letter}", file=sys.stderr)
        return 1
    unsent = [r for r in rows if not r["sent"] and r["letter"] != args.sent_letter]
    slots = tue_thu_slots(datetime.date.fromisoformat(args.next_date), len(unsent))
    new_dates = {r["letter"]: s for r, s in zip(unsent, slots)}
    sent_date = datetime.date.fromisoformat(args.sent_date)

    out_lines = []
    for line in text.splitlines():
        m = ROW_RE.match(line.strip())
        if m:
            letter = m.group("post").split("·")[0].strip()
            if letter == args.sent_letter:
                line = line.replace("☐", "☑", 1)
                line = line.replace(m.group("date").strip(), sent_date.strftime("%a %-d %b %Y"), 1)
            elif letter in new_dates:
                line = line.replace(m.group("date").strip(),
                                    new_dates[letter].strftime("%a %-d %b %Y"), 1)
        # Log table rows: | L | | |
        log = re.match(r"^\|\s*([A-Z])\s*\|\s*\|\s*\|\s*$", line.strip())
        if log and log.group(1) == args.sent_letter and args.link:
            line = f"| {args.sent_letter} | {sent_date.isoformat()} | {args.link} |"
        out_lines.append(line)
    new_text = "\n".join(out_lines) + "\n"
    if args.write:
        path.write_text(new_text)
        print(f"wrote {path}", file=sys.stderr)
    else:
        print(new_text)
    print("new dates:", {k: v.isoformat() for k, v in new_dates.items()}, file=sys.stderr)
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("packet")
    p.add_argument("--schedule", required=True)
    p.add_argument("--repo", required=True, help="local copy of the repo root")
    p.add_argument("--today", help="YYYY-MM-DD, defaults to today")
    p.set_defaults(fn=cmd_packet)
    r = sub.add_parser("reschedule")
    r.add_argument("--schedule", required=True)
    r.add_argument("--sent-letter", required=True)
    r.add_argument("--sent-date", required=True)
    r.add_argument("--next-date", required=True, help="first Tue/Thu slot for the next unsent post")
    r.add_argument("--link", default="")
    r.add_argument("--write", action="store_true")
    r.set_defaults(fn=cmd_reschedule)
    args = ap.parse_args()
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
