"""The two ideas that pass marks 1 to 3, found again by separate code (day by day, no shared function but the raw prices), and beside the bot to 2021 by size/mix.py's rule.   /root/venv/bin/python -W ignore second_book/check.py
Why this can't leak: raw prices stop at 2021-12-31; each loop walks forward."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H.parent / "size"), str(H.parent)]; import mix
R = pd.read_pickle(Path.home() / "second_book/raw.pkl"); assert max(d.index.max() for d in R.values()) <= pd.Timestamp("2021-12-31")
days = list(R["SPY"].index); bill = dict(zip(R["%5EIRX"].index, R["%5EIRX"].close)); rate, last = [], 3.
for d in days: last = bill.get(d, last) if bill.get(d, last) == bill.get(d, last) else last; rate.append(last / 25200)
def series(s):
    o, c, prev = [], [], None; z = R[s]; z = {d: r for d, r in zip(z.index, z.to_numpy())}
    for d in days:
        r = z.get(d)
        if r is not None and not np.isnan(r).any() and r[4] > 0: k = r[5] / r[3]; prev = r[5]; o.append(r[0] * k); c.append(prev)
        else: o.append(prev); c.append(prev)
    return o, c
def walk(funds, wanted, at_open):
    S = {s: series(s) for s in funds}; now, old, out = {s: 0. for s in funds}, {s: 0. for s in funds}, []
    for t in range(1, len(days)):      # `now` was decided at the close of t-1
        now, night = wanted(t - 1, S, now), now; g = 0.
        for s in funds:
            o, c = S[s]
            if c[t - 1] is None: continue
            a, b = o[t] / c[t - 1] - 1, c[t] / c[t - 1] - 1; g += (night[s] * (a - rate[t - 1]) + now[s] * (b - a)) if at_open else now[s] * (b - rate[t - 1]); g -= 9e-4 * abs(now[s] - night[s])
        out.append(g)
    return pd.Series(out, days[1:])
def winter(t, S, _):
    nxt = days[t + 1].month; have = [s for s in S if S[s][1][t] is not None]; return {s: (1 / len(have) if s in have and nxt in (11, 12, 1, 2, 3, 4) else 0.) for s in S}
memo = {}
def trend(t, S, now):
    if days[t + 1].month == days[t].month: return now
    w = {}
    for s in S:
        c = S[s][1]; first = next(i for i, v in enumerate(c) if v is not None)
        if t - 252 < first: continue
        x = np.array([c[i] / c[i - 1] - 1 - rate[i - 1] for i in range(first + 1, t + 1)]); k = (60 / 61) ** np.arange(len(x))[::-1]; k /= k.sum(); m = k @ x; v = k @ (x - m) ** 2; year = np.prod(1 + x[-252:]) - 1; w[s] = np.sign(year) * .4 / (v * 261) ** .5
    return {s: w.get(s, 0.) / max(len(w), 1) for s in S}
f = pd.read_csv(H / "daily.csv.gz", index_col=0, parse_dates=True); sh = lambda d, n=252: round(float(d.mean() / d.std() * n ** .5), 2); out = {}
TEN = "SPY QQQ IWM EWJ EWG EWU EWZ FXI EWY EWA".split(); ALL = [s for s in R if s != "%5EIRX"]; bot = mix.rd(H.parent / "bot_daily.csv.gz")
for name, d in (("8 stocks in winter", walk(TEN, winter, False)), ("5 trend, 26 markets", walk(ALL, trend, True))):
    a = f[name].dropna(); b = d.reindex(a.index).fillna(0); most = 5.39 if name[0] == "5" else 1.; X = {"bot": bot, "new": a["2018-01-01":].reindex(pd.date_range("2018-01-01", "2021-12-31")).fillna(0)}; m = {"bot": .18, "new": most}; two, asks = mix.mix(X, 2, .013, m); one, _ = mix.mix({"bot": bot}, 2, .013, m); two, one = two["2018-11-01":], one["2018-11-01":]; free, _ = mix.mix(X, 2, .013, m, None)
    out[name] = {"sharpe, separate code": sh(b), "here": sh(a), "largest daily gap": float(f"{(a - b).abs().max():.1e}"), "link": round(float(a.corr(b)), 5), "beside the bot 2018-11 to 2021 (mix.py)": {"bot": sh(one, 365), "with it": sh(two, 365), "with it, no cap on the money": sh(free["2018-11-01":], 365), "money it may ask for, middle": round(float(asks["2018-11-01":].median()), 1)}}; print(name, json.dumps(out[name]), flush=True)
(H / "check.json").write_text(json.dumps(out, indent=1) + "\n")
