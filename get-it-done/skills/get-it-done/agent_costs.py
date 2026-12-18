"""Time, turns, context and list-price cost of each subagent run in a Claude Code session.

Usage: python3 agent_costs.py [SUBAGENTS_DIR] [--match TEXT] [--gap SECONDS]
  SUBAGENTS_DIR  a session's subagents folder; default: the newest one under ~/.claude/projects
  --match TEXT   only agents whose brief contains TEXT (case ignored), for example "review agent"
  --gap SECONDS  a pause longer than this starts a new stretch, for example a re-review (default 300)

One line per stretch: start, agent id, minutes, model turns, the context of the first turn (the agent's fixed setup
plus the brief), the average context per turn, and the cost split into output, cache reads and cache writes.
Prices are list prices per million tokens; check them against the current price list before quoting them.
"""
import argparse, glob, json, os, re
from datetime import datetime

PRICE = {"opus": dict(i=4, o=20, r=0.20, w5=5, w1=8), "sonnet": dict(i=2, o=10, r=0.10, w5=2.5, w1=4),
         "haiku": dict(i=1, o=5, r=0.05, w5=1.25, w1=2)}


def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def brief(rows):
    for d in rows:
        if d.get("type") == "user":
            c = d["message"]["content"]
            return c if isinstance(c, str) else " ".join(b.get("text", "") for b in c if b.get("type") == "text")
    return ""


def stretches(rows, gap):
    ev = [d for d in rows if d.get("timestamp") and d.get("type") in ("user", "assistant")]
    out, cur = [], ev[:1]
    for a, b in zip(ev, ev[1:]):
        if (ts(b["timestamp"]) - ts(a["timestamp"])).total_seconds() > gap:
            out.append(cur)
            cur = []
        cur.append(b)
    return out + [cur]


def measure(rows):
    seen, ctx, cost = set(), [], dict(o=0.0, r=0.0, w=0.0)
    for d in rows:
        if d.get("type") != "assistant" or d["message"].get("id") in seen:
            continue
        m = d["message"]
        seen.add(m.get("id"))
        u = m.get("usage") or {}
        p = next((v for k, v in PRICE.items() if k in m.get("model", "")), PRICE["opus"])
        cc = u.get("cache_creation") or {}
        w5, w1 = cc.get("ephemeral_5m_input_tokens", 0), cc.get("ephemeral_1h_input_tokens", 0)
        if not cc:
            w1 = u.get("cache_creation_input_tokens", 0)
        ctx.append(u.get("input_tokens", 0) + u.get("cache_read_input_tokens", 0) + w5 + w1)
        cost["o"] += u.get("output_tokens", 0) * p["o"] / 1e6
        cost["r"] += (u.get("cache_read_input_tokens", 0) * p["r"] + u.get("input_tokens", 0) * p["i"]) / 1e6
        cost["w"] += (w5 * p["w5"] + w1 * p["w1"]) / 1e6
    return ctx, cost


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder", nargs="?")
    ap.add_argument("--match", default="")
    ap.add_argument("--gap", type=int, default=300)
    a = ap.parse_args()
    folder = a.folder or max(glob.glob(os.path.expanduser("~/.claude/projects/*/*/subagents")), key=os.path.getmtime)
    for f in sorted(glob.glob(os.path.join(folder, "agent-*.jsonl")), key=os.path.getmtime):
        rows = [json.loads(line) for line in open(f, encoding="utf-8")]
        text = re.sub(r"\s+", " ", brief(rows))
        if a.match.lower() not in text.lower():
            continue
        for part in stretches(rows, a.gap):
            ctx, c = measure(part)
            if not ctx:
                continue
            mins = (ts(part[-1]["timestamp"]) - ts(part[0]["timestamp"])).total_seconds() / 60
            print(f"{ts(part[0]['timestamp']):%d %H:%M} {os.path.basename(f)[6:14]} {mins:5.1f} min {len(ctx):3} turns "
                  f"first {ctx[0] / 1e3:4.0f}k avg {sum(ctx) / len(ctx) / 1e3:4.0f}k  ${sum(c.values()):5.2f} "
                  f"(out {c['o']:.2f} read {c['r']:.2f} write {c['w']:.2f}) | {text[:60]}")


if __name__ == "__main__":
    main()
