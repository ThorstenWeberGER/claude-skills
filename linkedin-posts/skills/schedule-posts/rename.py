"""Give LinkedIn posts the date they go live: YYYYMMDD_ in front of the post, notes and carousel file names.

    python3 rename.py <posts repo> <stem>=<YYYYMMDD> [<stem>=<YYYYMMDD> ...] [--dry-run]

<stem> is the post's name without date and without -v2, for example post-a-quality-control. The script finds the
current files (dated, -v2 or plain), moves them with git, and rewrites the references in README.md, SCHEDULE.md,
source/pages.py, source/hero.html and the post files. Run it again with a new date to move a post.
"""
import re
import subprocess
import sys
from pathlib import Path

DATED = re.compile(r"^\d{8}_")


def current(folder, stem, suffix):
    """The newest file of a post: a dated one, else the -v2 one, else the plain one."""
    dated = sorted(p for p in folder.glob(f"*_{stem}{suffix}") if DATED.match(p.name) and p.name[9:] == stem + suffix)
    for p in dated + [folder / f"{stem}-v2{suffix}", folder / f"{stem}{suffix}"]:
        if p.exists():
            return p
    return None


def notes_for(post):
    return post.with_name(post.name[:-3] + "-notes.md")


def main(argv):
    dry = "--dry-run" in argv
    args = [a for a in argv if a != "--dry-run"]
    if len(args) < 2 or not all(re.fullmatch(r"[\w.-]+=\d{8}", a) for a in args[1:]):
        sys.exit(__doc__)
    repo = Path(args[0]).resolve()
    moves, words = [], []  # (old path, new path), (old text, new text, lookahead)
    for pair in args[1:]:
        stem, date = pair.split("=")
        post = current(repo / "posts", stem, ".md")
        if post is None:
            sys.exit(f"no post file for {stem} in posts/")
        new_post = repo / "posts" / f"{date}_{stem}.md"
        moves.append((post, new_post))
        if notes_for(post).exists():
            moves.append((notes_for(post), notes_for(new_post)))
            words.append((notes_for(post).name, notes_for(new_post).name, ""))
        words.append((post.name, new_post.name, ""))
        pdf = current(repo / "carousels", stem, ".pdf")
        if pdf is not None:
            moves.append((pdf, repo / "carousels" / f"{date}_{stem}.pdf"))
            # the carousel name also stands in pages.py ("name"), hero.html (name-1.png) and links (name.pdf)
            words.append((pdf.stem, f"{date}_{stem}", r"(?=\.pdf|\.html|-1\.png|[\"'])"))
    for old, new in moves:
        if old == new:
            continue
        print(f"move {old.relative_to(repo)} -> {new.relative_to(repo)}")
        if not dry:
            subprocess.run(["git", "-C", str(repo), "mv", str(old), str(new)], check=True)
    texts = [repo / "README.md", repo / "SCHEDULE.md", repo / "source" / "pages.py", repo / "source" / "hero.html"]
    texts += sorted((repo / "posts").glob("*.md"))
    for f in texts:
        if not f.exists():
            continue
        s = f.read_text()
        out = s
        for old, new, ahead in words:
            if old != new:
                out = re.sub(rf"(?<![\w-]){re.escape(old)}{ahead}", new, out)
        if out != s:
            print(f"update {f.relative_to(repo)}")
            if not dry:
                f.write_text(out)


if __name__ == "__main__":
    main(sys.argv[1:])
