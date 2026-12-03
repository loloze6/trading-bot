"""REPLAY_FOLLOWUP part 3, the reading: the 25 confirmed and paying ideas on the common data (25 portfolio coins, 32
windows): step 5 (the part 2 criterion, --measure) and step 6, per regime; the engine's seconds.
  python3 read_common.py"""
import collections, json
from pathlib import Path
HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
REPLAY = STEPS / "topics/57_review/regime_retest/replay"
rows = []
for k in (HERE / "confirmed.txt").read_text().split():
    run, rid = k.split("__", 1)
    r = json.loads((STEPS / "orchestration/common_record" / f"replay_{run}" / f"{rid}.json").read_text())
    old = json.loads((REPLAY / f"{k}.json").read_text())
    m = {x["measure"]: x["value"] for x in r["step6"]["measures"]}
    rows.append({"key": k, "regime": " ".join(x for x in (old["trend"], old["swing"]) if x), "s5": r["step5"]["status"],
                 "s6": r["step6"]["status"], "sharpe": m.get("sharpe_min"), "calmar": m.get("calmar_min"),
                 "fails": [x["measure"] for x in r["step6"]["measures"] if not x["passed"]],
                 "coins": len(r.get("coins_run") or []), "cw": sum((r.get("coin_windows") or {}).values()) if isinstance(r.get("coin_windows"), dict) else r.get("coin_windows"), "sec": r.get("seconds")})
both = lambda r: r["s5"] == "confirmed" and r["s6"] == "profitable enough"
print(f"{len(rows)} common records; engine and steps: {sum(r['sec'] or 0 for r in rows) / 3600:.1f} h in all, median {sorted(r['sec'] or 0 for r in rows)[len(rows) // 2]:.0f} s")
print("step 5 on the common data:", dict(collections.Counter(r["s5"] for r in rows)))
print("step 6 on the common data:", dict(collections.Counter(r["s6"] for r in rows)))
print(f"confirmed and paying on the common data: {sum(both(r) for r in rows)}")
print("step 6 fails:", dict(collections.Counter(f for r in rows for f in r["fails"])))
print("\n| Ideas naming | Confirmed and paying (part 2) | Step 5 confirmed, common data | Step 6 paying, common data | **Both** |\n|---|---|---|---|---|")
for g in ["all"] + sorted({r["regime"] for r in rows}):
    s = [r for r in rows if g == "all" or r["regime"] == g]
    print(f"| {g} | {len(s)} | {sum(r['s5'] == 'confirmed' for r in s)} | {sum(r['s6'] == 'profitable enough' for r in s)} | **{sum(both(r) for r in s)}** |")
print("\n| Idea | Regime | Coins, coin-windows | Step 5 | Step 6 | Sharpe | Calmar |\n|---|---|---|---|---|---|---|")
for r in sorted(rows, key=lambda r: (r["regime"], r["key"])):
    print(f"| {r['key'].split('__')[0].replace('_run', '')} {r['key'].split('__')[1][:45]} | {r['regime']} | {r['coins']}, {r['cw']} | {r['s5']} | {r['s6']} | {r['sharpe']:.2f} | {r['calmar']:.2f} |")
