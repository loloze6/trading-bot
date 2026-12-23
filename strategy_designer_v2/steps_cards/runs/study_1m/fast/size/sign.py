"""Size, fourth question: does the state of the size (calm or agitated) decide the WAY to bet: with the move in calm, against it in agitation?
  VENV_PYTHON sign.py A|B      -> sign.json
RULES AND BAR, written and committed before any result (the time is the commit's). Known when written: after a calm breaks go on (25 coins 2018 to 2021, t 2.46; 2016 and 2017 on Kraken, t 2.09), but on 124 other coins nothing is left
after costs from 2019 (t 0.96); in every sample calm > all > agitated; in agitation following loses 140 bps a trade and betting against earns nothing either, with a protection each time.
- A. In agitation the protection may be what loses (the price crosses both ways). Bet against the break as in states.py (levels `swing` and `range`, every 4 hours, held 24 or 72 hours), WITHOUT protection. Entry: a market order at the worse
  price; or an order resting at the level, filled only if the price goes 2 bps beyond, at the maker fee for the entry alone. 8 variants. Without protection a trade can lose without limit: its worst trade is shown.
- B. No order at a level at all, judged by fast.py on the traded prices' own panel (Kraken, 2016 to 2021), 4-hour bars. Signal: the coin's move of the last 4 or 24 hours, in its usual moves (30 days), cut at 1. Bet with it in calm; against
  it in agitation; or both together. Held 4 hours, or 24 (the mean of the last 6 signals). 12 variants. Beside each: the same on Binance's candles.
- 20 variants, 99 in all. **Bar for up to 100: t at least 3.3** after costs and funding, sharpe above 0 in 3 of the 4 years 2018 to 2021, still earning one bar late (A: one hour), and for B a t of at least 2 on Binance too.
- Expected: A: before costs +30 to +100 bps, after costs a Sharpe under 1, with rare large losses. B: the sign is right in both states, 5 to 15 bps a dollar traded, so at most the cost; both together the best.
Why this can't leak: the state uses the hours closed by the bar's end, its limits the year before the month; fast.py shifts the position one bar."""
import json, sys
import numpy as np, pandas as pd
import minutes, fast, states, candles
from breaks import limits, HERE, line
def keep(r): f = HERE / "sign.json"; o = json.loads(f.read_text()) if f.exists() else {}; o.update(r); f.write_text(json.dumps(o, indent=1, default=float) + "\n")
JA = {f"{lv} hold {h}h against agitated, no protection, {e}": {"at": states.F4, "levels": lv, "valid": 4, "hold": h, "way": -1, "set": "agitated", "far": 1e6, **({"rest": 2e-4, "cost": (fast.COST + fast.MAKER) / 2} if e == "resting" else {})} for lv in ("swing", "range") for h in (24, 72) for e in ("market", "resting")}
def signals(px1):
    C = px1["close"]; a = C.pct_change(fill_method=None).abs(); u = a.rolling(720, min_periods=600).mean(); q = a.rolling(24, min_periods=20).mean() / u; lo, hi = limits(q, .2), limits(q, .8); calm, agi = q.lt(lo, axis=0), q.gt(hi, axis=0); out = {}
    for n in (4, 24):
        m = ((C / C.shift(n) - 1) / (u * n ** .5)).clip(-1, 1)
        for s, w in (("calm with", calm * 1.), ("agitated against", agi * -1.), ("both", calm * 1. - agi * 1.)):
            x = (m * w).where(q.notna()); x = x[x.index.hour % 4 == 3]; x.index = x.index - pd.Timedelta("3h")      # known at the end of the 4-hour bar
            for hold in (1, 6): out[f"last {n}h, {s}, held {4 * hold}h"] = x.fillna(0).rolling(hold, min_periods=1).mean()
    return out
if __name__ == "__main__":
    if sys.argv[1] == "A":
        r, _, T = states.run({**JA, **{k + " LATE": {**j, "late": 60} for k, j in JA.items() if "market" in k}}); print("variant | trades | right | win/loss | gross bps | net bps | fill bps | sharpe gross | sharpe | t | late | years | worst trade %, with the bot"); keep(r)
        for k in JA: v = r[k]; w = r.get(k + " LATE", {}); print(k, "|", line(v), "|", w.get("after costs"), w.get("sharpe"), "|", *v["sharpe by year"].values(), "|", round(100 * T[k].net.min()), v["beside the bot"]["correlation, 7 days"])
    else:
        S = {"Kraken": (signals(fast.panel("1h")), fast.panel("4h")), "Binance": (signals(candles.panel("1h")), candles.panel("4h"))}; R = {}; print("variant | gross a dollar bps, sharpe gross, sharpe, t, one bar late | Binance the same | years on Kraken | with the bot")
        for k in S["Kraken"][0]:
            for v in S: R[f"{v}: {k}"] = fast.judge(S[v][0][k], S[v][1], k, save=False, verbose=False)
            g = lambda v: " ".join(str(R[f"{v}: {k}"]["as decided"][x]) for x in ("earned per dollar traded, bps (cost 9.5)", "sharpe before costs", "sharpe", "t")) + f' {R[f"{v}: {k}"]["1 bar late"]["sharpe"]}'; o = R[f"Kraken: {k}"]["as decided"]; print(k, "|", g("Kraken"), "|", g("Binance"), "|", *o["sharpe by year"].values(), "|", o["beside the bot"]["correlation, 7 days"])
        keep(R)
