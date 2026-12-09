"""EXPIRY_17 (runs/EXPIRY_17_RUN.md): each of v21's 17 strategies, before 2022 and from 2022, in up and in down windows.

  VENV_PYTHON runs/expiry_17/expiry_17.py              writes runs/expiry_17/per_strategy.csv and summary.json
  VENV_PYTHON runs/expiry_17/expiry_17.py --old-coins  writes old_coins_per_strategy.csv and old_coins_summary.json
      (each strategy on its old coins only: those with a return in a window before 2022; and its newer coins from 2022)

Reads finished common records only (as orchestration/portfolio_analysis reads them); no backtest, no model call.
Why this cannot leak: it reads finished records after the fact; no strategy's decision reads it.
"""
import csv, json, math, sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "common"))
import pinned  # noqa: E402
sys.path.insert(0, str(STEPS / "orchestration" / "portfolio_analysis" / "helper"))
import analyse_portfolio as ap  # noqa: E402
import check_profitability as cp  # noqa: E402

V = "v21"
FIRST_AFTER = 19                      # window 19 = 2022-01 (research_2016.json)
KINDS = {"trend": "trend", "reversal": "reversal", "seasonality": "seasonality (calendar)"}


def sign_test(lower, higher):
    """Two-sided binomial sign test, p = 1/2, ties left out."""
    n, k = lower + higher, min(lower, higher)
    if n == 0:
        return 1.0
    p = 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, p)


def result(daily, windows):
    d = daily[daily.w.isin(windows)]
    per_w = d.groupby("w").ret.apply(lambda r: float(np.prod(1 + r) - 1))
    return cp.sharpe(d.ret.to_numpy()), float(per_w.mean()) if len(per_w) else float("nan"), len(per_w)


def daily_of(k, b):
    """A strategy's daily return on the coin-days `b`: a portfolio of it alone (weight 1), mean over the day's coins."""
    c = ap.weighted({k: (1.0, b)})
    return c.groupby(["day", "w"]).contribution.sum().rename("ret").reset_index()


def coin_days_in(b, ws):
    return int(len(b[b.w.isin(ws)]))


def old_coins(groups):
    """Second measure: each strategy on its old coins (a return in windows 1-18), before and from 2022; and from 2022,
    its newer coins beside its old coins."""
    p, rows, weights = ap.version(V)
    out, union = [], set()
    for k in weights:
        r = rows[k]
        b = ap.book_coin_days(r)
        old = sorted(b[b.w < FIRST_AFTER].coin.unique())
        union |= set(old)
        bo, bn = b[b.coin.isin(old)], b[~b.coin.isin(old)]
        do = daily_of(k, bo)
        dn = daily_of(k, bn) if len(bn) else None
        row = {"key": k, "id": r["id"], "old_coins": " ".join(old), "n_old": len(old), "n_new": int(bn.coin.nunique())}
        for (t, m), ws in groups.items():
            sh, mean, n = result(do, ws)
            row[f"old_sharpe_{m}_{t}"], row[f"old_mean_window_{m}_{t}"] = sh, mean
            row[f"old_coin_days_{m}_{t}"] = coin_days_in(bo, ws)
            if t == "after":
                sh, mean, n = result(dn, ws) if dn is not None else (float("nan"), float("nan"), 0)
                row[f"new_sharpe_{m}_after"], row[f"new_mean_window_{m}_after"] = sh, mean
                row[f"new_coin_days_{m}_after"] = coin_days_in(bn, ws)
        out.append(row)
    summary = {"version": V, "old_coins_union": sorted(union), "groups": {f"{m}_{t}": sorted(int(w) for w in ws) for (t, m), ws in groups.items()}}
    for m in ("down", "up"):
        ch = [x[f"old_sharpe_{m}_after"] - x[f"old_sharpe_{m}_before"] for x in out]
        lo, hi = sum(c < 0 for c in ch), sum(c > 0 for c in ch)
        nn = [x for x in out if x["n_new"] > 0]
        summary[f"old_coins_sign_test_{m}"] = {
            "lower_from_2022": lo, "higher_from_2022": hi, "ties": len(out) - lo - hi, "p_two_sided": sign_test(lo, hi),
            "median_change": float(np.median(ch)), "lower_by_more_than_0.3": sum(c < -0.3 for c in ch),
            "higher_by_more_than_0.3": sum(c > 0.3 for c in ch),
            "coin_days_before": sum(x[f"old_coin_days_{m}_before"] for x in out),
            "coin_days_after": sum(x[f"old_coin_days_{m}_after"] for x in out)}
        summary[f"newer_vs_old_from_2022_{m}"] = {
            "strategies_with_newer_coins": len(nn),
            "newer_below_old": sum(x[f"new_sharpe_{m}_after"] < x[f"old_sharpe_{m}_after"] for x in nn),
            "median_old_sharpe": float(np.median([x[f"old_sharpe_{m}_after"] for x in nn])),
            "median_newer_sharpe": float(np.median([x[f"new_sharpe_{m}_after"] for x in nn])),
            "coin_days_old": sum(x[f"old_coin_days_{m}_after"] for x in out),
            "coin_days_newer": sum(x[f"new_coin_days_{m}_after"] for x in out)}
    write(out, HERE / "old_coins_per_strategy.csv")
    (HERE / "old_coins_summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    print(json.dumps(summary, indent=1))


def write(out, path):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader()
        for x in out:
            w.writerow({k: (round(v, 6) if isinstance(v, float) else v) for k, v in x.items()})


def main():
    pinned.ensure()
    periods = pd.read_csv(STEPS / "orchestration" / "portfolio_analysis" / V / "periods.csv")
    up = set(periods[periods.holding_return > 0].window)
    down = set(periods[periods.holding_return < 0].window)
    groups = {(t, m): {w for w in (up if m == "up" else down) if (w < FIRST_AFTER) == (t == "before")}
              for t in ("before", "after") for m in ("up", "down")}
    if "--old-coins" in sys.argv[1:]:
        return old_coins(groups)
    p, rows, weights = ap.version(V)
    out = []
    for k in weights:
        r = rows[k]
        b = ap.book_coin_days(r)
        c = ap.weighted({k: (1.0, b)})
        daily = c.groupby(["day", "w"]).contribution.sum().rename("ret").reset_index()
        pos = b[b.prev_position.abs() > 1e-9].day.nunique()
        cat = ap.category_of(r)
        row = {"key": k, "run": r["run"], "id": r["id"],
               "source_of_return": " + ".join(cat.get("source_of_return", [])) if isinstance(cat.get("source_of_return"), list) else str(cat.get("source_of_return", "")),
               "information": " + ".join(cat.get("information", [])) if isinstance(cat.get("information"), list) else str(cat.get("information", "")),
               "coins": int(b.coin.nunique()), "days": int(daily.day.nunique()), "days_in_position": int(pos),
               "coins_before_2022": int(b[b.w < FIRST_AFTER].coin.nunique())}
        for (t, m), ws in groups.items():
            sh, mean, n = result(daily, ws)
            row[f"sharpe_{m}_{t}"], row[f"mean_window_{m}_{t}"], row[f"windows_{m}_{t}"] = sh, mean, n
        for m in ("up", "down"):
            row[f"lower_{m}"] = row[f"sharpe_{m}_after"] < row[f"sharpe_{m}_before"]
        out.append(row)

    summary = {"version": V, "groups": {f"{m}_{t}": sorted(int(w) for w in ws) for (t, m), ws in groups.items()}}
    for m in ("up", "down"):
        lo = sum(1 for x in out if x[f"sharpe_{m}_after"] < x[f"sharpe_{m}_before"])
        hi = sum(1 for x in out if x[f"sharpe_{m}_after"] > x[f"sharpe_{m}_before"])
        summary[f"sign_test_{m}"] = {"lower_from_2022": lo, "higher_from_2022": hi, "ties": len(out) - lo - hi,
                                     "p_two_sided": sign_test(lo, hi),
                                     "median_sharpe_before": float(np.median([x[f"sharpe_{m}_before"] for x in out])),
                                     "median_sharpe_after": float(np.median([x[f"sharpe_{m}_after"] for x in out]))}
        byk = {}
        for src, name in KINDS.items():
            sel = [x for x in out if src in x["source_of_return"].split(" + ")]
            byk[name] = {"strategies": len(sel), "lower_from_2022": sum(x[f"lower_{m}"] for x in sel)}
        summary[f"by_kind_{m}"] = byk
    fields = list(out[0].keys())
    with open(HERE / "per_strategy.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for x in out:
            w.writerow({k: (round(v, 6) if isinstance(v, float) else v) for k, v in x.items()})
    (HERE / "summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
