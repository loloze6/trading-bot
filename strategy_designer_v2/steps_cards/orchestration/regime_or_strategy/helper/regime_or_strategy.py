"""Regime or strategy (card: ../card.md; definition: common/regime.md, "A label's later verdict"): any result
(a portfolio version's contributions, or one backtest record alone) split by whether the regime label it was made
under held or was late, with coin-days and one standard error by day; by box and by window; and the one line a step 7
line can read ("the loss is the regime's / the strategy's / both / none beyond noise").

  VENV_PYTHON orchestration/regime_or_strategy/helper/regime_or_strategy.py --record RECORD [--windows 3,7] [--json FILE]
  VENV_PYTHON orchestration/regime_or_strategy/helper/regime_or_strategy.py --version v8 [--windows 3,7] [--json FILE]

Called by hand, on demand, by the operator or the designer, to answer a stated question; no step and no orchestrator
calls it, and nothing it prints or writes is read by a rule.

Business definition: a strategy written for a regime loses either because the coin was not really in that regime (the
label was late: the REGIME failed) or because it was and the strategy lost (the STRATEGY failed). The label of a
coin-day is the coin's regime at the previous close (the box's, common/contribution.md); its verdict is the rule's own
later verdict (regime.hindsight_verdicts), per element: the trend, the agitation, and the combined label ("regime").

WHY THIS CANNOT LEAK, AND WHY IT MUST NEVER FEED A DECISION: the verdicts read closes after the day, on purpose, to
judge a label after the fact, and no close after the record's own last bar. This reader is read after a result is
finished, by a person (the operator, the designer); steps 3 to 6, step 3's config builder, the engine
and its wrapper never read it (common/regime.md, the contract's rule 4; test_regime.py fails if their code names it).
"""
import argparse, json, sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
sys.path.insert(0, str(STEPS / "common"))
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper"))
sys.path.insert(0, str(STEPS / "orchestration" / "portfolio_analysis" / "helper"))
import analyse_portfolio as A  # noqa: E402  (the contributions, the one regime reader, the common records)
import regime as R  # noqa: E402  (common/regime.py: the later verdict)
from lib import coin_days  # noqa: E402

ELEMENTS = ("trend", "agitation", "regime")       # the label's two elements and the combined label (the box's)
PARTS = {R.LATE: "the regime's part", R.HELD: "the strategy's part"}
NOISE = 2                                          # a part loses when its net is under minus 2 standard errors


# --- the verdict of each coin-day's label ----------------------------------------------------------------------

def prev_verdicts(record, data=None):
    """Each (coin, day) of a record with the later verdicts of the label at the PREVIOUS close (the box's label, as
    analyse_portfolio.prev_regime reads it), per element (R.HINDSIGHT's columns); read on the record's states, cut at
    the record's last bar. None when the record holds no bars."""
    data = data or A.bx.DATA
    b = coin_days(record)
    if b is None or b.empty:
        return None
    end = pd.to_datetime(b.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).max()
    parts = []
    for coin, g in b.groupby("coin"):
        v = R.hindsight_at(g, coin, record, end, data)
        v.index = pd.MultiIndex.from_arrays([g.coin, g.day])
        parts.append(v)
    at_close = pd.concat(parts)
    at_close = at_close[~at_close.index.duplicated()]
    return at_close


def with_verdicts(c, records, data=None):
    """Contributions (`c`: key, coin, day, ...) with each row's label verdicts at the previous close, per element;
    `records`: {key: record path}. A row whose previous close the record lacks: undetermined."""
    out = []
    for k, g in c.groupby("key", sort=False):
        v = prev_verdicts(records[k], data)
        prev = pd.MultiIndex.from_arrays([g.coin, g.day - pd.Timedelta(days=1)])
        got = v.reindex(prev).fillna(R.UNDETERMINED) if v is not None else \
            pd.DataFrame(R.UNDETERMINED, index=prev, columns=list(R.HINDSIGHT.values()))
        out.append(g.assign(**{col: got[col].to_numpy() for col in R.HINDSIGHT.values()}))
    return pd.concat(out).loc[c.index]


# --- the results to split ----------------------------------------------------------------------------------------

def record_result(record, data=None):
    """One backtest record alone, as a portfolio of that strategy alone (weight 1: its contribution on a coin-day is
    its return over its coins with a return that day), with the label verdicts."""
    c = A.weighted({"record": (1.0, A.record_coin_days(Path(record)))})
    return with_verdicts(c, {"record": Path(record)}, data)


def version_result(v, steps=A.STEPS, data=None):
    """A portfolio version's contributions (analyse_portfolio's own), with the label verdicts."""
    _, rows, weights = A.version(v, steps)
    c = A.contributions(weights, rows, steps)
    return with_verdicts(c, {k: A.record_of(rows[k], steps) for k in weights}, data)


def boxed(c):
    """The coin-days in a box: a position held at the previous close, in a known regime (the result a label can
    explain)."""
    return c[~c.group.isin([*A.NO_BOX, A.NO_POSITION])]


# --- the split ---------------------------------------------------------------------------------------------------

def se(g):
    """One standard error of a net, in points, by day (the day's contributions summed: days are the independent
    unit; positions held several days make it too small: a floor). NaN under two days."""
    d = g.groupby("day").contribution.sum()
    return float(100 * d.std() * np.sqrt(len(d))) if len(d) > 1 else float("nan")


def parts(c, element="trend"):
    """A result's net by its labels' verdict for one element: {verdict: {net (points), coin_days, se}}."""
    col = R.HINDSIGHT[element]
    out = {}
    for v in R.VERDICTS:
        g = c[c[col] == v]
        out[v] = {"net": float(100 * g.contribution.sum()), "coin_days": int(len(g)), "se": se(g)}
    return out


def split(c, element="trend", by=()):
    """The split by group (`by`: e.g. ("group",) for the box, ("w",) for the window): one row per group and verdict."""
    by = list(by)
    rows = []
    for key, g in (c.groupby(by, sort=True) if by else [((), c)]):
        key = key if isinstance(key, tuple) else (key,)
        for v, p in parts(g, element).items():
            rows.append({**dict(zip(by, key)), "element": element, "verdict": v, **p})
    return pd.DataFrame(rows)


# --- the line for step 7 -----------------------------------------------------------------------------------------

def loses(p):
    """A part loses when its net is under minus NOISE standard errors (both read by day)."""
    return bool(p["coin_days"]) and not np.isnan(p["se"]) and p["net"] < -NOISE * p["se"]


def reading(p):
    """The one rule: whose loss it is, from the late part (the regime's) and the held part (the strategy's)."""
    r, s = loses(p[R.LATE]), loses(p[R.HELD])
    return {(True, False): "the regime's", (False, True): "the strategy's", (True, True): "both the regime's and the strategy's",
            (False, False): "none beyond noise"}[(r, s)]


def line(p, element="trend"):
    """One line a step 7 line can read: the result's net, its two parts with their standard errors, the reading."""
    net = sum(x["net"] for x in p.values())
    f = lambda v: f"{p[v]['net']:+.1f} ± {p[v]['se']:.1f} points on {p[v]['coin_days']} coin-days"
    return (f"Regime or strategy ({element} label): net {net:+.1f} points; label late (the regime's part) {f(R.LATE)}; "
            f"label held (the strategy's part) {f(R.HELD)}; undetermined {p[R.UNDETERMINED]['net']:+.1f} on "
            f"{p[R.UNDETERMINED]['coin_days']}: the loss is {reading(p)}.")


def summary(c, windows=None):
    """A result's reading: per element, the parts, the reading and the line; the split by box and by window."""
    c = boxed(c)
    if windows:
        c = c[c.w.isin(windows)]
    out = {"coin_days": int(len(c)), "net": float(100 * c.contribution.sum()), "windows": sorted(int(w) for w in c.w.unique()),
           "elements": {}}
    for el in ELEMENTS:
        p = parts(c, el)
        out["elements"][el] = {"parts": p, "reading": reading(p), "line": line(p, el)}
    out["by_box"] = pd.concat([split(c, el, ("group",)) for el in ELEMENTS], ignore_index=True)
    out["by_window"] = pd.concat([split(c, el, ("w",)) for el in ELEMENTS], ignore_index=True)
    return out


def main():
    a = argparse.ArgumentParser()
    g = a.add_mutually_exclusive_group(required=True)
    g.add_argument("--record", help="one backtest record (a folder with chart_bars.csv.gz or its coins' bars)")
    g.add_argument("--version", help="a portfolio version (orchestration/combine/portfolios/<v>/)")
    a.add_argument("--windows", help="the windows read, by number (e.g. 12,18); none: every window")
    a.add_argument("--json", help="write the reading there (the parts, by box and by window)")
    args = a.parse_args()
    c = record_result(args.record) if args.record else version_result(args.version)
    s = summary(c, [int(x) for x in args.windows.split(",")] if args.windows else None)
    for el in ELEMENTS:
        print(s["elements"][el]["line"])
    if args.json:
        Path(args.json).write_text(json.dumps({**{k: v for k, v in s.items() if not k.startswith("by_")},
                                               "by_box": s["by_box"].to_dict("records"),
                                               "by_window": s["by_window"].to_dict("records")}, indent=1) + "\n")


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))  # the pinned environment (common/pinned_environment.md)
    import pinned
    pinned.ensure()
    main()
