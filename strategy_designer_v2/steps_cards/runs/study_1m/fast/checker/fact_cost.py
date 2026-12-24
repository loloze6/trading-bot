"""C15 and C16's table 1, rebuilt: what a cheaper trade would leave of the learning model, the whole bot, its hourly and its daily strategies, and small shared falls. Positions fixed, only the price of a trade changes; 2022-01 to 2026-08.
  CACHE=DIR VENV_PYTHON fact_cost.py   -> fact_cost.json     (needs fact_learn.py's files, fact_sides.py's rows, minute_fetch.py, falls_time_fetch.py; bot_daily.csv.gz, the study's own, only for the bot's usual swing before 2022)
LEARNING: fact_learn.py's account (perpetuals), all sayings and those opened in the state; flat costs of 0, 2, 5, 8, 9.5 bps a side in place of each coin's own; A MINUTE LATE at Kraken's mark: each trade also pays its coin's move from hh:00 to hh:01 on Binance's perpetual. THE BOT: fact_sides.py's rows, 82 % of the trades, size 9.47.
SMALL SHARED FALLS: over 2 in 3 of the 25 most traded of the time (dead in) fell over L hours with a mean |hourly move| over those L hours, beside its own of 30 days, above the 80th of 100 of all coins' in the 12 months before the month; first such hour after 2 L hours (6 at least) without; bought an hour later, held L hours; one vote an event.
KILLED BY COST = above 0 by 2 errors before trading costs, not at Kraken's own; EMPTY = not even before.  HOLDS if each word is found again and each figure within one error.
The 106 effects' book is NOT rebuilt: their positions are outside git.  Why this can't leak: costs changed on finished positions; falls known at an hour's close, bought an hour later."""
import json, warnings; warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np, pandas as pd
import fact_learn as L
from fact_shared import C, theirs
from falls_moments import gains, member, perps
SW = 0.013  # daily swing set in size/mix_choices.json on days to 2021
def pct(v): return [round(100 * float(v.mean()), 3), round(100 * float(v.std() / len(v) ** .5), 3)]
def fall(v): e = (1 + v).cumprod(); return round(100 * float(1 - (e / e.cummax().clip(lower=1)).min()))
def at20(v):
    lo, hi = 0., 20.
    for _ in range(40): m = (lo + hi) / 2; e = np.cumprod(1 + np.maximum(v.to_numpy() * m, -.99)); lo, hi = (m, hi) if (1 - e / np.maximum.accumulate(np.maximum(e, 1))).max() < .2 else (lo, m)
    return round(100 * float(v.mean() * lo), 3)
def show(z, net): return {"% a day": pct(net), "2025-26": pct(net["2025":]), "worst fall": fall(net), "at a 20 % worst fall": at20(net), "sharpe": round(float(net.mean() / net.std() * 365 ** .5), 2)}
if __name__ == "__main__":
    out = {}; m, big, live, _ = theirs(L.H_); S0 = ((m >= 13) & big).reindex(L.P.index).to_numpy(); IN = np.where(L.inside(S0), L.LV, 0); F = {"own": L.COST, **{k: np.full_like(L.COST, k * 1e-4) for k in (9.5, 8, 5, 2, 0)}}
    mn = pd.DataFrame({c: (lambda x: x.close / x.open - 1)(pd.concat([z for f in sorted((C / "m0").glob(f"{c if c != 'PEPE' else '1000PEPE'}_*.pkl")) for z in [pd.read_pickle(f)] if z is not None])) for c in L.cols}); mn = mn[~mn.index.duplicated()].reindex(L.IX).clip(-.2, .2); out["hours with a first minute on file, of 100"] = round(100 * float(mn.notna().sum().sum() / L.P[L.cols].reindex(L.IX).notna().sum().sum()), 1); slip = mn.fillna(0).to_numpy()
    def late(p): p = pd.DataFrame(p, L.P.index, L.cols).where(L.P.notna(), 0); h = p.div(np.maximum(p.abs().sum(axis=1), 5), axis=0).shift(1).reindex(L.IX).fillna(0).to_numpy(); d = np.diff(h, axis=0, prepend=np.zeros((1, h.shape[1]))); return pd.Series((d * slip).sum(1), L.IX).resample("D").sum()
    for n, p in (("learning, in the state", IN), ("learning, all", L.LV)):
        o = {}; lost = late(p)
        for k, c in F.items():
            z = L.account(p, 0, L.RB, c); zk = L.account(p, 0, L.RK, c); o[str(k)] = show(z, z.net) | {"a minute late at the mark": show(zk, zk.net - lost) | {"net bps a dollar": round(1e4 * float((zk.net - lost).sum() / zk.t.sum()), 1), "by year": {int(y): pct(v) for y, v in (zk.net - lost).groupby(zk.index.year)}}}
            if k == 0: b = lambda q, x: (lambda r: [round(1e4 * float(r), 1), round(1e4 * float(((x - r * q.t) ** 2).sum() ** .5 / q.t.sum()), 1)])(x.sum() / q.t.sum()); o["0"] |= {"bps a dollar before trading costs": b(z, z.net), "by year": {int(y): round(1e4 * float(v.net.sum() / v.t.sum()), 1) for y, v in z.groupby(z.index.year)}, "accounts a day": round(float(z.t.mean()), 2), "a minute late at the mark, bps a dollar": b(zk, zk.net - lost)}
            if k in ("own", 5): x = L.account(p, 1, L.RB, c); o[str(k)]["an hour late"] = pct(x.net)
        out[n] = o
    R = pd.read_pickle(C / "fact_sides.pkl"); N = R.day.map(R.groupby("day").coin.nunique()); ix = pd.date_range("2022-01-01", "2026-08-31")
    for n, g in (("the whole bot", R.bar != ""), ("bot, hourly", R.bar == "1h"), ("bot, daily and 4-hour", R.bar != "1h")):
        f = lambda v: 9.47 * (v[g] / N[g]).groupby(R.day[g]).sum().sort_index(); t, gr = f(R.turn * .82), f(R.gross - R.fund); o = {}
        for k in ("own", 9.5, 8, 5, 2): net = gr - (f(R.cost) if k == "own" else t * k * 1e-4); o[str(k)] = show(None, net)
        r = gr.sum() / t.sum(); o["before trading costs, bps a dollar, error; by year"] = [round(1e4 * float(r), 1), round(1e4 * float(((gr - r * t) ** 2).sum() ** .5 / t.sum()), 1), {int(y): round(1e4 * float(gr[str(y)].sum() / t[str(y)].sum()), 1) for y in range(2022, 2027)}]; o["accounts a day"] = round(float(t.mean()), 2); out[n] = o
    # what carries learning a minute late; and held with the bot (size/mix.py's stated rule in my own code: risk 2 for the bot to 1, usual swing known the day before, money asked cut to the account)
    lost = late(IN); hh = (lambda w: w.div(np.maximum(w.abs().sum(axis=1), 5), axis=0).shift(1).reindex(L.IX).fillna(0).to_numpy())(pd.DataFrame(IN, L.P.index, L.cols).where(L.P.notna(), 0)); d = np.diff(hh, axis=0, prepend=np.zeros((1, hh.shape[1]))); o = {}
    for k in ("own", 5): c = pd.Series((hh * L.RK - np.abs(d) * (F[k] + 0) - hh * L.FU - d * slip).sum(0) * 100 / len(ix), L.cols).sort_values(ascending=False); net = L.account(IN, 0, L.RK, F[k]).net - lost; w = net.sort_values(); mm = net.groupby(net.index.to_period("M")).sum().sort_values(); o[str(k)] = {"by coin adds to, % a day": round(float(c.sum()), 3), "best three coins": {a: round(float(b), 3) for a, b in c.head(3).items()}, "coins above 0, of 25": int((c > 0).sum()), "without 10 best days; 10 best and 10 worst": [round(100 * float(w[:-10].mean()), 3), round(100 * float(w[10:-10].mean()), 3)], "without best 3 months": round(100 * float(net[~net.index.to_period("M").isin(mm.index[-3:])].mean()), 3), "without 2024": pct(net[net.index.year != 2024])}
    PAST = pd.read_csv(C / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0].astype(float).groupby(level=0).sum()[:"2021-12-31"]
    out["learning in the state, a minute late at the mark: what carries it"] = o; f = lambda v: 9.47 * (v / N).groupby(R.day).sum().sort_index(); t, gr = f(R.turn * .82), f(R.gross - R.fund); o = {}; sh = lambda v: float(v.mean() / v.std() * 365 ** .5)
    for k in ("own", 8, 6.5, 5):
        b = (gr - (f(R.cost) if k == "own" else t * k * 1e-4)) / 9.47; le = L.account(IN, 0, L.RK, L.COST if k == "own" else np.full_like(L.COST, k * 1e-4)).net - lost; X = pd.DataFrame({"b": b, "l": le}).reindex(ix).fillna(0); r = {}
        for w, past in (("its days before 2022 known", True), ("counted from 2022 only", False)):
            H = pd.concat([PAST.to_frame("b").assign(l=np.nan), X]) if past else X; V = np.maximum(H.rolling(90, min_periods=60).std(), H.expanding(60).std()).shift(1).reindex(ix); Z = (SW * pd.Series({"b": 2., "l": 1.}) / 5 ** .5 / V).replace(np.inf, np.nan).fillna(0); g = 0 if past else 60
            cut = (1 / (Z * pd.Series({"b": .18, "l": 1.})).sum(axis=1)).clip(upper=1); y = Z.mul(cut, axis=0).mul(X).sum(axis=1)[g:]; zb = Z.b * 5 ** .5 / 2; al = (zb * (1 / (.18 * zb)).clip(upper=1) * X.b).fillna(0)[g:]; r[w] = {"bot alone, together, gained": [round(sh(al), 2), round(sh(y), 2), round(sh(y) - sh(al), 2)], "2025-26, gained": round(sh(y["2025":]) - sh(al["2025":]), 2), "at a 20 % worst fall, bot alone, together": [at20(al), at20(y)]}
        o[str(k)] = r | {"link by day": round(float(X.b.corr(X.l)), 2)}
    out["learning a minute late held with the bot"] = o
    Q = perps(); LQ = {q: [p[:-4] for p in v[:25]] for q, v in json.loads((C / "lists_q.json").read_text()).items()}; M = member(Q, LQ); a = Q.pct_change(fill_method=None).abs(); mo = a.rolling(720, min_periods=600).mean(); K = pd.read_csv(C / "by_coin.csv", index_col=0); io = {y: 2 * float(pd.to_numeric(K[str(y)].astype(str).str.split("±").str[0], errors="coerce").mean()) for y in range(2022, 2027)}; sm = {}; P = Q.ffill(limit=6)
    for l in (2, 4, 6, 12, 24):
        X = (a.rolling(l, min_periods=l).mean() / mo).where(M); per = X.index.to_period("M"); q = {}
        for u in pd.period_range("2022-01", "2026-08", freq="M"): z = X[(X.index >= u.start_time - pd.DateOffset(years=1)) & (X.index < u.start_time)].to_numpy().ravel(); z = z[np.isfinite(z)]; q[u] = np.quantile(z, .8) if len(z) > 2000 else np.nan
        s = (X.gt(pd.Series(per.map(q).to_numpy(float), X.index), axis=0) & (P < P.shift(l))).sum(axis=1) / X.notna().sum(axis=1).where(lambda n: n >= 6); on = s.index[(s > 2 / 3).to_numpy()]; on = on[(on >= "2022") & (on <= "2026-08-29")]; ev, last = [], None
        for u in on:
            if (last is None or u - last > pd.Timedelta(hours=max(2 * l, 6))) and (not ev or u >= ev[-1] + pd.Timedelta(hours=l + 1)): ev.append(u)
            last = u
        g = 1e4 * gains(Q, pd.DatetimeIndex(ev), M, l).mean(axis=1).dropna(); c = np.array([io[y] for y in g.index.year]); e = lambda v: [round(float(v.mean()), 1), round(float(v.std() / len(v) ** .5), 1)]; sm[f"{l} h"] = {"events": len(g), "before cost, bps an event": e(g), "a dollar traded": round(float(g.mean() / 2), 1), "net of our coins' own cost": e(g - c), "largest gain not excluded (2 errors), before cost": round(float(g.mean() + 2 * g.std() / len(g) ** .5)), "by year": {int(y): round(float(v.mean())) for y, v in g.groupby(g.index.year)}, "accounts a day": round(2 * len(g) / len(ix), 2), "% a day net": round(float((g - c).sum()) / 100 / len(ix), 3), "% a day at 5 bps a side": round(float((g - 10).sum()) / 100 / len(ix), 3)}
    out["small shared falls"] = sm; print(json.dumps(out, indent=1)); Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
