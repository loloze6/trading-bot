"""How much smaller are the gains in 2022-24 than to 2021? Descriptive, written after recent.py's result (nothing is chosen on it).   VENV_PYTHON recent/shrink.py -> tables/shrink.json
Sharpe before costs, without the market's own move, of each variant (one way of each pair), old against new; and what the costs took. Reads tables/variants.json only."""
import json
from pathlib import Path
import numpy as np
T = Path(__file__).resolve().parent / "tables"; R = json.loads((T / "variants.json").read_text()); S = lambda e, k: e[k] / (e["days"] / 365) ** .5
W = [o for o in R if o["believed"] and (o.get("old") or {}).get("t before costs") is not None and (o.get("new") or {}).get("t before costs") is not None]; k = "t before costs, no market"; O = {}
for n, q in (("all", W), ("t before costs, no market, of 2 or more to 2021", [o for o in W if o["old"][k] >= 2]), ("the same, -2 or less", [o for o in W if o["old"][k] <= -2]), ("between", [o for o in W if abs(o["old"][k]) < 2])):
    a, b = (np.array([S(o[e], k) for o in q]) for e in ("old", "new")); c, d = (np.array([o[e]["sharpe"] for o in q]) for e in ("old", "new")); O[n] = {"variants": len(q), "sharpe before costs, no market: old, new": [round(float(np.mean(x)), 2) for x in (a, b)], "same sign, of 100": round(100 * float((a * b > 0).mean())), "sharpe after costs: old, new": [round(float(np.mean(x)), 2) for x in (c, d)], "earn after costs in 2022-24, of 100": round(100 * float((d > 0).mean()))}
M = [o for o in R if o["name"].startswith("size minutes")]; b = max(M, key=lambda o: o["new"]["t"]); O["breaks and states on minutes"] = {"variants": len(M), "best in 2022-24": [b["name"], b["new"]["t"]], "earn in 2022-24, of 100": round(100 * np.mean([o["new"]["t"] > 0 for o in M]))}
u = next(o for o in R if o["name"] == "premium avg24 long"); O["us_buyers (avg24 long)"] = {e: {x: u[e][x] for x in ("t", "sharpe", "late sharpe", "years")} for e in ("old", "new")}
(T / "shrink.json").write_text(json.dumps(O, indent=1) + "\n"); print(json.dumps(O, indent=0))
