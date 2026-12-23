"""The candidate (falls.py, unchanged) on years no test of this direction has used: 2013 to 2015, BTC and LTC, hourly candles of Bitfinex (public, free, no key).   VENV_PYTHON before2016.py   -> before2016.json
RULE, written and committed before any result. Known: 2014 was a year of falls (BTC lost more than half), so buying falls is hardest there: the opposite of "it only works in rising years".
- Same rule, costs, funding. Limits of agitation from these two coins' own past year, as the rule says (so the first bets come after about 2 months of data). Bitfinex to 2015-12-31. The two controls beside it, and the same positions at random days.
- 1 variant (107 in all). It SUPPORTS the candidate if it earns after costs (Sharpe over 0.5) and more than 90 of 100 random draws; it is AGAINST it if it loses. Two coins, under 3 years: the error of the Sharpe is about 0.6.
- Expected: Sharpe 0.3 to 1.2.
Why this can't leak: as in falls.py; nothing after 2015 is fetched."""
import json, time, urllib.request
import numpy as np, pandas as pd
import minutes, fast, falls
from attack import t_
from breaks import HERE
def bitfinex(c):
    f = minutes.DIR / f"bitfinex_{c}_1h.pkl"
    if f.exists(): return pd.read_pickle(f)
    a, z, out = int(pd.Timestamp("2013-01-01").value // 10**6), int(pd.Timestamp("2015-12-31 23:00").value // 10**6), []
    while a <= z:
        u = f"https://api-pub.bitfinex.com/v2/candles/trade:1h:t{c}USD/hist?sort=1&limit=5000&start={a}&end={z}"; d = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=60).read()); out += d; time.sleep(2.5)
        if len(d) < 2 or d[-1][0] + 1 <= a: break
        a = d[-1][0] + 1
    s = pd.Series({pd.Timestamp(x[0], unit="ms"): float(x[2]) for x in out}).sort_index(); s = s[~s.index.duplicated()]; s.to_pickle(f); return s
if __name__ == "__main__":
    C = pd.DataFrame({c: bitfinex(c) for c in ("BTC", "LTC")}); C = pd.DataFrame({c: C[c].dropna()[C[c].first_valid_index() + pd.Timedelta("90D"):] for c in C}).asfreq("h")[:"2015-12-31 23:00"]; print({c: (str(C[c].first_valid_index()), int(C[c].notna().sum())) for c in C}, C.index[-1]); R = {}; rng = np.random.default_rng(0)
    px = {"close": C.resample("4h").last(), "bar": "4h", "from": None}
    for w in ("falls", "falls, no agitation", "agitation, rises"):
        x = falls.signal(C, when=w); o = R[w] = {}
        for late in (0, 1): h, r, g, c, f, t, n = fast.run(x, px, late); day = lambda z: z.sum(axis=1).div(n).fillna(0).resample("D").sum(); d = day(g - c - f); on = h.abs().sum(axis=1).gt(0); i = on.idxmax(); d = d[i.normalize():]; o["one bar late" if late else "sharpe, t"] = [fast.sh(d), t_(d)]; H0 = (h, r, g, c, f, t, n, d) if not late else H0
        h, r, g, c, f, t, n, d = H0; o.update({"from": str(d.index[0].date()), "bps a dollar": round(1e4 * g.sum().sum() / t.sum().sum(), 1), "years": {int(y): [fast.sh(z), round(100 * z.sum(), 1)] for y, z in d.groupby(d.index.year)}, "by coin, % of its part": {k: round(100 * float(v), 1) for k, v in (g - c - f).sum().items()}, "market": {int(y): round(100 * float(z.sum()), 1) for y, z in day(r)[d.index].groupby(d.index.year)}, "at work %": round(100 * float((h.abs().sum(axis=1) / n)[d.index[0]:].mean()), 1)})
        s0 = h.index.get_loc(d.index[0]); a, b, m = h.to_numpy()[s0:], r.to_numpy()[s0:], n.to_numpy()[s0:, None]; L = len(a); v = (a * b / m).sum(); B = np.array([(np.roll(a, 6 * int(rng.integers(30, L // 6 - 30)), axis=0) * b / m).sum() for _ in range(1000)]); o["gain before costs %, random days: mean, of 1,000 above"] = [round(100 * v, 1), round(100 * B.mean(), 1), int((B >= v).sum())]; print(w, json.dumps(o))
    (HERE / "before2016.json").write_text(json.dumps(R, indent=1, default=float) + "\n")
