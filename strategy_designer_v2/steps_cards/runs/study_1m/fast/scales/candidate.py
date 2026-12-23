"""OWN16 on the 25 most traded coins of the time: what does it hang on, and does it bring the bot something?
  VENV_PYTHON candidate.py      -> candidate.json, candidate_daily.csv.gz (its days to 2021, after 9.5 bps and funding)
What came before, in order: OWN16 found on our 25 (t 4.15, picked among 166 tries); on the 50 most traded OTHERS it fails (t 0.24, asked 2.0); on the 25 most traded of the time, ours
and others together, t 4.02 (174 tries; the bar for up to 300 is 3.6). This list of coins came after a failure: so the checks below, and the failure goes with the candidate.
RULES, written before any result of this file (2026-12-24 Paris), days 2018-08-26 to 2021-12-31. It goes to the study session as final candidate only if ALL hold:
 1 without its 10 best days, and without any one of the 10 coins that gave it most: t at least 2.5
 2 its neighbours, past 16, 24, 48 h x held 16, 24 h: at least 4 of the 6 have t of 2.5 or more
 3 beside the bot (a quarter of the risk) the Sharpe goes up by 0.1 or more
 4 with the coins' z exchanged at random (20 draws, one exchange a day), the average t is under 0
Shown, not asked: both sides before costs; without 2021; a market left over (its slope on the average coin); size of a usual day; dollars traded a day; 20 and 30 coins instead of 25.
Counted: 5 neighbours + 2 sizes = 181 tries. The candidate stays 16 h, 16 h, 25 coins whatever the neighbours give.
Expected: 1, 2, 4 hold; 3 holds by a little.
Why this can't leak: as unseen_coins.py and at_the_time.py; nothing after 2021-12-31 is on this disk for these pairs."""
import json, sys, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
import at_the_time as W, unseen_coins as U
from patterns import fast
HERE = Path(__file__).resolve().parent; A = W.A; px = W.merged("1h"); C = px["close"]; M = W.members(px, "1h")
def net(p, m=M, late=0): n = m.sum(axis=1).replace(0, np.nan); h, r, g, c, f, t, _ = fast.run(p, {"close": C, "bar": "1h", "from": None}, late); s = lambda x: x.sum(axis=1).div(n).fillna(0).resample("D").sum()[A:]; return s(g) - s(c) - s(f), g[A:].div(n[A:], axis=0), h[A:], s(t), s(h.abs()) / 24
def job(a):
    k, v = a
    if k == "past, held": return a, U.tt(net(U.own16(C, M, L=v[0], K=v[1]))[0])
    if k == "coins": m = W.members(px, "1h", v); return a, U.tt(net(U.own16(C, m), m)[0])
    if k == "without": m = M.copy(); m[v] = False; return a, U.tt(net(U.own16(C, m), m)[0])
    rng = np.random.default_rng(v)
    def mix(z):
        x = z.to_numpy(copy=True); s = z.index.normalize().asi8; at = np.flatnonzero(np.diff(s, prepend=-1)); at = np.append(at, len(s))
        for i, j in zip(at[:-1], at[1:]): b = x[i:j]; live = np.flatnonzero(np.isfinite(b).all(axis=0)); b[:, live] = b[:, rng.permutation(live)]
        return pd.DataFrame(x, z.index, z.columns)
    return a, U.tt(net(U.own16(C, M, mix))[0])
if __name__ == "__main__":
    d, g, h, t, work = net(U.own16(C, M)); by = g.sum().sort_values(ascending=False); o = {"t": U.tt(d), "sharpe": fast.sh(d), "one hour late": U.tt(net(U.own16(C, M), late=1)[0]), "worst fall %": round(100 * float(1 - ((1 + d).cumprod() / (1 + d).cumprod().cummax()).min()), 1), "a year %": round(100 * float((1 + d).prod() ** (365 / len(d)) - 1), 1)}
    d.rename("own16_top25").to_csv(HERE / "candidate_daily.csv.gz", float_format="%.8g")
    jobs = [("without", c) for c in by.index[:10]] + [("past, held", (L, K)) for L in (16, 24, 48) for K in (16, 24)] + [("coins", 20), ("coins", 30)] + [("random", i) for i in range(20)]
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(job, jobs))
    for (k, v), x in R: o.setdefault(k, {})[str(v)] = x
    bot = pd.read_csv(fast.HERE / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]; k = pd.concat({"b": bot, "x": d}, axis=1).dropna(); u = (k / k.rolling(90, min_periods=60).std().shift(1)).dropna(); b = [fast.sh(u.b), fast.sh(.75 * u.b + .25 * u.x)]
    n = M.sum(axis=1).replace(0, np.nan); mk = C.ffill().pct_change(fill_method=None).where(M).mean(axis=1).resample("D").sum()[A:]
    o |= {"without its 10 best days": U.tt(d.drop(d.nlargest(10).index)), "without 2021": U.tt(d[:"2020"]), "beside the bot, sharpe without and with": b, "correlation with the bot, 7 days": round(float(k.resample("7D").sum().corr().iloc[0, 1]), 2), "slope on the average coin": round(float(np.cov(d, mk)[0, 1] / mk.var()), 3), "usual day %": round(100 * float(d.std()), 2),
          "dollars traded a day, of 100 of the account": round(100 * float(t.mean()), 1), "money at work, of 100": round(100 * float(work.mean()), 1), "over the average, before costs, sum %": round(100 * float(g[h > 0].sum().sum()), 1), "under it": round(100 * float(g[h < 0].sum().sum()), 1), "share of the gain by coin, of 100": {c: round(100 * float(x / by.sum()), 1) for c, x in by[:10].items()}}
    o["checks"] = {"1": bool(o["without its 10 best days"] >= 2.5 and min(o["without"].values()) >= 2.5), "2": sum(x >= 2.5 for x in o["past, held"].values()) >= 4, "3": bool(b[1] - b[0] >= .1), "4": bool(np.mean(list(o["random"].values())) < 0)}; o["SENT"] = all(o["checks"].values())
    print(json.dumps(o, indent=1)); (HERE / "candidate.json").write_text(json.dumps(o, indent=1) + "\n")
