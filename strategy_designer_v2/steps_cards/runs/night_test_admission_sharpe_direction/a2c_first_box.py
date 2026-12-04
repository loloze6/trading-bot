"""Amendment 2 (c): which box the loop would target first on v11 (the latest analysis) under each reading of the
money left: today (every window), the rule (the most recent half: w17-w32), the operator's example (the last 14:
w19-w32); each ranked with the failed tries as the loop ranks (target_box.ranking). Read only; writes
a2c_first_box.json. Why this cannot leak: finished records read after the fact.

Ran on commit 7080e434551 (branch night-test-admission-sharpe-direction), which held the option `recent` (`analyse_portfolio.analyse(recent=True)`); on the operator's decision (2026-12-04) both options were rejected and their code not brought
(runs/NIGHT_20261204_INTEGRATION_RUN.md), so this script runs only from a checkout of that commit.
"""
import json, sys
from pathlib import Path
OUT = Path(__file__).resolve().parent
STEPS = OUT.parents[1]
sys.path.insert(0, str(STEPS / "common"))
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
sys.path.insert(0, str(STEPS / "orchestration" / "portfolio_analysis" / "helper"))
import analyse_portfolio as A  # noqa: E402

res_v = A.analyse("v11", out_dir=False, recent=True)
hcd, c, sup = res_v["holding_coin_days"], res_v["c"], res_v["supply"]
every = sorted(int(w) for w in c.w.unique())
failed = A.TB.failed_tries()
out = {"failed_tries": {f"{p} {s}": n for (p, s), n in failed.items()}}
for name, wins in (("today (every window)", every), ("rule (recent half)", A.recent_half(every)), ("example (last 14)", every[-14:])):
    d = A.direction(*A.money(hcd, c, wins), {"version": "v11", "read_on": f"w{wins[0]}-w{wins[-1]}", "weak_windows": []}, sup)
    rk = A.TB.ranking(d["table"], failed)
    out[name] = {"windows": f"w{wins[0]}-w{wins[-1]}", "by_money": f"{d['regime']} {d['side']}" if d["regime"] else "none",
                 "first_ranked_above_0": next((f"{r['regime']} {r['side']}" for r in rk if r["ranked"] > 0), "none"),
                 "ranking": [{k: r[k] for k in ("regime", "side", "need", "supply", "score", "failed", "ranked")} for r in rk]}
    print(name, out[name]["windows"], out[name]["by_money"], "| ranked first:", out[name]["first_ranked_above_0"],
          [(r["regime"] + " " + r["side"], r["score"], r["ranked"]) for r in rk[:4]], flush=True)
assert res_v["direction"]["need_from"]["read_on"] == "the most recent half of the windows (w17-w32)"
assert res_v["direction"]["table"] == A.direction(*A.money(hcd, c, A.recent_half(every)), {}, sup)["table"]
json.dump(out, open(OUT / "a2c_first_box.json", "w"), indent=1)
