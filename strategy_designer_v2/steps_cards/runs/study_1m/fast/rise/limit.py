"""Dig 1, asked by the study session (2026-12-24, after days.md): what LIMITS the worst days without seeing them? AN OBSERVATION, 2022-01 to 2026-08, each year apart; no rule is chosen.   VENV_PYTHON rise/limit.py -> rise/limit.json, rise/limit.md
Written before anything here was computed. Days, best and worst tenth, ranks: days.py's. At 00:00 UTC a holder of the average coin is IN for the day or OUT, by what is known then:
 agitated (rank over 0.6) | agitated over its middle (rank over 0) | not calm (rank over -0.6) | hot (agitated and up over 30 days) | up over 30 days | agitated and up over the last 24 h
FOR EACH, by year: days in, of 100; best and worst days lived through, of 100; the sum of the moves lived, % (no cost); the deepest fall of that sum, against holding always; the usual swing of the days in over the days out.
LUCK: the same IN days slid against the moves inside the year, 1,000 times: best less worst lived through, and the sum, in errors from what the same number of days gives.   CELLS: 6 states x 5 years.
GUESS: agitation keeps more best than worst days in 2023-24 and as many of both in 2022, 2025, 2026; what limits the worst days is only being in less often; the sum lived in the weak years is under 0 for all six.
Why this can't leak: the states are ranks that look back, read at 00:00; the day follows."""
import json
import numpy as np, pandas as pd
import observe as O, days as Q
R, y, Y, best, worst = Q.R, 100 * Q.y, Q.Y, Q.best, Q.worst; rng = np.random.default_rng(5); a = R["agitation"]; S = Q.D["signals"].reindex(R.index)
IN = {"always": a > -9, "agitated": a > .6, "agitated over its middle": a > 0, "not calm": a > -.6, "hot": Q.D["hot"].astype(bool).reindex(R.index).fillna(False), "up over 30 days": S["move 720"] > 0, "agitated and up over 24 h": (a > .6) & (S["move 24"] > 0)}; out = {}
deep = lambda v: float((np.cumsum(v) - np.maximum.accumulate(np.r_[0, np.cumsum(v)])[1:]).min())
for n, w in IN.items():
    out[n] = {}
    for k in O.YEARS:
        i = Y == k; ww, v, b, z = w[i].to_numpy(), y[i].to_numpy(), best[i].to_numpy(), worst[i].to_numpy(); f = lambda ww: (100 * ww[b].mean() - 100 * ww[z].mean(), v[ww].sum()); r = np.array([f(np.roll(ww, j)) for j in rng.integers(5, len(ww) - 5, 1000)]); x = np.array(f(ww)); e = (x - r.mean(0)) / np.where(r.std(0) > 0, r.std(0), np.nan)
        out[n][str(k)] = {"days in, of 100": round(100 * ww.mean()), "best lived": round(100 * ww[b].mean()), "worst lived": round(100 * ww[z].mean()), "best less worst, errors": round(float(np.nan_to_num(e[0])), 1) if n != "always" else 0.0, "sum lived, %": round(float(v[ww].sum())), "errors": round(float(e[1]), 1) if n != "always" else 0.0, "deepest fall": round(deep(np.where(ww, v, 0))), "swing in over out": round(float(v[ww].std() / v[~ww].std()), 2) if (~ww).sum() > 9 else None}
(O.HERE / "limit.json").write_text(json.dumps(out, indent=1) + "\n"); t = "Observed, 2022-01 to 2026-08: proves nothing alone. Days in; best / worst days lived through, of 100 (errors of the gap); sum of the moves lived, % (errors), deepest fall; swing of the days in over the days out\n\n| In when | " + " | ".join(map(str, O.YEARS)) + " |\n|" + "---|" * 6 + "\n"
t += "\n".join(f"| {n} | " + " | ".join(f"{v['days in, of 100']}; {v['best lived']} / {v['worst lived']} ({v['best less worst, errors']:+.1f}); {v['sum lived, %']:+d} ({v['errors']:+.1f}), {v['deepest fall']}; {v['swing in over out']}" for v in o.values()) + " |" for n, o in out.items()) + "\n"; (O.HERE / "limit.md").write_text(t); print(t)
