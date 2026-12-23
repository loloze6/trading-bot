"""Trying to break the one rule that reached the bar: `avg24 long` (wave2.py).  VENV_PYTHON attack.py -> attack.json     Days to 2021 only. Written before the run (2026-12-24).
Its result: t 3.69 (asked 3.3 for 63 variants), 3.11 one hour late, 2018 -0.48, 2019 0.16, 2020 1.39, 2021 2.89, beyond holding 2.12 (asked 2). "Buying only" was chosen after a look.
1. PLACEBO: the same buying hours moved in time, all together, by 2,000 random shifts (30 days at least, going round): same number, length and grouping of trades, the
   same coins and costs. Share of the shifts that reach the true rule's t, and its t beyond holding. HOLDS IF under 1 in 100 on both... over the whole period, and under
   5 in 100 on 2018 to 2021 alone (2017 left out: a year when everything rose).
2. NEIGHBOURS, 6 more variants (69 in all, bar 3.3 unchanged): z over 1.5 and 2.5; kept 12 and 48 h; the usual level read over 60 days; on BTC alone. None can replace the
   rule. HOLDS IF at least 5 of the 6 have t over 2.
3. BINANCE'S PRICES in place of Kraken's: HOLDS IF over 70 % of the gain a dollar traded.
4. THE FEW: t without its 5 and 10 best days, and without its best month. Shown. HOLDS IF t stays over 2 without the 5 best days (of about 250 with a position).
5. LATE by 2, 4, 8, 12 hours: a true slow effect fades slowly. Shown.
It goes to the study session as the final candidate only if 1 to 4 hold; if one fails, it is sent as what it is: reached the bar, broken by its own author.
Why this can't leak: as wave1.py; the shifts use future hours on purpose, as noise."""
import json, numpy as np, pandas as pd, wave1 as w, wave2 as w2
fast, px, C, ix, co, K = w2.fast, w2.px, w2.C, w2.ix, w2.co, w2.K; R = {}; tt = lambda x: round(float(x.mean() / x.std() * len(x) ** .5), 2)
def A(n=720, m=480):
    b, cb, bf, d = w.load("binance"), w.load("coinbase")["close"].reindex(ix), w.load("bitfinex")["close"], w.load("deribit"); gap = lambda a, k: w.z((a / k.reindex(ix) - 1).rolling(4).mean(), n, m)
    return w.z(pd.concat([gap(cb.BTC, K.BTC), gap(cb.BTC, bf.BTC), gap(cb.BTC, b["spot", "close"].BTC), gap(cb.BTC, d["index"].BTC), gap(cb.ETH, K.ETH)], axis=1).mean(axis=1), n, m)
every = lambda s: pd.DataFrame(np.repeat(s.to_numpy()[:, None], len(co), 1), ix, co).where(C.notna()); rule = lambda a, H=24, k=2: every(w.extreme(a, H, k).clip(lower=0)); a = A(); base = rule(a)
def days(pos, p=px, k=0): h, r, g, c, f, t, n = fast.run(pos, p, k); return ((g - c - f).sum(axis=1) / n).fillna(0).resample("D").sum()
d = days(base); on = (d != 0).idxmax(); d = d[on:]; assert abs(tt(d) - 3.69) < .03, tt(d)
# 1. one line for the market: every coin is held alike, so the book is the average coin's hour x position, less costs and funding of the average coin
h, r, g, c, f, t, n = fast.run(base * 0 + 1, px); M = ((r.where(h > 0, 0)).sum(axis=1) / n).fillna(0).to_numpy(); F = (f.sum(axis=1) / n).fillna(0).to_numpy(); s = w.extreme(a, 24).clip(lower=0).to_numpy(); i0 = ix.get_loc(on); D = ((ix[i0:] - on) // pd.Timedelta("1D")).to_numpy(); M, F, s = M[i0:], F[i0:], s[i0:]; Y = np.array([(on + pd.Timedelta(days=int(k))).year for k in range(D[-1] + 1)]) >= 2018
def play(s): q = np.concatenate([[0], s[:-1]]); x = np.bincount(D, q * (M - F) - fast.COST * np.abs(np.diff(q, prepend=0))); m = np.bincount(D, M); y = x - q.mean() * m; return [v.mean() / v.std() * len(v) ** .5 for v in (x, y, x[Y], y[Y])]
true = play(s); rng = np.random.default_rng(1); N = np.array([play(np.roll(s, k)) for k in rng.integers(720, len(s) - 720, 2000)])
for j, k in enumerate(("t", "t beyond holding", "t 2018-2021", "t beyond holding 2018-2021")): R[k] = {"true": round(true[j], 2), "shifts: middle": round(float(np.median(N[:, j])), 2), "95 of 100 under": round(float(np.quantile(N[:, j], .95)), 2), "of 100 shifts, as good": round(100 * float((N[:, j] >= true[j]).mean()), 1)}; print(k, R[k], flush=True)
only = pd.DataFrame(0.0, ix, co); only["BTC"] = base["BTC"]
for k, v in {"z 1.5": rule(a, 24, 1.5), "z 2.5": rule(a, 24, 2.5), "12 h": rule(a, 12), "48 h": rule(a, 48), "60 days": rule(A(1440, 960)), "BTC alone": only}.items(): x = days(v); x = x[(x != 0).idxmax():]; R[k] = {"t": tt(x), "2018-2021": tt(x["2018":])}; print(k, R[k], flush=True)
B = w.load("binance")["spot", "close"]; B = B[[c for c in co if c in B]].reindex(ix)["2017-08-17":].where(C.notna()); pk, pb = fast.panel_from(C[B.columns].where(B.notna())["2017-08-17":], "1h"), fast.panel_from(B, "1h")
for k, p in (("on Binance's prices", pb), ("Kraken's, same days and coins", pk)): o = fast.judge(base, p, k, save=False, verbose=False); R[k] = {x: o["as decided"][x] for x in ("t", "earned per dollar traded, bps (cost 9.5)", "sharpe by year")}; print(k, R[k], flush=True)
q = d.sort_values(ascending=False); mo = d.resample("ME").sum().idxmax(); R["without"] = {"days with a position": int((d != 0).sum()), "5 best days": tt(d.drop(q.index[:5])), "10 best": tt(d.drop(q.index[:10])), f"best month {mo:%Y-%m}": tt(d[d.index.to_period("M") != mo.to_period("M")]), "5 best and 5 worst": tt(d.drop(q.index[:5]).drop(q.index[-5:]))}; print(R["without"])
R["late, hours"] = {k: tt(days(base, k=k)[on:]) for k in (1, 2, 4, 8, 12)}; print("late:", R["late, hours"]); (w.HERE / "attack.json").write_text(json.dumps(R, indent=0) + "\n"); d.rename("ret").to_csv(w.HERE / "avg24_long_daily.csv", float_format="%.6g")
