"""REPLAY_FOLLOWUP part 2, the reading: the fresh step 5 of the paying ideas (paying.txt), per regime; the cost and the
attempts (step5_logs/); the regime check by code (result.json, regime_check); every program checked by
runs/regime_contract/check_program.py; the duplicates (read_pinned.py's groups) and their statuses; confirmed.txt.
  python3 read_step5.py"""
import collections, json, re, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
REPLAY = STEPS / "topics/57_review/regime_retest/replay"
keys = (HERE / "paying.txt").read_text().split()
rows = []
for k in keys:
    run, rid = k.split("__", 1)
    v = STEPS / "05_verification" / f"replay_{run}" / "verdicts" / rid
    res = json.loads((v / "result.json").read_text())
    log = (HERE / "step5_logs" / f"{k}.txt").read_text()
    old = json.loads((REPLAY / f"{k}.json").read_text())
    rows.append({"key": k, "regime": " ".join(x for x in (old["trend"], old["swing"]) if x),
                 "status": (v / "verdict.md").read_text().split("status: ", 1)[1].split("\n")[0].strip() if "status: " in (v / "verdict.md").read_text() else res.get("status"),
                 "before": old["before"]["step5"], "regime_check": res.get("regime_check"),
                 "cost": sum(float(x) for x in re.findall(r"model call: [^\n]*?; ([0-9.]+) USD", log)),
                 "calls": len(re.findall(r"model call: ", log)), "program": v / "measure.py"})
print(f"{len(rows)} verdicts; {sum(r['calls'] for r in rows)} model calls; {sum(r['cost'] for r in rows):.4f} USD")
print("Statuses:", dict(collections.Counter(r["status"] for r in rows)))
sts = ["confirmed", "inconclusive", "no effect", "not observable", "mismatch"]
print("\n| Ideas naming | Paying (pinned) | " + " | ".join(sts) + " |\n|---|---|" + "---|" * len(sts))
for g in ["all"] + sorted({r["regime"] for r in rows}):
    s = [r for r in rows if g == "all" or r["regime"] == g]
    print(f"| {g} | {len(s)} | " + " | ".join(str(sum(r["status"] == x for r in s)) for x in sts) + " |")
rc = collections.Counter((r["regime_check"] or {}).get("passed") if isinstance(r["regime_check"], dict) else r["regime_check"] for r in rows)
print("\nRegime check by code (result.json regime_check, passed):", dict(rc))
shares = [r["regime_check"].get("share") for r in rows if isinstance(r["regime_check"], dict) and r["regime_check"].get("share") is not None]
if shares:
    print(f"  share of active bars in the plan's regime: min {min(shares):.3f}, max {max(shares):.3f}")
print("\nStored step 5 (old rule, the night's own run) -> fresh:", dict(collections.Counter((r["before"], r["status"]) for r in rows)))
p = subprocess.run([sys.executable, str(STEPS / "runs/regime_contract/check_program.py")] + [str(r["program"]) for r in rows], capture_output=True, text=True)
print("\ncheck_program.py on the programs (last lines):\n" + "\n".join(p.stdout.strip().splitlines()[-4:]))
print("\nThe same book under several names (read_pinned.py), their statuses:")
for line in (HERE / "read_pinned.md").read_text().splitlines():
    if line.strip().startswith("the same book:"):
        ks = line.split(":", 1)[1].strip().split("; ")
        print("  " + "; ".join(f"{k.split('__')[1][:40]}: {next(r['status'] for r in rows if r['key'] == k)}" for k in ks))
conf = [r["key"] for r in rows if r["status"] == "confirmed"]
(HERE / "confirmed.txt").write_text("".join(k + "\n" for k in conf))
print(f"\nconfirmed and paying: {len(conf)} (confirmed.txt)")
