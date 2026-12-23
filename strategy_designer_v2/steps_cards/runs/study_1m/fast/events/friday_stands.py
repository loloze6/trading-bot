"""Fourth rule of RUN.md: neighbours, double cost, and the 25 coins most traded at the time, for the Friday bet unchanged. To 2021-12-31.
  /root/venv/bin/python -W ignore events/friday_stands.py    -> events/results/friday_stands.json, events/friday_daily.csv.gz (daily series, for the checker)
At the time: each day the 25 USDT pairs of Binance spot with the largest traded value over the 30 days BEFORE, listed 90 days, dead ones in; no dollar, currency, gold, wrapped or leveraged
token (names of cross_section_wide.py); the 4 final coins are not on disk. Prices: 15-minute archive bars, hourly closes. A pair whose bars stop is sold at its last price.
Why this can't leak: the list of a day uses the days before; the hour is known years ahead; a position earns from the bar after its decision."""
import json, os, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent)); os.environ.setdefault("STUDY_CACHE", "/root/events_data")
import fast, prices as P; from judge_calendar import friday; from cross_section_wide import ok
def at_the_time():
    C, V = {}, {}
    for f in sorted((P.D / "bars15").glob("*USDT.npz")):
        p = f.stem
        if not ok(p) or p[:-4] in P.NEVER: continue
        z = np.load(f); i = pd.to_datetime(z["t"], unit="ms"); s = pd.Series(z["c"], i); s = s[~s.index.duplicated()]; v = pd.Series(z["v"], i); C[p[:-4]] = s.resample("1h").last(); V[p[:-4]] = v.resample("D").sum(min_count=1)
    C, V = pd.DataFrame(C), pd.DataFrame(V).asfreq("D"); C = C.asfreq("1h"); v = V.rolling(30, min_periods=20).mean().shift(1).where(V.notna().cumsum() > 90); M = v.rank(axis=1, ascending=False) <= 25; keep = M.any(); return C.loc[:, keep], M.loc[:, keep]
def daily(pos, px, n=None, late=0, cost=fast.COST):
    h, r, g, c, f, t, m = fast.run(pos, px, late, cost); m = m if n is None else n.reindex(m.index).replace(0, np.nan); return (g - c - f).sum(axis=1).div(m).fillna(0).resample("D").sum()
def show(pos, px, n=None, a=None):
    s = [daily(pos, px, n)[a:], daily(pos, px, n, 1)[a:], daily(pos, px, n, 0, 2 * fast.COST)[a:]]; x = s[0]
    return {"sharpe": fast.sh(x), "t": round(float(x.mean() / x.std() * len(x) ** .5), 2), "an hour late, sharpe": fast.sh(s[1]), "at double cost, sharpe": fast.sh(s[2]), "by year": {int(y): fast.sh(v) for y, v in x.groupby(x.index.year) if len(v) > 30}}
if __name__ == "__main__":
    px = fast.panel("1h"); out = {}; A = "2017-12"
    for n, k in (("as written", {}), ("held 16 h", {"hours": 16}), ("held 32 h", {"hours": 32}), ("4 h earlier", {"first": 4}), ("4 h later", {"first": 12})): out[n] = show(friday(px, **k), px)
    al = px["close"].notna() * 1.0; fr = friday(px); out["our coins, from 2017-12: Friday"] = show(fr, px, a=A); out["our coins, from 2017-12: all week"] = show(al, px, a=A); out["our coins, from 2017-12: all week but Friday's 24 h"] = show(al - fr, px, a=A)
    C, M = at_the_time(); qx = {"close": C, "bar": "1h", "from": None, "read": "to 2021"}; assert C.index[-1] < pd.Timestamp("2022-01-01") and not P.NEVER & set(C)
    i = C.index + pd.Timedelta("1h"); h = (i.dayofweek * 24 + i.hour - 104) % 168; start = (i - pd.to_timedelta(h, unit="h")).normalize(); mem = M.reindex(start).set_axis(C.index).fillna(False).astype(bool)      # the list of the Friday it is bought on, kept for the 24 h
    n = mem.sum(axis=1); W = friday(qx).where(mem, 0); out["25 most traded at the time: Friday"] = show(W, qx, n, A); out["members a Friday, by year"] = {int(y): round(float(v.mean()), 1) for y, v in n[A:].groupby(n[A:].index.year)}; ours = [c for c in C if c in set(fast.COINS)]
    out["of 100 members, ours, by year"] = {int(y): round(100 * float(v)) for y, v in (mem[ours].sum(axis=1) / n)[A:].groupby(lambda x: x.year).mean().items()}
    for nm, cs in (("ours among them", ours), ("the others among them", [c for c in C if c not in ours])): out[f"25 most traded at the time: {nm}"] = show(W[cs], qx | {"close": C[cs]}, mem[cs].sum(axis=1), A)
    pd.concat({"our coins": daily(fr, px), "at the time": daily(W, qx, n)[A:]}, axis=1).to_csv(HERE / "friday_daily.csv.gz", float_format="%.8g")
    (HERE / "results/friday_stands.json").write_text(json.dumps(out, indent=1) + "\n"); [print(k, "|", v) for k, v in out.items()]
