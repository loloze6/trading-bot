"""How much money must be kept for direction 5's waiting purchases? ARITHMETIC ONLY, asked by the study session: no variant, and it changes nothing in mix.py, which stays as accepted (0a49a39778d).   VENV_PYTHON size/reserve.py   -> size/reserve.json
Written before its figures. Days to 2021-12-31.
- Known (limits/size.json, valued by the minute, fills 20 bps beyond): at size 1 the most filled together was 0.67 of the account (our coins; worst hour -11.8 %) and 0.58 (25 most traded at the time; worst hour -13.0 %). At size 1 each of the n coins has an order of 1/n
  waiting nearly always: if ALL filled, 1.00 of the account, more than ever seen. Gains, losses and money are proportional to the size: making the orders smaller alike BEFORE placing them is a smaller size, nothing else.
- Table 1, the reserve R = 67, 40, 25 % (the most money ever filled together): size, money if all orders fill, worst hour, gain a day whole and half.
- Table 2, beside the bot (its size: mix.py's swing alone, 1.3 % a day, and never over its room / 0.18, the most it ever held at size 1). KEPT APART: the bot's room is 1 - R, always. SHARED: the bot's room is 1, and each day the purchases are placed for what the bot's
  position at the last close leaves free, at most R. Days are midnights' (the bot moves inside the day too: SHARED is a little flattering).
- The condition: loss in one hour = hit x (bot's longs + purchases filled) <= 20 %, hit = worst hour's loss / money filled. Printed for both lists.
Why this can't leak: sizes from the days before; the positions of the close before."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent)); import mix, fast
F = mix.F; bot, lim = mix.past("9.5")["bot"], mix.past("9.5")["limits"]; X = pd.read_csv(F / "bot_positions_to_2021.csv.gz", parse_dates=["day"]); assert X.day.max() <= pd.Timestamp("2021-12-31"); n = X.groupby("day").coin.nunique(); net = X.groupby(["day", "coin"]).held.sum(); use, longs = net.abs().groupby("day").sum() / n, net.clip(lower=0).groupby("day").sum() / n
sw = .013 / mix.swing(bot); d0 = "2018-11-01"; ix = bot[d0:].index; bot, lim, use, longs, sw = (z.reindex(ix).fillna(0) for z in (bot, lim, use, longs, sw)); half = lim - .5 * lim.mean(); g = lambda d: round(100 * float(np.expm1(np.log1p(d).mean())), 3); R = {}
hit = {"our coins": .118 / .67, "most traded at the time": .130 / .58}; R["hit: share of the filled money lost in the worst hour"] = {k: round(v, 3) for k, v in hit.items()}; R["longs + purchases filled may be at most, x the account, for 20 % in an hour"] = {k: round(.2 / v, 2) for k, v in hit.items()}
for r in (.67, .40, .25): s = r / .67; R[f"alone, R {r:.0%}"] = {"size": round(s, 2), "if all orders fill": round(s, 2), "worst hour %, our coins; most traded (0.58 at size 1)": [round(-11.8 * s, 1), round(-13.0 * s, 1)], "all fill, same hit %": [round(-100 * hit[k] * s, 1) for k in hit], "a day %, whole, half": [g(s * lim), g(s * half)]}
def row(b, l): return {"the bot's part a day %": g(b * bot), "together, whole": g(b * bot + l * lim), "together, HALF": g(b * bot + l * half), "sharpe HALF": fast.sh(b * bot + l * half), "worst fall %, midnights, HALF": round(100 * mix.fall(b * bot + l * half), 1), "most longs + purchases seen possible": round(float((b * longs + l * .67).max()), 2)}
full = sw.clip(upper=1 / .18); R["the bot alone"] = row(full, 0 * full)
for r in (.67, .40, .25):
    R[f"KEPT APART, R {r:.0%}"] = row(sw.clip(upper=(1 - r) / .18), pd.Series(r / .67, ix)); free = (1 - full * use).clip(lower=0); l = np.minimum(r, free) / .67; R[f"SHARED, R {r:.0%}"] = {**row(full, l), "days the purchases are cut, of 100": round(100 * float((free < r).mean()))}
u = full * use; R["the bot's money at work at that size: average, 95th, 99th of 100, most"] = [round(float(v), 2) for v in (u.mean(), u.quantile(.95), u.quantile(.99), u.max())]; w = lim.abs().nlargest(20).index; R["the same on the purchases' 20 largest days; its longs there"] = [round(float(u[w].mean()), 2), round(float((full * longs)[w].mean()), 2), "most", round(float((full * longs)[w].max()), 2)]
z = Path("/tmp/claude-0/s/995964293294/scratchpad/ins.json")
if z.exists():
    k = {x["symbol"]: x for x in json.loads(z.read_text())["instruments"]}; cs = [("XBT" if c == "BTC" else c) for c in fast.COINS]; first = lambda x, a: (x.get(a) or [{}])[0].get("initialMargin"); v = {a: [first(k[f"PF_{c}USD"], a) for c in cs if f"PF_{c}USD" in k] for a in ("marginLevels", "retailMarginLevels")}; R["Kraken's margin today, smallest size step: least, most (our coins)"] = {a: [min(q), max(q), len(q)] for a, q in ((a, [t for t in b if t is not None]) for a, b in v.items()) if q}
for a, b in R.items(): print(a, b)
(Path(__file__).resolve().parent / "reserve.json").write_text(json.dumps(R, indent=1, default=float) + "\n")
