"""The version: VERSION and the newest CHANGELOG entry show the same number, and it stays below 1.0. Rules: CLAUDE.md."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()


def test_version_stays_below_1():
    assert re.fullmatch(r"0\.[1-9]\d*", VERSION), "1.0 means market ready, and only the owner decides that (CLAUDE.md)."


def test_changelog_starts_with_this_version():
    newest = re.search(r"^## (\S+) · \d{4}-\d{2}-\d{2}$", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), re.M)
    assert newest and newest.group(1) == VERSION
