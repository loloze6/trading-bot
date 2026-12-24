"""What comes after traders are forced out of the market, and after they pile in? Kraken Futures' own counts, hourly. BRIEFS rule 6: days to 2024-12-31 choose; later days are dropped at the fetch.
  STUDY_CACHE=/root/crowd_data VENV_PYTHON -W ignore runs/study_1m/fast/crowd/forced.py fetch | test | judge
(The split was decided by the design session on the operator's autonomy, not by the operator in their own words; confirmed by the study session on 2026-12-24.)
Written before any result (2026-12-24). The error: borrowing too much. Who pays: the one closed by force at any price; who is paid: who stands on the other side. Four variants (30 in all, t at least 2.9):
 27 forced         a coin's forced closures of the hour are 10 x their past 30-day hourly mean and the price moved 1 usual swing or more in that hour -> AGAINST the move, 24 h (forced sales push too far)
 28 forced_market  the same for all coins added up in dollars, with the average coin's move of 1 of its swings -> AGAINST it on every coin, 24 h
 29 emptied        open positions fell over 24 h by 2 of their usual swings while the price moved 1.5 swings in 24 h -> AGAINST the move, 24 h: those who had to leave have left (from 2023-03)
 30 piling         open positions rose over 24 h by 2 swings while the price moved 1.5 swings -> AGAINST the move, 24 h: the late borrowers are the next ones forced out (from 2023-03)
THE BAR (rules 4 and 6): t 2.9 after costs; one hour late still earns; Sharpe above 0 in 2 of the years 2022, 2023, 2024 with data. Judged on fast.panel("1h", late=True); the same positions on
Kraken Futures' mark price shown beside: a gain that is only on last trades is not believed.
A measure beside, no variant: after an hour's move of 2 swings or more, the next 1, 4 and 24 hours against the move, WITH forced closures (10 x) and WITHOUT. Does being forced add anything to the size of the move?
Expected: forced earns before costs in the first hours; the measure says most of it is the size of the move. emptied and piling: nothing.
Known bias: the 25 coins are those alive in 2026 (rule 17); one that passes must be read on the coins of the time as far as Kraken listed them.
Why this can't leak: an hour's bucket is final when the hour closes (card forced_closures.md) and the position earns from the next hour; means and swings are of the hours before; rows after 2024-12-31 are
never stored. `test` cuts the data at 3 dates: positions before the cut must not move."""
import json, os, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
import crowd as K, minutes as M; fast = K.fast; CACHE = Path(os.environ["STUDY_CACHE"]); END = pd.Timestamp("2024-12-31 23:00"); NAMES = ["forced", "forced_market", "emptied", "piling"]
def series(a):
    c, kind = a; out, since, stop = {}, int(pd.Timestamp("2023-03-07" if kind == "open-interest" else "2022-03-01").timestamp()), int(END.timestamp())
    while since <= stop:
        for i in range(7):
            try: r = json.loads(urllib.request.urlopen(urllib.request.Request(f"https://futures.kraken.com/api/charts/v1/analytics/PF_{'XBT' if c == 'BTC' else c}USD/{kind}?interval=3600&since={since}", headers={"User-Agent": "research-client"}), timeout=60).read())["result"]; break
            except Exception as e: err = e; time.sleep(2 ** i)
        else: raise err
        ts = r.get("timestamp") or []; v = r["data"]["close"] if isinstance(r.get("data"), dict) and "close" in r["data"] else r.get("data")
        if ts and isinstance(v, dict): raise ValueError(f"{kind}: fields {list(v)}")
        for t, x in zip(ts, v or []):
            if t <= stop: out[t] = float(x[-1] if isinstance(x, list) else x)
        if not ts or not r.get("more") or ts[-1] < since: break
        since = ts[-1] + 3600
    s = pd.Series(out, dtype=float).sort_index(); s.index = pd.to_datetime(s.index, unit="s"); return kind, c, s
def data(): d = pd.read_pickle(CACHE / "forced.pkl"); assert d.index[-1] <= END; return d
def parts(px, D):
    C = px["close"].ffill(limit=24); lr = np.log(C).diff(); s = lr.rolling(720, min_periods=480).std().shift(1); g = lambda k: D[k].reindex(index=C.index, columns=C.columns); L = g("liquidation-volume") * C; return C, lr, s, g, L
def big(L, x=10): u = L.rolling(720, min_periods=480).mean().shift(1); return (L >= x * u) & (u > 0)
def signal(n, px, D):
    C, lr, s, g, L = parts(px, D); now = n.endswith("_now"); n = n.removesuffix("_now"); hold = (lambda e, k: e) if now else K.hold      # "_now": the hour's event itself, not held
    if n == "forced": return hold((big(L) & (lr.abs() >= s)) * -np.sign(lr.fillna(0)), 24)
    if n == "forced_market":
        T = L.sum(axis=1, min_count=1); m = lr.mean(axis=1); e = (big(T) & (m.abs() >= m.rolling(720, min_periods=480).std().shift(1))) * -np.sign(m.fillna(0)); return hold(pd.DataFrame({c: e for c in C}).where(C.notna() & L.notna(), 0), 24)
    O = np.log(g("open-interest").where(lambda v: v > 0)); d = O.diff(24); k = d / d.rolling(720, min_periods=480).std().shift(1); z = np.log(C / C.shift(24)) / (s * 24 ** .5); on = (k <= -2) if n == "emptied" else (k >= 2); return hold((on & (z.abs() >= 1.5)) * -np.sign(z.fillna(0)), 24)
def mark():
    q = pd.DataFrame({c: pd.read_pickle(CACHE / f"late_kraken_mark_{c}.pkl").close[:END + pd.Timedelta("45min")] for c in fast.COINS}); return q.resample("1h").last()      # rows after 2024 are cut before anything is computed
def one(n):
    px = fast.panel("1h", late=True); D = data(); p = signal(n, px, D); j = fast.judge(p, px, "crowd_" + n, save=False, verbose=False); q = {"close": mark(), "bar": "1h", "from": fast.FIRST, "read": "2022 to 2024 (late data)"}; m = fast.judge(p.reindex(q["close"].index), q, n, save=False, verbose=False)
    r = M.turned(p, px); return n, j, m, r
if __name__ == "__main__":
    w = sys.argv[1]
    if w == "fetch":
        with ThreadPoolExecutor(8) as ex: G = list(ex.map(series, [(c, k) for c in fast.COINS for k in ("liquidation-volume", "open-interest")]))
        d = pd.concat({(k, c): s for k, c, s in G if len(s)}, axis=1).sort_index(); d.to_pickle(CACHE / "forced.pkl"); print(d.shape, d.index[0], d.index[-1])
        for k in ("liquidation-volume", "open-interest"): print(k, "coins", d[k].shape[1], "| rows", int(d[k].notna().sum().sum()), "| at 0, of 100", round(100 * float((d[k] == 0).sum().sum() / d[k].notna().sum().sum()), 1), "| starts", d[k].apply(lambda s: s.first_valid_index()).min(), "to", d[k].apply(lambda s: s.first_valid_index()).max())
    if w == "test":
        px = fast.panel("1h", late=True); D = data(); assert px["close"].index[-1] <= END
        for n in NAMES:
            a = signal(n, px, D)
            for t in map(pd.Timestamp, ("2022-11-09 13:00", "2023-08-17 21:00", "2024-08-05 02:00")): b = signal(n, {k: v[:t] if isinstance(v, pd.DataFrame) else v for k, v in px.items()}, D[:t]); assert np.allclose(b, a[:t], atol=1e-9), (n, t)
            print(n, "same positions when later bars are cut; share of coin-hours from 2022-04 in position", round(float((a["2022-04":] != 0).mean().mean()), 4), "| signals start", str((a != 0).any(axis=1).idxmax()))
    if w == "judge":
        out = {}
        with ProcessPoolExecutor(4) as ex:
            for n, j, m, r in ex.map(one, NAMES): print(K.line(n, j), "| random", r, "\n     mark price:", {k: (m[k]["sharpe"], m[k]["t"]) for k in ("as decided", "1 bar late")}, "\n    ", j["as decided"]["distance to 2 % a day"].get("alone")); out[n] = {"judge": j, "mark": m, "random as good, of 100": r}
        px = {"close": mark(), "bar": "1h"}; C, lr, s, g, L = parts(px, data()); hit = (lr.abs() >= 2 * s) & L.notna(); b = big(L); rows = {}
        for nm, sel in (("with forced closures", hit & b), ("without", hit & ~b)):
            for way, side in (("falls", lr < 0), ("rises", lr > 0)):
                q = sel & side; rows[f"{nm}, {way}"] = {"cases": int(q.sum().sum()), "size of the move, %": round(100 * float(lr.abs().where(q).stack().mean()), 2)}
                for h in (1, 4, 24):
                    y = (-np.sign(lr) * np.log(C.shift(-h) / C)).where(q); dd = y.stack(); day = dd.groupby(dd.index.get_level_values(0).normalize()).agg(["sum", "size"]); mean = day["sum"].sum() / day["size"].sum(); err = float((((day["sum"] - mean * day["size"]) ** 2).sum()) ** .5 / day["size"].sum()); rows[f"{nm}, {way}"][f"against, next {h} h, bps"] = f"{1e4 * mean:.0f} ± {1e4 * err:.0f}"
        T = pd.DataFrame(rows).T; print(T.to_string()); out["measure, mark price"] = rows; (K.HERE / "forced.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
