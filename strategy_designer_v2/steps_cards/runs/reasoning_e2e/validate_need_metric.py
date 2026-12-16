"""validate_need_metric: the one-time proof of the need's rule (2026-12-16; the operator: a proof of the rule, not a
control run at every chain). Kept with the run that made it (`../REASONING_E2E_NIGHT_RUN.md`).

  VENV runs/reasoning_e2e/validate_need_metric.py --frame FRAME.pkl --effects EFFECTS.jsonl [...] --out OUT.json

**Does the metric move the same way as what it stands for, on known cases?** The known cases: strategies whose
effect on the portfolio is known (EFFECTS: one JSON line per strategy, `key` and `helps`, e.g. the judge's verdicts).
Each strategy's metric is read on its own record (its common record's daily file: the position at the previous
close on each coin-day, the mean over its coins each day), on the portfolio's frame (its market's move, its worst
falls). A metric passes when the strategies it says reduce the cause help more often than the others, with |t| >= 2
(two proportions; the workflow's "tells apart", `common/verdicts.md`). The metric it replaces is read on the same cases.

Why this cannot leak: the explore half, the frame's days only; the effects are given, not computed here.
"""
import argparse, json, math, sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "reasoning" / "why" / "helper"))
import chain as C  # noqa: E402

END = pd.Timestamp("2021-12-31")


def own_days(path):
    """A strategy's days from its common record's daily file: the position held from the previous close, the mean
    over its coins each day (explore half)."""
    c = pd.read_csv(path)
    c["day"] = pd.to_datetime(c.timestamp).dt.normalize()
    c = c.sort_values(["coin", "window", "day"])
    c["pos_prev"] = c.groupby(["coin", "window"]).position.shift(1)
    c = c.dropna(subset=["pos_prev"]).drop_duplicates(["coin", "day"])
    c = c[c.day <= END]
    return c.groupby("day").pos_prev.mean()


def metric_new(pos, market, fall_days):
    """The need's metric for one strategy: its side's points (position x the market's move) on the portfolio's
    worst-fall days. Above 0: it reduces the portfolio's loss there; 0: it holds nothing then."""
    d = pd.DataFrame({"pos": pos}).join(market.rename("market"), how="inner")
    d = d[d.index.isin(fall_days)]
    return 100 * float((d.pos * d.market).sum()), int((d.pos.abs() > 1e-9).sum())


def metric_old(pos, bands):
    """The night's metric (the gap): exposure before the opposite moves minus before the costly moves."""
    d = pd.DataFrame({"pos": pos}).join(bands.rename("band"), how="inner")
    a, b = d.pos[d.band.isin(["fell hard", "fell"])], d.pos[d.band.isin(["rose", "rose hard"])]
    return float(b.mean() - a.mean())


def two_proportions(a_yes, a_n, b_yes, b_n):
    """The difference of two shares and its t (normal approximation)."""
    if not a_n or not b_n:
        return None, None
    p1, p2, p = a_yes / a_n, b_yes / b_n, (a_yes + b_yes) / (a_n + b_n)
    se = math.sqrt(p * (1 - p) * (1 / a_n + 1 / b_n)) if 0 < p < 1 else 0
    return round(p1 - p2, 3), (round((p1 - p2) / se, 1) if se else None)


def table(rows, says, name):
    """How often the strategies the metric says reduce the cause help, against the others."""
    yes = [r for r in rows if says(r)]
    no = [r for r in rows if not says(r)]
    hy, hn = sum(r["helps"] for r in yes), sum(r["helps"] for r in no)
    diff, t = two_proportions(hy, len(yes), hn, len(no))
    return {"metric": name, "says reduces": len(yes), "of which help": hy, "says not": len(no), "of which help (not)": hn,
            "share helping when it says reduces": round(hy / len(yes), 2) if yes else None,
            "share helping otherwise": round(hn / len(no), 2) if no else None, "difference": diff, "t": t,
            "passes": bool(t is not None and t >= 2)}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--frame", required=True)
    ap.add_argument("--effects", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    x = pd.read_pickle(a.frame)
    market = x.drop_duplicates("day").set_index("day").market
    bands = pd.Series(C.groups(x, "market").values, index=x.day.values).groupby(level=0).first()
    fall_days = list(C.fall_labels(x))
    rows = json.load(open(STEPS / "orchestration/ideas_similarities_check/register/books.json"))
    reg = {r["key"]: r for r in rows}
    out, missing = [], []
    for f in a.effects:
        for line in open(f):
            e = json.loads(line)
            if "helps" not in e:
                continue
            r = reg.get(e["key"])
            p = STEPS / "04_backtest" / r["run"] / "common/backtests" / r["id"] / "chart_bars.csv.gz" if r else None
            if p is None or not p.exists():
                missing.append(e["key"])
                continue
            pos = own_days(p)
            new, held = metric_new(pos, market, fall_days)
            out.append({"key": e["key"], "helps": bool(e["helps"]), "new": round(new, 2), "days held in the falls": held,
                        "old": round(metric_old(pos, bands), 4)})
    res = {"cases": len(out), "missing records": missing,
           "new: reduces (points above 0)": table(out, lambda r: r["new"] > 0, "new: its side's points in the worst falls above 0"),
           "new: no loss (points at least 0)": table(out, lambda r: r["new"] >= 0, "new: at least 0 (holding nothing counts)"),
           "new, among those holding a position in the falls": table([r for r in out if r["days held in the falls"]], lambda r: r["new"] > 0,
                                                                      "new, held in the falls: above 0"),
           "old: gap above 0": table(out, lambda r: r["old"] > 0, "old: the gap above 0"),
           "rows": out}
    Path(a.out).write_text(json.dumps(res, indent=1) + "\n")
    for k, v in res.items():
        if isinstance(v, dict):
            print(k, {kk: vv for kk, vv in v.items() if kk != "metric"})
    print("cases", res["cases"], "missing", len(missing))


if __name__ == "__main__":
    main()
