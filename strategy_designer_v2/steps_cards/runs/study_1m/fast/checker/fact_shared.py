"""A23 of the facts register, rebuilt: a fall comes back when nearly all coins fall together (claimed +236 +- 68 bps in 24 h, 7 blocks of 3 days, 2024 to 2026).
  CACHE=DIR VENV_PYTHON fact_shared.py    -> fact_shared.json      (needs facts_fetch.py hourly, fetch_mark.py, fetch_all_15m.py)
Binance: spot to 2021, perpetuals from 2022, our 25 coins, hourly closes. Two definitions of a coin's state, both after a 24-hour fall:
  MINE    agitated: its mean |hourly move| of 24 hours over its own of 30 days is in the highest fifth of all coins' of the 365 days before the month
  THEIRS  the largest fifth of the moves expected over 4 hours (scales/share/large_moves.py, checked before) and a usual daily move of 13 times its cost or more (from 2022 only: costs by year)
A SHARED FALL begins on the first hour when the share of coins in the state reaches 2 in 3, none in the 3 days before; it counts ONCE: the average coin from one hour later, for 24 hours (12, 48, 72 beside). Also at Kraken's mark (from 2022-03).
NEIGHBOURS, fixed before the result: share 1/2, 0.6, 2/3, 3/4, 0.9; fifth, quarter, tenth most agitated; a fall over 12, 24, 48 hours; 12, 24, 48, 72 hours ahead; 1, 3, 7 days apart. And the plainest form: the average coin fell 5, 8, 10, 15 % in 24 hours.
HOLDS if the falls counted once are above 0 by 2 errors in 2022-26 and above 0 in 2018-21, in most neighbours.
Why this can't leak: the state is read at an hour's close, the gain starts one hour later; to 2026-08-31 only."""
import itertools, json, os, sys, warnings; warnings.filterwarnings("ignore")
from pathlib import Path
import numpy as np, pandas as pd
from fact_hot import Market, binance
from moving_fetch import OURS
C = Path(os.environ["CACHE"]); H = lambda n: pd.Timedelta(hours=n)
def spot():
    d = {}
    for c in OURS:
        f = C / "all15" / f"{c.removeprefix('1000')}USDT.pkl"
        if f.exists(): x = pd.read_pickle(f).close; x = x[x.index.minute == 45]; x.index = x.index.floor("h"); d[c] = x[90 * 24:]
    return pd.DataFrame(d).asfreq("h")
class Falls:
    def __init__(s, H_): s.M = Market(H_); s.P = H_.ffill(limit=3); s.a = s.M.avg; s.live = s.M.q.notna(); s.dev = {}
    def share(s, top=.8, back=24): return ((s.M.q.gt(pd.Series(s.M.lim(top), s.M.q.index), axis=0) & (s.P < s.P.shift(back))).sum(axis=1) / s.live.sum(axis=1).where(s.live.sum(axis=1) >= 6))
    def after(s, n, late=1): return 1e4 * (np.exp(s.a.shift(-n - late) - s.a.shift(-late)) - 1)
def once(on, apart, a, z):
    t = on.index[on]; t = t[(t >= a) & (t <= z)]; keep, last = [], None
    for x in t:
        if last is None or x - last > pd.Timedelta(days=apart): keep.append(x)
        last = x
    return pd.DatetimeIndex(keep)
def line(v): v = v.dropna(); return [len(v), round(float(v.mean())), round(float(v.std() / len(v) ** .5)) if len(v) > 1 else None, int((v > 0).sum())] if len(v) else [0]
def theirs(H_):
    sys.path[:0] = [str(Path(__file__).resolve().parents[1] / "scales/share")]; import large_moves as lm; B = pd.read_csv(C / "by_coin.csv", index_col=0); k = pd.DataFrame({y: pd.to_numeric(B[str(y)].astype(str).str.split("±").str[0], errors="coerce") for y in range(2022, 2027)}).bfill(axis=1).ffill(axis=1) * 1e-4
    P = H_.ffill(limit=3); u = (P / P.shift(24) - 1).abs().rolling(720, min_periods=600).mean(); m = u / pd.DataFrame({c: 2 * k.loc[c.removeprefix("1000")].reindex(np.clip(P.index.year, 2022, 2026)).to_numpy() for c in P}, P.index); E = lm.expected({"close": H_, "bar": "1h"}, 4); big = lm.largest(E); live = m.notna() & E.notna(); return m, big, live, P
if __name__ == "__main__":
    out = {"columns": "falls, mean bps, error, up"}; N, O = Falls(binance(OURS)), Falls(spot()); new, old = ("2022-01-01", "2026-08-29"), ("2018-01-01", "2021-12-28"); ev = {}
    for nm, F, (a, z) in (("2022-26", N, new), ("2018-21", O, old)):
        sh = F.share(); t = once(sh >= 2 / 3, 3, a, z); ev[nm] = t; base = F.after(24)[a:z]; out[f"MINE {nm}, once each: 12, 24, 48, 72 h ahead"] = [line(F.after(n).reindex(t)) for n in (12, 24, 48, 72)]; out[f"MINE {nm}, 24 h by year"] = {int(y): line(F.after(24).reindex(t[t.year == y])) for y in sorted(set(t.year))}; out[f"MINE {nm}, every hour in it, one vote an hour (error by 3 days)"] = (lambda v: [len(v), round(float(v.mean())), round(float(((v - v.mean()).groupby(v.index.floor("3D")).sum() ** 2).sum() ** .5 / len(v))), int(v.index.floor("3D").nunique())])(F.after(24, 0)[sh >= 2 / 3][a:z].dropna()); out[f"any hour of {nm}, 24 h"] = round(float(base.mean()))
        lad = {}; prev = [0, .1, 1 / 3, 2 / 3, 1.01]; v = F.after(24, 0)[a:z]; s_ = sh[a:z]
        for lo, hi in zip(prev, prev[1:]): q = v[(s_ >= max(lo, 1e-9)) & (s_ < hi)].dropna(); lad[f"{lo:.2f} to {hi:.2f}"] = [len(q), round(float(q.mean())), round(float(((q - q.mean()).groupby(q.index.floor("3D")).sum() ** 2).sum() ** .5 / len(q)))]
        out[f"MINE {nm}, all hours by share in the state: hours, mean, error"] = lad
        res = []
        for x, top, back, n, ap in itertools.product((.5, .6, 2 / 3, .75, .9), (.75, .8, .9), (12, 24, 48), (12, 24, 48, 72), (1, 3, 7)):
            g = F.after(n).reindex(once(F.dev.setdefault((top, back), F.share(top, back)) >= x, ap, a, z)).dropna()
            if len(g) >= 5: res.append((x, n, g.mean() - F.after(n)[a:z].mean(), (g.mean() - F.after(n)[a:z].mean()) / (g.std() / len(g) ** .5), len(g)))
        r = np.array(res); out[f"{len(r)} neighbours {nm}, over any hour's: above 0, of 100; at 2 errors; middle bps; middle errors; middle number of falls"] = [round(100 * float((r[:, 2] > 0).mean())), round(100 * float((r[:, 3] >= 2).mean())), round(float(np.median(r[:, 2]))), round(float(np.median(r[:, 3])), 1), int(np.median(r[:, 4]))]; out[f"neighbours {nm}, by share: middle bps, errors"] = {str(round(x, 2)): [round(float(np.median(r[r[:, 0] == x][:, i])), 1) for i in (2, 3)] for x in sorted(set(r[:, 0]))}
        d = 1e4 * (np.exp(F.a - F.a.shift(24)) - 1); out[f"plain, {nm}: the average coin fell 5, 8, 10, 15 % in 24 h, once each, next 24 h"] = [line(F.after(24).reindex(once(d <= -x * 100, 3, a, z))) for x in (5, 8, 10, 15)]; out[f"depth of the fall when it begins, bps, middle {nm}"] = round(float(d.reindex(t).median()))
    K = pd.DataFrame({c.name: s for f in (C / "mark").glob("*.pkl") for c in [pd.read_pickle(f).close.rename(f.stem)] for s in [c]}).asfreq("h"); km = np.log1p(K.pct_change(fill_method=None).mean(axis=1).fillna(0)).cumsum(); mk = lambda n, l: 1e4 * (np.exp(km.shift(-n - l) - km.shift(-l)) - 1); t = ev["2022-26"][ev["2022-26"] >= "2022-03-25"]; out["MINE 2022-26 at Kraken's mark: at once, one, two, four hours late, 24 h"] = [line(mk(24, l).reindex(t)) for l in (0, 1, 2, 4)]
    m, big, live, P = theirs(binance(OURS)); sh = ((m >= 13) & big & (P < P.shift(24))).sum(axis=1) / live.sum(axis=1).where(live.sum(axis=1) >= 6); v = N.after(24, 0)[sh >= 2 / 3][new[0]:new[1]].dropna(); out["THEIRS, every hour: hours, mean, error by 3 days, blocks"] = [len(v), round(float(v.mean())), round(float(((v - v.mean()).groupby(v.index.floor("3D")).sum() ** 2).sum() ** .5 / len(v))), int(v.index.floor("3D").nunique())]
    q = once(sh >= 2 / 3, 3, *new); out["THEIRS, once each: 24, 48, 72 h, one hour late"] = [line(N.after(n).reindex(q)) for n in (24, 48, 72)]; out["THEIRS, once each: the list, next 24 h bps"] = {str(x): round(float(N.after(24)[x])) for x in q}; sh2 = (big & (P < P.shift(24))).sum(axis=1) / live.sum(axis=1).where(live.sum(axis=1) >= 6); q2 = once(sh2 >= 2 / 3, 3, *new); out["THEIRS without the cost condition, once each, 24 h; by year"] = [line(N.after(24).reindex(q2)), {int(y): line(N.after(24).reindex(q2[q2.year == y])) for y in sorted(set(q2.year))}]
    out["MINE 2022-26: the list, share then the next 24 h bps"] = {str(x): round(float(N.after(24)[x])) for x in ev["2022-26"]}; print(json.dumps(out, indent=1)); Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
