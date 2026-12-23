"""Are the 4-hour breakouts, the strongest results of patterns.py and held by the bot, as good on coins never chosen?
  VENV_PYTHON unseen_breakouts.py fetch | test | judge      -> unseen_breakouts.json
Why: OWN16 earned 41 bps a dollar traded on our 25 coins and 10.6 on the 50 most traded others (unseen_coins.json). Our 25 are coins still alive and traded in 2026: that may
flatter whatever buys strength.
RULES, written before any result of this file (2026-12-24 Paris), days to 2021-12-31 only:
- The three 4h patterns of patterns.py that pass there (heavy_breakout, heavy_up_rising, flat_after_rise), unchanged, equal money a coin over the members of the day:
  the 50 most traded over the 30 days before, listed 90 days, dead ones included, without the 25 and the 4 final (unseen_coins.py). A signal counts only on a member; the position
  runs its bars. 9.5 bps (15 beside), usual funding.
- And the same three on our 25 coins on the SAME prices (Binance) and the SAME days (from the first day with 5 members), so that the coins are the only difference.
- Each HOLDS if t after 9.5 bps is at least 2.0 on the others and it earns one bar late. "Flattered" is said if the others earn less than half of the 25 per dollar traded.
- Also shown: t of what is left once holding the same coins is taken out.
- Expected: heavy_breakout holds, about half as good; the two others not.
- Counted as 3 variants (170). Nothing is chosen from it: a check.
Why this can't leak: members from the days before; signals from closed bars; positions earn from the next bar; nothing after 2021-12 is fetched."""
import json, sys, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ThreadPoolExecutor
import io, time, urllib.request, zipfile
from pathlib import Path
import numpy as np, pandas as pd
import unseen_coins as U, patterns as P
from patterns import candles, fast, hold
HERE = Path(__file__).resolve().parent; NAMES = ["heavy_breakout", "heavy_up_rising", "flat_after_rise"]; F = U.DIR / "4h.pkl"; K = {"open": 1, "high": 2, "low": 3, "close": 4, "volume": 5, "value": 7}
def month(k):
    for i in range(5):
        try: b = urllib.request.urlopen(urllib.request.Request(f"https://data.binance.vision/{k}", headers={"User-Agent": "research-client"}), timeout=60).read(); break
        except Exception as e: err = e; time.sleep(2 ** i)
    else: raise err
    z = zipfile.ZipFile(io.BytesIO(b)); d = pd.read_csv(z.open(z.namelist()[0]), header=None); d = d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float)
    return k.split("/")[4][:-4], pd.DataFrame({n: d[j].to_numpy() for n, j in K.items()}, pd.to_datetime(d[0].astype("int64"), unit="ms"))
def fetch():
    names = pd.read_pickle(U.DIR / "close.pkl").columns
    with ThreadPoolExecutor(32) as ex: got = list(ex.map(month, [k for ks in ex.map(lambda c: U.fb.ls(f"data/spot/monthly/klines/{c}USDT/4h/"), names) for k in ks if k.endswith(".zip") and k[-11:-4] <= "2021-12"]))
    D = {}
    for c, d in got: D.setdefault(c, []).append(d)
    D = {c: (lambda x: x[~x.index.duplicated()])(pd.concat(v).sort_index()) for c, v in D.items()}; pd.to_pickle({n: pd.DataFrame({c: d[n] for c, d in D.items()}).asfreq("4h")[:"2021-12-31 23:00"] for n in K}, F); print(len(D), "coins")
def members(px): v = px["value"].resample("D").sum().rolling(30, min_periods=25).mean().shift(1); C = px["close"]; old = C.notna().cumsum() > 540; return v.reindex(C.index.normalize()).set_axis(C.index).where(old & C.notna()).rank(axis=1, ascending=False) <= 50
def figures(p, C, M, a):
    n = M.sum(axis=1).replace(0, np.nan); one = lambda q, late=0, cost=fast.COST: (lambda h, r, g, c, f, t, m: ((g - c - f).sum(axis=1).div(n).fillna(0).resample("D").sum()[a:], g[a:], t[a:]))(*fast.run(q, {"close": C, "bar": "4h", "from": None}, late, cost))
    d, g, t = one(p); L = one(p, 1)[0]; x = one(M.astype(float))[0]; X = np.column_stack([np.ones(len(x)), x]); b = np.linalg.lstsq(X, d, rcond=None)[0]; e = d - X @ b; tb = b[0] / (e.var() * np.linalg.inv(X.T @ X)[0, 0]) ** .5
    return {"t": U.tt(d), "sharpe": fast.sh(d), "late t": U.tt(L), "t at 15 bps": U.tt(one(p, 0, 15e-4)[0]), "per dollar traded, bps": round(1e4 * float(g.sum().sum() / t.sum().sum()), 1), "t beyond holding": round(float(tb), 2), "holding, sharpe": fast.sh(x), "by year": {int(y): fast.sh(v) for y, v in d.groupby(d.index.year) if len(v) > 30}}
def position(px, M, n): s, k, w = P.positions(px)[n]; return hold(s & M, k, w)
if __name__ == "__main__":
    if sys.argv[1] == "fetch": fetch(); sys.exit()
    px = pd.read_pickle(F); M = members(px)
    if sys.argv[1] == "test":
        z = pd.Timestamp("2020-07-10 04:00"); rng = np.random.default_rng(0); q = {n: v.copy() for n, v in px.items()}
        for v in q.values(): m = v.index > z; v[m] *= rng.uniform(.8, 1.2, (int(m.sum()), v.shape[1]))
        for n in NAMES: assert np.allclose(position(px, M, n)[:z].fillna(9), position(q, members(q), n)[:z].fillna(9))
        assert not (U.FINAL | set(fast.COINS)) & set(px["close"]); c = pd.read_pickle(U.DIR / "close.pkl").astype(float).resample("4h").last().reindex(px["close"].index); d = (c / px["close"] - 1).abs(); print("the future changes nothing before it; 4h closes equal the hourly ones on", round(100 * float((d.stack() < 1e-9).mean()), 2), "% of bars"); sys.exit()
    n = M.sum(axis=1); a = str(n[n >= 5].index[0].date()); own = candles.panel("4h"); O = own["close"].notna(); out = {"from": a}
    for k in NAMES:
        s, h, w = P.positions(own)[k]; x, y = figures(position(px, M, k), px["close"], M, a), figures(hold(s, h, w), own["close"], O, a); out[k] = {"the 50 others": x, "our 25": y, "HOLDS": bool(x["t"] >= 2 and x["late t"] > 0), "flattered": bool(x["per dollar traded, bps"] < .5 * y["per dollar traded, bps"])}
    print(json.dumps(out, indent=1)); (HERE / "unseen_breakouts.json").write_text(json.dumps(out, indent=1) + "\n")
