"""Finding 11, part 2: from the 76 strategy files and the replay's list of who is held, the checker's own weights, costs, funding and account, against the
study's daily series (fast/bot_daily.csv.gz from 2022) and its table (+55 %, +42 %).   CACHE=DIR VENV_PYTHON rebuild_traded.py   -> rebuild_traded.json
Weights: equal risk, each window's from the strategies' research records (spot) on the windows BEFORE it; also made with the window itself added, and with all
windows, to see which one the study's series is. Why this can't leak: as finding 11, days 2022-01-01 to 2026-08-31 of finished records; nothing is chosen."""
import csv, gzip, hashlib, json, os, sys, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
from my_judge import ROOT, funding
SC = ROOT / "strategy_designer_v2/steps_cards"; ST = SC / "runs/study_1m"; CACHE = Path(os.environ["CACHE"]); W = json.loads((SC / "04_backtest/windows/research_2016.json").read_text())
HELD = {int(k): v for k, v in json.load(gzip.open(SC / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"].items() if int(k) >= 18}
ROWS = {r["key"]: r for r in json.loads((SC / "orchestration/ideas_similarities_check/register/books.json").read_text())}; COST = json.loads((ROOT / "trading-bot/config/cost_model.json").read_text())["kraken"]["futures"]
def alone(k):
    """A strategy's daily return on its research record: each coin's value from one day's end to the next inside a window, the coins averaged."""
    f = CACHE / (hashlib.md5(k.encode()).hexdigest() + ".pkl")
    if f.exists(): return k, pd.read_pickle(f)
    d = pd.read_csv(SC / "04_backtest" / ROWS[k]["run"] / "common/backtests" / ROWS[k]["id"] / "chart_bars.csv.gz", usecols=["coin", "window", "timestamp", "value"]); d["day"] = d.timestamp.str[:10]
    v = d.groupby(["window", "coin", "day"]).value.last().unstack(["window", "coin"]).sort_index(); r = v / v.shift(1) - 1; s = r.mean(axis=1).dropna(); s.index = pd.to_datetime(s.index); s.to_pickle(f); return k, s
def equal_risk(S):
    """Each strategy the same share of the variance: one weight at a time until none moves."""
    n = len(S); y = 1 / np.sqrt(np.diag(S))
    for _ in range(5000):
        old = y.copy()
        for i in range(n): b = S[i] @ y - S[i, i] * y[i]; y[i] = (-b + (b * b + 4 * S[i, i] / n) ** .5) / (2 * S[i, i])
        if np.abs(y / old - 1).max() < 1e-12: break
    return y / y.sum()
def rates(coin, days):
    out = pd.Series(np.nan, days); f = ROOT / f"trading-bot/local_data/krakenfutures_{coin}USD_funding_1h.csv"; b = funding(coin)
    if f.exists():      # a rate an hour, in force until the next row
        x = pd.read_csv(f); t = pd.to_datetime(x.timestamp); x = pd.Series(x.funding_rate.to_numpy(), t); x = x[:"2026-09-01"]; h = x.resample("1h").last().ffill(limit=7); h = h[:"2026-08-31 23:00"]; out = h.resample("D").sum(min_count=1).reindex(days)
    return out.fillna(pd.Series({pd.Timestamp(k): v for k, v in b.items()}, dtype=float).reindex(days)).fillna(.000237)
def fall(d): e = np.cumprod(1 + d); return (1 - e / np.maximum.accumulate(np.maximum(e, 1))).max()
def table(d):
    lo, hi = 0., 40.
    for _ in range(40): m = (lo + hi) / 2; lo, hi = (m, hi) if fall(d.to_numpy() * m) < .2 else (lo, m)
    y = lambda z: round(100 * float((1 + z).prod() ** (365 / len(z)) - 1), 1); return {"size": round(lo, 2), "a year": y(d * lo), "sharpe": round(float(d.mean() / d.std() * 365 ** .5), 2), "by year": {int(k): y(v * lo) for k, v in d.groupby(d.index.year)}, "from 2025": y(d["2025":] * lo)}
if __name__ == "__main__":
    names = sorted({k for v in HELD.values() for k in v})
    with ProcessPoolExecutor(4) as ex: A = dict(ex.map(alone, names))
    P = {}
    for k in names: d = pd.read_csv(ST / "joined" / (hashlib.md5(k.encode()).hexdigest()[:12] + ".csv.gz"), parse_dates=["day"]); P[k] = d.set_index(["day", "coin"])[["ret", "prev_pos", "turn"]].fillna(0)
    ref = pd.read_csv(ST / "fast/bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]["2022":]; out = {}; keep = {}
    F = {c: rates(c[:-3], pd.date_range("2022-01-01", "2026-08-31")) for c in sorted({c for q in P.values() for c in q.index.get_level_values("coin").unique()})}
    for label, last in (("windows before only", lambda k: k), ("with the window itself", lambda k: k + 1), ("all windows", lambda k: 32), ("equal weights", None)):
        parts, Wt = [], {}
        for k, hs in HELD.items():
            a, z = W[k]["test"]["start"], W[k]["test"]["end"]
            if last: X = pd.DataFrame({h: A[h] for h in hs}).fillna(0)[:W[last(k) - 1]["test"]["end"]]; w = dict(zip(hs, equal_risk(X.cov().to_numpy())))
            else: w = {h: 1 / len(hs) for h in hs}
            Wt[k] = w; parts.append(pd.concat([P[h][(P[h].index.get_level_values(0) >= a) & (P[h].index.get_level_values(0) <= z)] * v for h, v in w.items()]).groupby(level=[0, 1]).sum())
        x = pd.concat(parts).sort_index(); c = x.index.get_level_values("coin"); day = x.index.get_level_values("day"); eng = c.map({q: (COST["fee_bps"] + COST["slippage_bps"].get(q, COST["slippage_bps"]["default"])) / 1e4 for q in F}).to_numpy()
        fu = pd.concat(F).swaplevel().reindex(x.index).to_numpy(); gross = x.ret + x.turn * eng; day_of = lambda s: s.groupby(level="day").mean()
        sent, every = day_of(gross - x.turn * 9.5e-4 * .82 - x.prev_pos * fu), day_of(gross - x.turn * 9.5e-4 - x.prev_pos * fu); j = pd.concat([sent, ref], axis=1).dropna()
        out[label] = {"trades sent": table(sent), "every trade": table(every), "largest gap with the study's day": float((j.iloc[:, 0] - j.iloc[:, 1]).abs().max()), "days": [len(sent), len(ref)]}; print(label, json.dumps(out[label]), flush=True)
        if label == "windows before only": keep = (x, gross, fu, sent, Wt)
    x, gross, fu, d, Wt = keep; s = out["windows before only"]["trades sent"]["size"]; p = x.prev_pos.unstack("coin").fillna(0); n = x.ret.unstack("coin").notna().sum(axis=1); e = p.mul(s / n, axis=0); g = e.abs().sum(axis=1)
    out["borrowing at that size, times the account"] = {"middle day": round(float(g.median()), 2), "1 day in 20 above": round(float(g.quantile(.95)), 2), "most": round(float(g.max()), 2), "largest one coin": round(float(e.abs().max().max()), 2)}
    z = d * s; m = z.groupby(z.index.to_period("M")).sum(); net = (gross - x.turn * 9.5e-4 * .82 - x.prev_pos * fu) * s; pc = net.div(n.reindex(net.index.get_level_values("day")).to_numpy()).groupby(level="coin").sum().sort_values()
    top = z.sort_values(ascending=False); out["what carries it"] = {"sum of days %": round(100 * float(z.sum()), 1), "best 10 days %": round(100 * float(top[:10].sum()), 1), "worst 10 days %": round(100 * float(top[-10:].sum()), 1), "best month %": [str(m.idxmax()), round(100 * float(m.max()), 1)], "months up, of": [int((m > 0).sum()), len(m)], "coins %": {k[:-3]: round(100 * float(v), 1) for k, v in pc.items()}}
    full = lambda q: table(d.drop(q))["a year"]; out["without its 10 best days"] = table(d.drop(top.index[:10])); out["without its 2 best coins"] = table((net / s).drop(list(pc.index[-2:]), level="coin").groupby(level="day").mean())
    for q in list(out)[4:]: print(q, json.dumps(out[q]))
    pd.to_pickle((P, x, s, Wt), CACHE / "keep.pkl"); (Path(__file__).parent / "rebuild_traded.json").write_text(json.dumps(out, indent=1) + "\n")
