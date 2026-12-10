"""The exercise's score: each plan against the hand-made one (../helper/fixtures/expected_plans.json, written before),
five columns each (card, "Done when" 3). Writes score.md next to it.

  python3 score.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
E = json.loads((HERE.parent / "helper" / "fixtures" / "expected_plans.json").read_text())


def columns(e, p):
    s, c = p.get("spec") or {}, p.get("change") or {}
    if e["kind"] == "change":
        m = c.get("modifier") or {}
        return {"kind": p["kind"] == "change", "subject or change kind": c.get("kind") == e["change_kind"],
                "split": "spec" not in p, "baseline": "spec" not in p,
                "test or modifier": m.get("name") == e["modifier"] and m.get("setting") == e["setting"]}
    base = e["baseline"] == "any" or (s.get("baseline") == e["baseline"]
                                     and s.get("period_split", e.get("period_split")) == e.get("period_split", s.get("period_split"))
                                     and (s.get("filter") or {}).get("coins") == e.get("filter_coins", (s.get("filter") or {}).get("coins")))
    if "measure_in" in e:
        last = s.get("measure") in e["measure_in"]
    else:
        last = e.get("test", "any") == "any" or s.get("test") == e["test"]
    return {"kind": p["kind"] == "comparison", "subject or change kind": s.get("subject") == e["subject"],
            "split": set(e["split_includes"]) <= set(s.get("split") or []), "baseline": base, "test or modifier": last}


rows, total, cost = [], 0, 0.0
for h, e in E.items():
    if h.startswith("_"):
        continue
    p = json.loads((HERE / f"{h}.json").read_text())
    cost += p["cost"]
    if e.get("_scored") is False:
        ok = p["kind"] == "untestable" and (p.get("request") or {}).get("kind") == e["request_kind"] \
            and str((p.get("request") or {}).get("from", "9999")) < e["from_before"]
        rows.append(f"| {h} | {p['kind']} | not scored: untestable with a derivatives request from before 2022: {'yes' if ok else 'no'} |")
        continue
    c = columns(e, p)
    n = sum(c.values())
    total += n
    rows.append(f"| {h} | {p['kind']} | " + " | ".join("yes" if v else "**no**" for v in c.values()) + f" | {n}/5 |")
head = "| | kind | " + " | ".join(["kind ok", "subject or change kind", "split", "baseline", "test or modifier"]) + " | score |\n|---|---|---|---|---|---|---|---|\n"
md = f"# The exercise's score (written by score.py)\n\n{head}" + "\n".join(rows) + f"\n\n**Total: {total} of 30.** Model cost, all plans: {cost:.4f} USD.\n"
(HERE / "score.md").write_text(md)
print(md)
