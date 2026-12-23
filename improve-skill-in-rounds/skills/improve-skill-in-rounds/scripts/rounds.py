#!/usr/bin/env python3
"""Bookkeeping for improving a skill in measured rounds. Run with -h for the commands.

Workspace: cases.json, versions/<v>/, grading/round-N/<case>/<letter>/,
keys/round-N.json (which letter is which run, never shown to graders), results.json (one entry per round), runs/<case>/run-<n>.json (version, times, folder).
Builders work in <workspace>-runs/<case>-<n>/, away from the checks: outputs/ and a private copy in skill/.
"""
import argparse
import json
import random
import re
import shutil
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from statistics import mean

TEXT = {".md", ".txt", ".json", ".jsonl", ".html", ".py", ".sql", ".yml", ".yaml", ".csv", ".log"}


def die(msg):
    sys.exit(f"Error: {msg}")


def load(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        die(f"{path} not found")
    except json.JSONDecodeError as e:
        die(f"{path} is not valid JSON: {e}")


def save(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def copy_skill(src, dst):
    if dst.exists():
        die(f"{dst} already exists")
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns(".git", "__pycache__", "node_modules"))


def problems(cfg):
    out = []
    if not 0 < cfg.get("goal", 0) <= 1:
        out.append("goal must be between 0 and 1, for example 0.9")
    if not isinstance(cfg.get("max_rounds"), int) or cfg["max_rounds"] < 1:
        out.append("max_rounds must be a whole number of 1 or more")
    cases = cfg.get("cases", {})
    if not [c for c in cases.values() if not c.get("held_out")]:
        out.append("no tuned case")
    if not [c for c in cases.values() if c.get("held_out")]:
        out.append("no held-out case")
    for name, c in cases.items():
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", name):
            out.append(f"{name}: use lowercase letters, digits and hyphens")
        for key in ("request", "wishes", "checks"):
            if c.get(key) in (None, "", {}, "TODO", {"Q1": "TODO"}):
                out.append(f"{name}: {key} is missing or still TODO")
    return out


def config(ws):
    cfg = load(ws / "cases.json")
    bad = problems(cfg)
    if bad:
        die("cases.json: " + "; ".join(bad))
    return cfg


def cmd_init(a):
    ws, skill = Path(a.workspace), Path(a.skill).resolve()
    if not (skill / "SKILL.md").is_file():
        die(f"{skill} has no SKILL.md")
    if ws.resolve() == skill or skill in ws.resolve().parents:
        die("put the workspace outside the skill folder")
    if (ws / "cases.json").exists():
        die(f"{ws} is already a workspace")
    copy_skill(skill, ws / "versions" / "v0")
    case = {"request": "TODO", "held_out": False, "wishes": "TODO", "checks": {"Q1": "TODO"}}
    save(ws / "cases.json", {"skill": str(skill), "goal": 0.9, "max_rounds": 4, "today": date.today().isoformat(),
                             "cases": {"tuned-1": case, "tuned-2": case, "tuned-3": case,
                                       "unseen-1": {**case, "held_out": True}}})
    print(f"Created {ws}. Fill in cases.json, then run: rounds.py check {ws}")


def cmd_check(a):
    cfg = config(Path(a.workspace))
    for name, c in cfg["cases"].items():
        print(f"{name}: {len(c['checks'])} checks{', held out' if c.get('held_out') else ''}")


def cmd_snapshot(a):
    ws = Path(a.workspace)
    if not re.fullmatch(r"v\d+", a.name):
        die("name versions v1, v2, ...")
    src = ws / "versions" / a.source
    if not src.is_dir():
        die(f"{src} not found")
    copy_skill(src, ws / "versions" / a.name)
    print(ws / "versions" / a.name)


def cmd_start(a):
    ws = Path(a.workspace)
    if a.case not in config(ws)["cases"]:
        die(f"unknown case {a.case}")
    if a.version != "none" and not (ws / "versions" / a.version).is_dir():
        die(f"unknown version {a.version}")
    n = 1
    while (ws / "runs" / a.case / f"run-{n}.json").exists():
        n += 1
    # Neutral name and a place outside the workspace: the builder must not meet the checks or the version
    run = ws.resolve().parent / f"{ws.resolve().name}-runs" / f"{a.case}-{n}"
    if run.exists():
        die(f"{run} exists already")
    (run / "outputs").mkdir(parents=True)
    if a.version != "none":
        copy_skill(ws / "versions" / a.version, run / "skill")
    save(ws / "runs" / a.case / f"run-{n}.json",
         {"case": a.case, "version": a.version, "folder": str(run), "started": now()})
    print(run)


def cmd_finish(a):
    ws, run = Path(a.workspace), Path(a.run).resolve()
    record = next((f for f in (ws / "runs").glob("*/run-*.json") if load(f)["folder"] == str(run)), None)
    if not record:
        die(f"{run} is not a run of this workspace")
    info = load(record)
    if not any((run / "outputs").iterdir()):
        die("outputs is empty. Repeat a crashed run instead of grading it")
    info["finished"] = now()
    info["minutes"] = round((datetime.fromisoformat(info["finished"]) - datetime.fromisoformat(info["started"]))
                            .total_seconds() / 60, 1)
    save(record, info)
    print(f"{info['minutes']} minutes")


def cmd_blind(a):
    ws = Path(a.workspace)
    cfg = config(ws)
    out, key_file = ws / "grading" / f"round-{a.round}", ws / "keys" / f"round-{a.round}.json"
    if out.exists() or key_file.exists():
        die(f"round {a.round} exists already. Use a new round number")
    chosen = {}
    for spec in a.runs:
        case, _, version = spec.partition(":")
        if not version:
            die(f"{spec}: write case:version or all:version")
        held = [c for c in cfg["cases"] if cfg["cases"][c].get("held_out")]
        # "all" means all tuned cases: the held-out case must be named on purpose
        for c in ([c for c in cfg["cases"] if c not in held] if case == "all" else [case]):
            found = [r for r in (ws / "runs" / c).glob("run-*.json") if load(r)["version"] == version]
            if not found:
                die(f"no runs for {c}:{version}")
            for r in found:
                if "finished" not in load(r):
                    die(f"{r} is not finished")
                chosen.setdefault(c, {})[r.stem] = r
    key, leaks = {}, []
    for c, runs in chosen.items():
        if len(runs) > 26:
            die("more than 26 runs for one case")
        order = list(runs.values())
        random.shuffle(order)
        case = cfg["cases"][c]
        (out / c).mkdir(parents=True)
        (out / c / "rubric.md").write_text(
            f"# Request\n\n{case['request']}\n\nToday is {cfg['today']}.\n\n# The user's hidden requirements\n\n"
            f"{case['wishes']}\n\n# Checks\n\n" + "\n".join(f"- {k}: {v}" for k, v in case["checks"].items()) + "\n",
            encoding="utf-8")
        for letter, r in zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", order):
            dst, info = out / c / letter, load(r)
            folder = Path(info["folder"])
            shutil.copytree(folder / "outputs", dst)
            if (folder / "conversation.jsonl").exists():
                shutil.copy(folder / "conversation.jsonl", dst)
            key[f"{c}/{letter}"] = {"run": r.stem, "version": info["version"]}
            for f in dst.rglob("*"):
                if f.is_file() and f.suffix.lower() in TEXT:
                    text = f.read_text(encoding="utf-8", errors="ignore")
                    if re.search(r"versions[/\\]v\d+|" + re.escape(f"{folder.name}/skill"), text):
                        leaks.append(str(f))
    save(key_file, key)
    print(f"{len(key)} attempts in {out}. Do not show {key_file} to graders.")
    for f in leaks:
        print(f"WARNING: {f} may reveal the version. Remove the hint in this copy before grading.")


def graded(ws, rnd, cfg):
    """[(case, version, run name, {check: bool})] for one round."""
    rows = []
    for spot, who in load(ws / "keys" / f"round-{rnd}.json").items():
        case = spot.split("/")[0]
        path = ws / "grading" / f"round-{rnd}" / spot / "grading.json"
        checks = load(path).get("checks", {})
        want = cfg["cases"][case]["checks"]
        if set(checks) != set(want):
            die(f"{path}: missing {sorted(set(want) - set(checks))}, unknown {sorted(set(checks) - set(want))}")
        for k, v in checks.items():
            if not isinstance(v, dict) or not isinstance(v.get("pass"), bool) or not v.get("evidence"):
                die(f"{path}: {k} needs a true/false \"pass\" and evidence")
        rows.append((case, who["version"], who["run"], {k: v["pass"] for k, v in checks.items()}))
    return rows


def spread(groups):
    """Average distance between highest and lowest score within groups of two or more."""
    d = [max(g) - min(g) for g in groups if len(g) > 1]
    return mean(d) if d else None


def cmd_score(a):
    ws = Path(a.workspace)
    cfg = config(ws)
    rows = graded(ws, a.round, cfg)
    for v in (a.new, a.old):
        if v not in {r[1] for r in rows}:
            die(f"round {a.round} holds no runs of {v}")
    cases = sorted({r[0] for r in rows if r[1] == a.new} & {r[0] for r in rows if r[1] == a.old})
    held = {c for c in cases if cfg["cases"][c].get("held_out")}
    tuned = [c for c in cases if c not in held]
    if held and tuned:
        die("grade the held-out case in a round of its own")

    def runs(c, v):
        return [r for r in rows if r[0] == c and r[1] == v]

    def rate(v):
        got = [x for c in cases for r in runs(c, v) for x in r[3].values()]
        return sum(got) / len(got)

    print(f"## Round {a.round}\n\n| Version | " + " | ".join(cases) + " | Pass rate |\n|" + "---|" * (len(cases) + 2))
    for v in sorted({r[1] for r in rows}, key=lambda v: (v == a.new, v != "none", v)):
        cells = [", ".join(str(sum(r[3].values())) for r in runs(c, v)) or "not run" for c in cases]
        got = [x for c in cases for r in runs(c, v) for x in r[3].values()]
        print(f"| {v} | " + " | ".join(cells) + f" | {sum(got) / len(got):.0%} |" if got else f"| {v} | - |")
    print("\nChecks per request: " + ", ".join(f"{c} {len(cfg['cases'][c]['checks'])}" for c in cases))

    # Noise: the same run graded in several rounds, and repeated builds of one version in this round
    history = {}
    for f in (ws / "keys").glob("round-*.json"):
        n = int(f.stem.split("-")[1])
        if n > a.round or not all((ws / "grading" / f.stem / s / "grading.json").exists() for s in load(f)):
            continue
        for c, _, run, checks in graded(ws, n, cfg):
            history.setdefault((c, run), []).append(sum(checks.values()))
    graders = spread(history.values())
    builds = spread([[sum(r[3].values()) for r in runs(c, v)] for c in cases for v in (a.new, a.old)])
    noise = max((x for x in (graders, builds) if x is not None), default=None)
    fmt = lambda x: "not measured" if x is None else f"{x:.1f} checks"
    print(f"Average difference between graders on the same result: {fmt(graders)}")
    print(f"Average difference between repeated builds: {fmt(builds)}")

    delta = {c: mean(sum(r[3].values()) for r in runs(c, a.new)) - mean(sum(r[3].values()) for r in runs(c, a.old))
             for c in cases}
    avg = mean(delta.values())
    limit = max(noise or 0, 1)
    if avg > limit and min(delta.values()) >= -limit:
        verdict = "gain"
    elif avg < -limit:
        verdict = "loss"
    else:
        verdict = "no clear difference"
    print(f"\n{a.new} against {a.old}: {avg:+.1f} checks per result ("
          + ", ".join(f"{c} {d:+.1f}" for c, d in delta.items()) + f"). Verdict: {verdict}.")
    if noise is None:
        print("No repeated builds or grades yet, so chance cannot be judged. Treat the verdict as a first hint.")

    lost, open_ = [], []
    for c in cases:
        for k, text in cfg["cases"][c]["checks"].items():
            new, old = [r[3][k] for r in runs(c, a.new)], [r[3][k] for r in runs(c, a.old)]
            line = f"- {c} {k}: {a.old} {sum(old)}/{len(old)}, {a.new} {sum(new)}/{len(new)}. {text}"
            if mean(new) < mean(old):
                lost.append(line)
            elif not all(new):
                open_.append(line)
    print("\nWorse than before:\n" + ("\n".join(lost) or "- none"))
    print("\nStill failing:\n" + ("\n".join(open_) or "- none"))
    for change in a.change or []:
        name, _, ids = change.partition("=")
        ids = [i.strip() for i in ids.split(",") if i.strip()]
        hits = {v: [r[3][i] for c in cases for r in runs(c, v) for i in ids if i in r[3]] for v in (a.old, a.new)}
        if not hits[a.new]:
            die(f"--change {change}: no such check. Write name=Q1,W2")
        print(f"\nChange \"{name}\", target checks {', '.join(ids)}: "
              + ", ".join(f"{v} {sum(h)}/{len(h)}" for v, h in hits.items()))

    if held:
        print("\nHeld-out request: report this unchanged and do not tune on it.")
        return
    file = ws / "results.json"
    results = [r for r in (load(file) if file.exists() else []) if r["round"] != a.round]
    results.append({"round": a.round, "new": a.new, "old": a.old, "new_rate": round(rate(a.new), 3),
                    "old_rate": round(rate(a.old), 3), "verdict": verdict, "after_deep_dive": a.after_deep_dive})
    results.sort(key=lambda r: r["round"])
    save(file, results)
    print("\nNext step: " + next_step(results, cfg, min(len(runs(c, a.new)) for c in cases)))


def next_step(results, cfg, builds):
    last = results[-1]
    tries = [r for r in results if r["old"] != "none"]  # the baseline round is not an attempt
    if last["new_rate"] >= cfg["goal"] and last["verdict"] != "loss":
        if builds < 2:
            return "goal reached on single builds. Build each request once more to confirm."
        return "goal reached. Stop changing and run the held-out request."
    if last["after_deep_dive"] and last["verdict"] != "gain":
        return "no gain after the deep dive. Stop and report what is still open."
    if len(tries) >= cfg["max_rounds"]:
        return "round limit reached. Stop and report."
    if len(tries) >= 2 and all(r["verdict"] != "gain" for r in tries[-2:]):
        return "two rounds without a gain. Stop changing and do the deep dive (references/root-cause.md)."
    if last["old"] != "none" and last["verdict"] == "loss":
        return f"undo the changes and continue from {last['old']}."
    return "find the causes of the failed checks and propose at most three changes."


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, fn, text):
        s = sub.add_parser(name, help=text, description=text)
        s.set_defaults(fn=fn)
        return s

    s = add("init", cmd_init, "Create a workspace and copy the skill as v0")
    s.add_argument("workspace"); s.add_argument("--skill", required=True)
    s = add("check", cmd_check, "Validate cases.json")
    s.add_argument("workspace")
    s = add("snapshot", cmd_snapshot, "Copy a version so it can be edited")
    s.add_argument("workspace"); s.add_argument("--from", dest="source", required=True); s.add_argument("--name", required=True)
    s = add("start", cmd_start, "Create a run folder and record the start time")
    s.add_argument("workspace"); s.add_argument("case"); s.add_argument("version", help='v0, v1, ... or "none"')
    s = add("finish", cmd_finish, "Record the end time of a run")
    s.add_argument("workspace"); s.add_argument("run", help="the folder that start printed")
    s = add("blind", cmd_blind, "Copy runs into shuffled, unnamed folders for graders")
    s.add_argument("workspace"); s.add_argument("--round", type=int, required=True)
    s.add_argument("--runs", nargs="+", required=True, help="all:v0 (all tuned cases) or case:v1")
    s = add("score", cmd_score, "Compare two versions graded in one round and name the next step")
    s.add_argument("workspace"); s.add_argument("--round", type=int, required=True)
    s.add_argument("--new", required=True); s.add_argument("--old", required=True)
    s.add_argument("--change", action="append", help='"name=Q1,W2": show the checks a change was meant to fix')
    s.add_argument("--after-deep-dive", action="store_true")
    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
