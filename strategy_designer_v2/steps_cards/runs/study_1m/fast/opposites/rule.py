"""Part 4 of RUN.md, the one rule: the opposite is out while the average sold coin has beaten bitcoin over the last 90 days.   VENV_PYTHON -W ignore opposites/rule.py test | hours | run   -> opposites/tables/rule.json, rule_days.csv.gz, seasons.csv
Why this can't leak: the lead, the list and the sizes of a day use closes up to the evening before (shifted by one); marks and highs only say what was lost; nothing after 2026-08-31 (asserted)."""
import io, json, sys, urllib.request, zipfile; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path; import numpy as np, pandas as pd, one_coin as o, pair as p
h, D1, Z = o.h, o.D1, p.Z; O = Path("/root/opposites"); MARK = .2
def lead(d, n=90): return (d["average coin"] - d.btc).rolling(n, min_periods=n).sum()
def gate(d, n=90): L = lead(d, n).shift(1); return (~(L > 0)).astype(float)            # held when the lead is not above 0, or not known yet
def aside(d, g): return g * d.net - (g - g.shift(1).fillna(g.iloc[0])).abs() * d.enter
def pair(bot, d, g=None, share=.25):
    s = .1 / (d.net.rolling(90, min_periods=60).std().shift(1) * 365 ** .5); x = d.net if g is None else aside(d, g); u = pd.concat({"bot": p.sized(bot), "opp": s * x, "size": s * share * (1 if g is None else g)}, axis=1).dropna(); u["pair"] = (1 - share) * u.bot + share * u.opp; return u
def seasons(d, need=.3):
    """From a low to a high of the running sum of (average coin less bitcoin), rises of `need` or more that did not give `need` back."""
    c = (d["average coin"] - d.btc).cumsum(); out = []; lo = hi = 0; up = False; v = c.to_numpy(); v = np.r_[0., v]
    for i in range(1, len(v)):
        if not up:
            if v[i] < v[lo]: lo = i
            elif v[i] - v[lo] >= need: up, hi = True, i
        else:
            if v[i] > v[hi]: hi = i
            elif v[hi] - v[i] >= need: out.append((lo, hi)); up, lo = False, i
    if up: out.append((lo, hi))
    return [(d.index[a], d.index[b - 1], float(v[b] - v[a])) for a, b in out]              # first day of the rise, last day, size
def hour_table():
    """Price at 01:00 of the NEXT day, set on the day whose close it follows: list A, 2022 to 2026-08."""
    PC, PV, *_ = h.tables(); d = o.months(PC, PV, 0, 60, "2022-01-01", "2026-08-01"); need = {(c, m) for c, m in d[["coin", "month"]].itertuples(index=False)} | {("BTCUSDT", m) for m in d.month.unique()}; need |= {(c, m - pd.offsets.MonthBegin(1)) for c, m in need if m > pd.Timestamp("2022-01-01")}; need |= {(c, m + pd.offsets.MonthBegin(1)) for c, m in need if m < pd.Timestamp("2026-08-01")}
    def one(a):
        for k in range(4):
            try: x = o.hour_file(a[0], a[1], "perp"); return a, x[x.index.hour == 1].o
            except urllib.error.HTTPError as e:
                if e.code == 404: return a, None
            except Exception: pass
        return a, "failed"
    with ThreadPoolExecutor(16) as ex: G = list(ex.map(one, sorted(need)))
    bad = [a for a, x in G if isinstance(x, str)]; print(len(G), "coin-months of hours,", sum(x is None for _, x in G), "without a file,", len(bad), "failed"); assert not bad; T = {}
    for (c, m), x in G:
        if x is not None: T.setdefault(c, []).append(x)
    T = pd.DataFrame({c: pd.concat(v).sort_index() for c, v in T.items()}); T.index = T.index.normalize() - D1; T.to_pickle(O / "one_oclock.pkl")
def mark_high(c, m):
    f = O / "mark" / f"{c}_{str(m)[:7]}.csv"; f.parent.mkdir(exist_ok=True)
    if not f.exists():
        try: b = urllib.request.urlopen(urllib.request.Request(f"https://data.binance.vision/data/futures/um/monthly/markPriceKlines/{c}/1d/{c}-1d-{str(m)[:7]}.zip", headers={"User-Agent": "research-client"}), timeout=60).read()
        except urllib.error.HTTPError: return None
        z = zipfile.ZipFile(io.BytesIO(b)); x = pd.read_csv(z.open(z.namelist()[0]), header=None, low_memory=False); x = x[pd.to_numeric(x[0], errors="coerce").notna()].astype(float); pd.DataFrame({"t": x[0], "h": x[2]}).to_csv(f, index=False)
    x = pd.read_csv(f); return pd.Series(x.h.to_numpy(), pd.to_datetime(x.t.astype("int64"), unit="ms"))
def episodes(D, size, PC, F, highs):
    """Most taken by each coin over an episode, share of the account: sums of (move less funding received) x its share, from the lowest sum to the worst moment after. `highs`: day's high over the close before, less 1 (traded; the mark where it counts)."""
    full = PC.ffill(); r = full.pct_change(); W = {}
    for m, g in D.groupby("month"):
        t = pd.date_range(m, min(m + pd.offsets.MonthEnd(0), Z))
        for c, s in g[["coin", "s"]].itertuples(index=False): W.setdefault(c, []).append(pd.Series(s, t))
    best = []
    for c, v in W.items():
        w = pd.concat(v) * size.reindex(pd.concat(v).index).fillna(0); l = (w * (r[c].reindex(w.index) - F[c].reindex(w.index).fillna(0))).fillna(0); cum = np.r_[0., l.cumsum().to_numpy()]; low = np.minimum.accumulate(cum)[:-1]; hi = highs.get(c, pd.Series(dtype=float)).reindex(w.index).fillna(r[c].reindex(w.index)).fillna(0); top = cum[:-1] - low + w.to_numpy() * hi.to_numpy(); end = cum[1:] - low; x = np.nanmax(np.maximum(top, end)) if len(w) else 0.; i = int(np.nanargmax(np.maximum(top, end))); best.append((c, float(x), w.index[i]))
    return pd.DataFrame(best, columns=["coin", "taken", "on"]).sort_values("taken", ascending=False)
def test():
    ix = pd.date_range("2020-01-01", periods=400); r = np.random.default_rng(0); d = pd.DataFrame({"btc": 0., "average coin": np.r_[np.full(150, -.011), np.full(100, .02), np.full(150, -.02)], "net": .001, "enter": .002}, ix); g = gate(d); assert g.iloc[:182].all() and g.iloc[182] == 0
    k = lead(d); first = int(np.argmax(g.to_numpy() == 0)); assert k.iloc[first - 1] > 0 >= k.iloc[first - 2]; back = first + int(np.argmax(g.to_numpy()[first:] == 1)); assert k.iloc[back - 1] <= 0 < k.iloc[back - 2]; x = aside(d, g); assert abs(x.iloc[first] + .002) < 1e-12 and abs(x.iloc[first + 1]) < 1e-12 and abs(x.iloc[back] - (.001 - .002)) < 1e-12
    s = seasons(d); assert len(s) == 1 and s[0][0] == ix[150] and s[0][1] == ix[249] and abs(s[0][2] - 2.) < 1e-9; e = d.copy(); e["average coin"] = 5.; g2 = gate(pd.concat([d.iloc[:300], e.iloc[300:]])); assert (g2.iloc[:301] == g.iloc[:301]).all()       # tomorrow's prices change nothing today
    C = pd.DataFrame({"AUSDT": [1., 1, 2, 4, 1, 1]}, ix[:6]); D = pd.DataFrame({"month": [ix[0]], "coin": ["AUSDT"], "s": [.1]}); q = episodes(D, pd.Series(1., ix[:6]), C, C * 0, {"AUSDT": pd.Series({ix[3]: 1.5})}); assert abs(q.taken.iloc[0] - (.1 * 1 + .1 * 1.5)) < 1e-12; print("tests: the day it steps out and comes back, the cost of both, a season's two ends, nothing read ahead, one coin's episode: ok")
if __name__ == "__main__":
    test()
    if sys.argv[1] == "hours": hour_table()
