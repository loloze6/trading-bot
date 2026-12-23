"""Wave 3: the gap and the funding as a CONDITION for the bot's own bets.  STUDY_CACHE=/root/premium_cache VENV_PYTHON wave3.py -> wave3.json
THE RULES, written and committed before the run (2026-12-24). The bot = its replay without hindsight (replay_days.py: the 25 research coins' positions, day by day,
2018-09 to 2021-12), played by fast.py on daily bars at 9.5 bps and funding. First proof: its days follow bot_daily.csv.gz (correlation over 0.9), else stop.
At each day's end, with the hour that ends then:
    crowd      a long is left out where the coin's Binance premium (24 h average) has z over 1, a short where z under -1        (and the other way round)
    paid       the same with the coin's last 24 hours of funding                                                               (and the other way round)
    market     the same for every coin at once with Deribit's BTC funding of 8 hours                                            (and the other way round)
    us shorts  no short while `us_buyers` is on (wave2.py avg24 long)
    us longs   longs x 1.5 and no short while it is on
- 8 variants, 77 in all: THE BAR stays t 3.3, on the DIFFERENCE between the conditioned bot and the plain one, both brought to the same swing; better in at least 3 of the
  years 2018 to 2021 (crowd and paid: from 2020, both years, then the question of wave1.py), and one day late the difference is still above 0.
- WRONG if none passes: the gap does not sort the bot's bets either. What I expect: `crowd` and `paid` help a little, under the bar (a trend's best days are crowded too).
Why this can't leak: the position of day D+1 is decided at D's end on signals complete then; replay days after 2021-12-31 are cut as soon as they are read."""
import json, sys, numpy as np, pandas as pd, wave1 as w, wave2 as w2
fast = w.fast; sys.argv = sys.argv[:1]; import replay_days as rd
d = rd.load().reset_index(); d["day"] = pd.to_datetime(d["day"]); d = d[d.day <= fast.CHOOSE]; d["coin"] = d.coin.str.removesuffix("USD"); print("columns", list(d.columns))
px = fast.panel("1d"); C = px["close"]; p = d.pivot(index="day", columns="coin", values="p").reindex(index=C.index, columns=C.columns).fillna(0); p = p / p.abs().max().max(); pos = p.shift(-1).fillna(0)     # p = the position held during its day: decided at the close before
def days(pos, k=0): h, r, g, c, f, t, n = fast.run(pos, px, k); return ((g - c - f).sum(axis=1) / n).fillna(0)["2018-09-03":]
plain = days(pos); bot = pd.read_csv(w.HERE.parent / "bot_daily.csv.gz", index_col=0, parse_dates=True).bot[:fast.CHOOSE]; cc = plain.corr(bot.reindex(plain.index)); print("the bot played here: Sharpe", fast.sh(plain), "| the committed one", fast.sh(bot), "| correlation", round(cc, 3)); assert cc > .9
S = w.signals(w2.px); b = w.load("binance"); ix, co = w2.ix, w2.co; P = sum(b["premium", k] for k in ("open", "high", "low", "close")) / 4; end = lambda x: x[x.index.hour == 23].set_axis(x.index[x.index.hour == 23].normalize()).reindex(index=C.index, columns=C.columns)
crowd = end(w.z(P.reindex(index=ix, columns=co).rolling(24, min_periods=20).mean())); paid = end(w.z(S["fund"][1])); market = end(S["derifund"][1]); us = end(w2.build()["avg24 long"]).fillna(0) > 0
cut = lambda q, s=1: pos.where(~(((pos > 0) & (s * q > 1)) | ((pos < 0) & (s * q < -1))), 0)
V = {"crowd left out": cut(crowd), "crowd left out, reversed": cut(crowd, -1), "paid left out": cut(paid), "paid left out, reversed": cut(paid, -1), "market left out": cut(market), "market left out, reversed": cut(market, -1),
     "us shorts": pos.where(~(us & (pos < 0)), 0), "us longs": (pos.where(~(us & (pos < 0)), 0) * (1 + .5 * us)) / 1.5}
R, pl1 = {}, days(pos, 1)
for k, v in V.items():
    diff = lambda a, b: (a / a.std() - b / b.std())
    a = days(v); moved = (v.fillna(0) / v.abs().max().max() - pos / pos.abs().max().max()).abs().sum(axis=1).reindex(a.index) > 1e-12; s = moved.idxmax(); a = a[s:]; q = plain[s:]; x = diff(a, q); l = diff(days(v, 1)[s:], pl1[s:]); t = lambda x: round(float(x.mean() / x.std() * len(x) ** .5), 2)
    R[k] = {"from": f"{s:%Y-%m-%d}", "t of the difference": t(x), "one day late": t(l), "sharpe": fast.sh(a), "plain": fast.sh(q), "by year, with and plain": {int(y): [fast.sh(g), fast.sh(q[g.index])] for y, g in a.groupby(a.index.year)}, "money kept %": round(100 * float(v[s:].abs().sum().sum() / v.abs().max().max() / (pos[s:].abs().sum().sum() / pos.abs().max().max())), 1)}; print(k, R[k], flush=True)
(w.HERE / "wave3.json").write_text(json.dumps(R, indent=0) + "\n")
