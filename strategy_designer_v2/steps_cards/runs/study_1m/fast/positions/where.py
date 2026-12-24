"""Where do the two ideas' gains come from? A diagnosis on 2022 to 2024, no variant, nothing chosen on it.   /root/venv/bin/python -W ignore positions/where.py   -> positions/tables/where.json
Average gain of the coin over the NEXT hour while the signal is on, before costs, in bps per 24 h, by the way of the signal and the state of the price when it is on; share of time long and short; what is left once the MARKET
(the 25 coins held equally), the price twin and the bot are taken out; the longs against the market's own days. t: of the gain summed over each day (an average inside a day would weigh
a day that leaves its state after one hour as much as a full one, and leaving depends on the move itself: my first version did, its t were wrong). Why this can't leak: the state is known when the signal is; the gain is that of the next bar."""
import json
import numpy as np, pandas as pd
import stands as S, ideas as I
fast = I.fast; C = fast.panel("1h", late=True)["close"]["2021-06":]; m = I.metrics(C.columns); px = {"close": C, "bar": "1h", "from": fast.FIRST}; W, z = S.two(C, m); r = C.pct_change(fill_method=None).shift(-1)["2022":]; z = z["2022":]; out = {}
bot = pd.read_csv(S.HERE.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0].rename("bot"); D = {k: S.daily(w, px) for k, w in W.items()}; mk = r.mean(axis=1); day = mk.shift(1).resample("D").sum().rename("market")
state = {"price low (z under -1)": z < -1, "ordinary": z.abs() <= 1, "price high (z over 1)": z > 1}
def cell(on, s):
    g = (s * r).where(on); e = (s * r.sub(mk, axis=0)).where(on); n = C["2022":].notna().sum(axis=1); d = g.sum(axis=1).div(n).resample("D").sum(); q = e.sum(axis=1).div(n).resample("D").sum(); return {"coin-hours": int(on.sum().sum()), "bps in 24 h": round(24e4 * float(g.stack().mean())), "t": S.tt(d), "against the market, bps": round(24e4 * float(e.stack().mean())), "t ": S.tt(q)}
for k in S.TWO:
    w = W[k]["2022":]; o = {f"{n}, {a}": cell((w == s) & q, s) for n, q in state.items() for a, s in (("long", 1), ("short", -1))}
    o["all longs"], o["all shorts"] = cell(w == 1, 1), cell(w == -1, -1); o["average of the account long, short, %"] = [round(100 * float(((w == s) & C["2022":].notna()).sum(axis=1).div(C["2022":].notna().sum(axis=1)).mean()), 1) for s in (1, -1)]
    o["market, twin and bot taken out"] = S.own(D[k], [day, D["price twin"], bot]); o["longs only, market, twin and bot taken out"] = S.own(S.daily(W[k].clip(lower=0), px), [day, D["price twin"], bot]); o["shorts only, the same"] = S.own(S.daily(W[k].clip(upper=0), px), [day, D["price twin"], bot]); out[k] = o; print("\n##", k); [print("  ", a, b) for a, b in o.items()]
out["price alone"] = {f"{n}, long": cell(q & C["2022":].notna(), 1) for n, q in state.items()}; print("\n## price alone, always long"); [print("  ", a, b) for a, b in out["price alone"].items()]
(S.HERE / "tables/where.json").write_text(json.dumps(out, indent=1) + "\n")
