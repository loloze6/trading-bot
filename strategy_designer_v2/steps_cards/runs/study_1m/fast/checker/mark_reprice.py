"""Finding 11 on Kraken's MARK price: the replay's positions unchanged, each held stretch paid at the mark's move instead of the last trade's, from 2022-03.
  CACHE=DIR VENV_PYTHON mark_reprice.py    -> mark_reprice.json      (needs fetch_mark.py, rebuild_traded.py, rerun_intraday.py)
Daily strategies: position over the day x (mark's close to close - last trade's). 4h and 1h: the same bar by bar (rerun_intraday.py). Only where the joined file IS the Futures' price.
Why this can't leak: finished positions re-priced; 2022-01-01 to 2026-08-31, already read for this figure."""
import csv, hashlib, json, os, sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from my_judge import COINS, DATA, ROOT
import rebuild_traded as T
sys.path.insert(0, str(ROOT / "trading-bot")); from tools.join_kraken_prices import futures_rows, join_day
def closes(c, bar):
    """last trade and mark at the end of each bar, from the coin's first Futures day in the joined file"""
    j = join_day(futures_rows(f"{c}USD", ROOT / "trading-bot/local_data")[0]); d = pd.read_csv(DATA / f"kraken_{c}USD_{bar}.csv", usecols=["timestamp", "close"]); L = pd.Series(d.close.to_numpy(), pd.to_datetime(d.timestamp)); L = L[~L.index.duplicated()][str(j):"2026-08-31 23:59"]; m = pd.read_pickle(T.CACHE / "mark" / f"{c}.pkl").close
    k = {"1h": 0, "4h": 3, "1d": 23}[bar]; M = m.reindex(L.index + pd.Timedelta(hours=k)); M.index = L.index; return L, M
if __name__ == "__main__":
    PR = {(c, b): closes(c, b) for c in COINS for b in ("1d", "4h", "1h")}; out = {}
    gap = pd.DataFrame({c: (PR[c, "1h"][0] / PR[c, "1h"][1] - 1).abs() * 1e4 for c in COINS}); out["last trade against mark at the hour's close, bps"] = {str(y): {"middle": round(float(g.stack().median()), 1), "1 in 20 above": round(float(g.stack().quantile(.95)), 1), "hours whose last trade did not move %": None} for y, g in gap.groupby(gap.index.year)}
    for y, g in gap.groupby(gap.index.year): out["last trade against mark at the hour's close, bps"][str(y)]["hours whose last trade did not move %"] = round(100 * float(np.mean([(v.diff() == 0).mean() for v in (PR[c, "1h"][0] for c in COINS) for v in [v[v.index.year == y]] if len(v)])), 1)
    D = {}
    for (c, b), (L, M) in PR.items(): D[c, b] = (M / M.shift(1) - L / L.shift(1)).fillna(0)
    P, x, s, Wt = pd.read_pickle(T.CACHE / "keep.pkl"); parts, miss = [], set()
    for k, w in Wt.items():
        a, z = T.W[k]["test"]["start"], T.W[k]["test"]["end"]
        for h, v in w.items():
            q = P[h][(P[h].index.get_level_values(0) >= a) & (P[h].index.get_level_values(0) <= z)] * v; bar = T.ROWS[h]["bar"]
            if bar == "1d": e = pd.concat({c + "USD": D[c, "1d"] for c in COINS}).swaplevel().reindex(q.index).fillna(0); q["fix"] = q.prev_pos * e
            else:
                f = T.CACHE / "bars" / (hashlib.md5(h.encode()).hexdigest()[:12] + ".pkl")
                if not f.exists(): miss.add(h); parts.append(q.assign(bar=bar, fix=0.0).reset_index()); continue
                B = pd.read_pickle(f); B = B[B.window == f"w{k + 1}"].copy(); B["t"] = pd.to_datetime(B.timestamp).dt.tz_localize(None); B = B.sort_values(["coin", "t"]); B["hold"] = B.groupby("coin").position.shift(1).fillna(0)
                e = pd.concat({c + "USD": D[c, bar] for c in COINS}); B["fix"] = B.hold * e.reindex(pd.MultiIndex.from_arrays([B.coin, B.t])).fillna(0).to_numpy(); g = B.groupby([B.t.dt.normalize(), "coin"]).fix.sum(); g.index.names = ["day", "coin"]; q["fix"] = g.reindex(q.index).fillna(0) * v
            parts.append(q.assign(bar=bar).reset_index())
    out["4h and 1h strategies not re-priced yet"] = len(miss)
    X = pd.concat(parts).groupby(["day", "coin", "bar"])[["ret", "prev_pos", "turn", "fix"]].sum().reset_index(); X["eng"] = X.coin.map({c + "USD": (T.COST["fee_bps"] + T.COST["slippage_bps"].get(c + "USD", T.COST["slippage_bps"]["default"])) / 1e4 for c in COINS}); days = pd.date_range("2022-01-01", "2026-08-31"); F = pd.concat({c + "USD": T.rates(c, days) for c in COINS}); X["f"] = F.reindex(pd.MultiIndex.from_arrays([X.coin, X.day])).to_numpy(); n = x.ret.groupby(level="day").size()
    def series(m, mark, share=.82): q = X[m]; g = q.ret + q.turn * q.eng - q.turn * 9.5e-4 * share - q.prev_pos * q.f + (q.fix if mark else 0); return (g.groupby(q.day).sum() / n).fillna(0)
    out["check: +55.2 % again"] = T.table(series(X.day.notna(), False))["a year"]
    for name, m in (("all", X.day.notna()), ("daily strategies", X.bar == "1d"), ("4h", X.bar == "4h"), ("1h", X.bar == "1h")):
        a, b = series(m, False), series(m, True); dd = b - a; ta = T.table(a); same = ta["size"]; sh = lambda d: {int(y): round(float(v.mean() / v.std() * 365 ** .5), 2) for y, v in d.groupby(d.index.year)}
        out[name] = {"last trade": ta | {"sharpe by year": sh(a)}, "mark": T.table(b) | {"sharpe by year": sh(b)}, "sum of days at the first size, points, last trade / mark": {int(y): [round(100 * same * float(a[str(y)].sum()), 1), round(100 * same * float(b[str(y)].sum()), 1)] for y in range(2022, 2027)}, "t of the difference": round(float(dd.mean() / dd.std() * len(dd) ** .5), 2)}
    out["every trade paid, mark"] = T.table(series(X.day.notna(), True, 1.)); print(json.dumps(out, indent=1)); (T.Path(__file__).parent / "mark_reprice.json").write_text(json.dumps(out, indent=1) + "\n")
