"""F9, measured on v8's common records (its 15 strategies, the 25 portfolio coins, the research windows):
1. per strategy, its forecast on the bars it speaks (forecast not 0): average absolute value, its spread (10th, 50th,
   90th percentiles), the share of those bars at the cap (|forecast| = 20), its held position;
2. the portfolio (rule 6: per coin the weighted sum of the books' returns, then the mean over the coins), scaled to
   20 % a year: Sharpe, yearly return, worst fall; each strategy's share of the portfolio's risk (its contribution's
   covariance with the portfolio over the portfolio's variance);
3. the same portfolio with 074-01 and 092-01 replaced by their engine reruns (rerun.py) or their emulated records
   (variants.py), one at a time and both together.

  VENV_PYTHON measure.py SCRATCH_DIR      (the OUT_DIR of rerun.py and variants.py)      writes measure.json here
"""
import json, math, sys
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "common"))
from lib import coin_days  # noqa: E402

v8 = json.loads((STEPS / "orchestration/combine/portfolios/v8/portfolio.json").read_text())
BOOKS = {b["key"]: b["weight"] for b in v8["books"]}
CAP, RISK = 20.0, 0.20


def record(key):
    run, i = key.split("__", 1)
    return STEPS / "04_backtest" / run / "common/backtests" / i


def forecast_stats(rec):
    d = pd.read_csv(Path(rec) / "chart_bars.csv.gz", usecols=["forecast", "position"])
    a = d.forecast[d.forecast.abs() > 1e-9].abs()
    h = d.position[d.position.abs() > 1e-9].abs()
    q = a.quantile([.1, .5, .9])
    return {"bars": len(d), "share_speaking": round(len(a) / len(d), 4), "mean_abs": round(a.mean(), 2),
            "p10": round(q[.1], 2), "p50": round(q[.5], 2), "p90": round(q[.9], 2),
            "share_at_cap": round((a >= CAP - 0.005).mean(), 3), "distinct_values": int(a.round(2).nunique()),
            "mean_abs_position_held": round(h.mean(), 3)}


def coin_returns(rec):
    b = coin_days(rec)
    b["ret"] = b.groupby(["coin", "window"]).value.pct_change()
    r = b.set_index(["day", "coin"]).ret
    return r[~r.index.duplicated()]


def portfolio(recs, weights=None):
    R = pd.concat({k: coin_returns(recs[k]) * w for k, w in (weights or BOOKS).items()}, axis=1)
    R = R[R.notna().any(axis=1)].fillna(0.0)
    n = R.groupby(level="day").size()
    contrib = R.groupby(level="day").sum().div(n, axis=0)        # each book's part of the day's portfolio return
    day = contrib.sum(axis=1)
    k = RISK / (day.std() * math.sqrt(365))
    r = day * k
    eq = (1 + r).cumprod()
    share = contrib.apply(lambda c: c.cov(day)) / day.var()
    return {"sharpe": round(r.mean() / r.std() * math.sqrt(365), 3), "yearly_mean": round(r.mean() * 365, 4), "yearly_compound": round(eq.iloc[-1] ** (365 / len(r)) - 1, 4),
            "worst_fall": round(float((1 - eq / eq.cummax()).max()), 4), "size_for_20pc": round(k, 3),
            "risk_share": {key.split("__", 1)[1][:6] + "…" + key.split("__", 1)[1][-30:]: round(v, 3) for key, v in share.sort_values(ascending=False).items()}}


if __name__ == "__main__":
    scratch = Path(sys.argv[1]).resolve()
    base = {k: record(k) for k in BOOKS}
    out = {"strategies": {k.split("__", 1)[1]: {"weight": w, **forecast_stats(base[k])} for k, w in BOOKS.items()}}
    out["portfolio_v8"] = portfolio(base)
    keys = {p: next(k for k in BOOKS if k.split("__", 1)[1].startswith(p)) for p in ("074-01", "092-01")}
    out["variants"] = {}
    for v in sorted(p.name for p in scratch.iterdir() if p.is_dir()):
        key = keys[v.replace("emu_", "")[:3] + "-01"]
        rec = scratch / v / key.split("__", 1)[1]
        if (rec / "chart_bars.csv.gz").exists():
            out["variants"][v] = {"forecast": forecast_stats(rec), "portfolio": portfolio({**base, key: rec})}
    for rule in ("as_is", "target10", "nonzero10", "speaking10"):   # both strategies changed together (emulated)
        recs = {keys[p]: scratch / f"emu_{p[:3]}_{rule}" / keys[p].split("__", 1)[1] for p in keys}
        if all((r / "chart_bars.csv.gz").exists() for r in recs.values()):
            out["variants"][f"emu_both_{rule}"] = {"portfolio": portfolio({**base, **recs})}
    (HERE / "measure.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))
