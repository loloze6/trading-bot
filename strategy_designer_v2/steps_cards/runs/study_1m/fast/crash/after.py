"""Readings AFTER the result (fills.json was read first; its written answer stays).   VENV_PYTHON crash/after.py -> crash/after.json
 1 ARE THE FAR BEST PRICES REAL? For each coin and side whose best price was over 2 % from the mark 20 s after a moment: the first market trade of the next 60 seconds that took that side (trades with no order behind them cannot be told here; a trade over 25 % from the mark is left out). Real if it was made
   at the best price seen or beyond, or within 1 % of it.
 2 IF SUCH AN HOUR FELL AT MIDNIGHT, when the daily strategies trade: the average cost of any order at the two moments of 2025-10-10 (250 USD, both sides, all coins) times what the bot orders on a middle and on a heavy midnight (daily strategies, bot_positions_from_2022.csv.gz, size 9.96, x 0.82 sent),
   today and with each check. One hour seen once: an illustration, no probability.
 3 The most any check could have saved on one order of the bot's largest size at these moments."""
import json, pickle, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd, fills as F
B = pickle.loads(F.S.read_bytes()); first = json.loads((F.HERE / "listed.json").read_text()); T = F.times(); live = lambda c, t: t >= F.ms(first[c]); out = {}
def trade(a):
    c, t, s = a; q = B[(c, t)]; b = (q["asks"] if s > 0 else q["bids"])[0][0]
    for e in F.R.get(f"{F.R.URL}history/v3/market/PF_{F.sym(c)}USD/executions?since={t}&before={t + 60000}&sort=asc&count=500")["elements"]:
        x = e["event"]["Execution"]["execution"]; p = float(x["price"])
        if (1 if x["takerOrder"]["direction"] == "Buy" else -1) == s and abs(p / q["mark"] - 1) < .25: return s * (p / b - 1) * 100, s * (p / q["mark"] - 1) * 100, s * (b / q["mark"] - 1) * 100
    return None
J = [(c, t + F.LATE, s) for t in T for c in F.COINS if live(c, t) and not F.bad(B.get((c, t + F.LATE))) for s in (1, -1) if 2 < F.away(B[(c, t + F.LATE)], s) < 1e9]
with ThreadPoolExecutor(8) as ex: R = list(ex.map(trade, J))
k = [r for r in R if r]; out["1 far best prices"] = {"coin-sides": len(J), "of 2025-10-10": sum(str(pd.Timestamp(j[1], unit="ms"))[:10] == "2025-10-10" for j in J), "a trade on that side within 60 s": len(k), "at that best price, beyond, or within 1 % of it": sum(r[0] >= -1 for r in k), "trade against best, %: middle, worst for us": [round(float(np.median([r[0] for r in k])), 2), round(min(r[0] for r in k), 1)], "distance from the mark, middle, %: the best price; the trade": [round(float(np.median([r[2] for r in k])), 1), round(float(np.median([r[1] for r in k])), 1)]}
P = pd.read_csv(F.HERE.parent / "bot_positions_from_2022.csv.gz", usecols=["day", "coin", "bar", "traded"], parse_dates=["day"]); n = P.groupby("day").coin.nunique(); m = P[P.bar == "1d"].groupby("day").traded.sum().reindex(n.index).fillna(0) / n * 9.96 * .82; o = {"midnight orders, share of the account, middle, 95 of 100": [round(100 * float(m.quantile(q))) for q in (.5, .95)]}
for t in ("2025-10-10 21:00", "2025-10-10 22:00"):
    v = {}
    for X in (None, *F.XS): c = [x["cost"] for k in F.COINS if live(k, F.ms(t)) for s in (1, -1) if (x := F.cost(B, k, F.ms(t), s, 250, X))]; v["today" if X is None else f"check {X} %"] = {"average cost, bps": round(float(np.mean(c))), "middle midnight, % of the account": round(float(np.mean(c)) * float(m.quantile(.5)) / 100, 2), "heavy midnight": round(float(np.mean(c)) * float(m.quantile(.95)) / 100, 2)}
    o[t] = v
out["2 if it fell at midnight"] = o; big = .041; g = [(c, str(pd.Timestamp(t, unit="ms")), s, X, F.cost(B, c, t, s, 250)["cost"], F.cost(B, c, t, s, 250, X)["cost"]) for t in T for c in F.COINS if live(c, t) for s in (1, -1) for X in F.XS if F.cost(B, c, t, s, 250) and F.cost(B, c, t, s, 250, X)]; a, z = max(g, key=lambda r: r[4] - r[5]), min(g, key=lambda r: r[4] - r[5]); f = lambda r: {"coin, moment, side, X": r[:4], "today, with the check, bps": [round(r[4]), round(r[5])], "% of the account on an order of 4.1 %": round(big * (r[4] - r[5]) / 100, 2)}
out["3 one order of the bot's largest size: the most a check saves"], out["and the most it costs"] = f(a), f(z); (F.HERE / "after.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1))
