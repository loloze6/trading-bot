"""REPLAY_FOLLOWUP part 1, the reading: the replay's 466 ideas, step 6 from the record's regime columns under the pinned
venv (step6_pinned/) against the replay's stored step 6 (replay/: pandas 3.0.5), per regime; the paying set written to
paying.txt (one `<run>__<id>` per line) and its duplicates (the same five measures to the 12th digit).
  python3 read_pinned.py"""
import collections, json
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPLAY = HERE.parents[1] / "topics/57_review/regime_retest/replay"
rows = []
for f in sorted((HERE / "step6_pinned").glob("*.json")):
    old = json.loads((REPLAY / f.name).read_text())
    new = json.loads(f.read_text())
    vals = {m["measure"]: m["value"] for m in new["measures"]}
    rows.append({"key": f.stem, "regime": " ".join(x for x in (old["trend"], old["swing"]) if x),
                 "stored": old["after"]["step6"] == "profitable enough", "pinned": new["status"] == "profitable enough",
                 "same": old["step6_result"] == new, "fails": [m["measure"] for m in new["measures"] if not m["passed"]],
                 "sig": tuple(round(vals[k], 12) for k in sorted(vals))})
print(f"{len(rows)} ideas; step 6 identical in every value: {sum(r['same'] for r in rows)}; status changed: "
      f"{sum(r['stored'] != r['pinned'] for r in rows)} ({sum(r['stored'] and not r['pinned'] for r in rows)} pay no more, "
      f"{sum(r['pinned'] and not r['stored'] for r in rows)} pay now)")
print("\n| Ideas naming | Ideas | Pay, stored (pandas 3.0.5) | Pay, pinned venv | lost | gained |\n|---|---|---|---|---|---|")
for g in ["all"] + sorted({r["regime"] for r in rows}):
    s = [r for r in rows if g == "all" or r["regime"] == g]
    print(f"| {g} | {len(s)} | {sum(r['stored'] for r in s)} | {sum(r['pinned'] for r in s)} | "
          f"{sum(r['stored'] and not r['pinned'] for r in s)} | {sum(r['pinned'] and not r['stored'] for r in s)} |")
print("\nStatus changed:")
for r in rows:
    if r["stored"] != r["pinned"]:
        print(f"  {r['key']} [{r['regime']}]: {'pays no more' if r['stored'] else 'pays now'}; fails {r['fails']}")
pay = [r for r in rows if r["pinned"]]
(HERE / "paying.txt").write_text("".join(r["key"] + "\n" for r in pay))
groups = collections.defaultdict(list)
for r in pay:
    groups[r["sig"]].append(r["key"])
print(f"\nPaying (pinned): {len(pay)} ideas, {len(groups)} distinct books by their five measures")
for keys in groups.values():
    if len(keys) > 1:
        print("  the same book:", "; ".join(keys))
