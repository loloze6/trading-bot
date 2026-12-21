"""check: the judge of the loss-remediation workflow (the operator, 2026-12-16, point 12: "this idea is reducing the
cause the reasoning found"). Code only, no model call. Its card comes with the review's item 5.

  VENV reasoning/check/helper/check.py --campaign C (--key REGISTER_KEY ... | --chart CHART_BARS.csv.gz ...)

**Does this idea reduce the cause?** The need's metric adds up: the portfolio's loss in its worst falls plus w x the
idea's own result on those days, the held strategies unchanged. So the marginal effect of adding the idea at any small
weight (the review's point 7) has the sign of **the idea's own side points on the portfolio's worst-fall days**; its
size is per unit of weight (the idea's mean position over its coins each day). No weight is chosen: the weight is
portfolio creation's decision (topic 74).
Two windows (the review's point 9): **in the window** the layer reasoned on (2016-2021, the need's five deepest falls),
total and on each coin group the why named; **outside it** (2022 on, the portfolio's five deepest falls there, from the
common records), total only, a robustness reading. The final coins are never read.
Writes check/C_run/check.json and check.md (one row per idea).

Why this cannot leak: each day's position is the idea's position at the previous close; the coin groups are read at the
previous close with the cuts the why recorded; the window outside is read only to judge, never to design.
"""
import argparse, json, sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STEP = HERE.parent
REASONING = STEP.parent
STEPS = REASONING.parent
sys.path.insert(0, str(REASONING / "why" / "helper"))
import decisions as D  # noqa: E402
import coin_traits as K  # noqa: E402

WINDOW_END = pd.Timestamp("2021-12-31")
OUTSIDE_FROM = pd.Timestamp("2022-01-01")


def coins_read():
    """The coins the layer may read: the common records' coins, never the final ones."""
    import coins as coin_rules
    return sorted(set(coin_rules.common_record_coins()) - set(coin_rules.FINAL))


def market(coins):
    """The market's daily move: the mean of the coins' daily close-to-close returns (as the why's frame)."""
    r = pd.DataFrame({c: K.daily_bars(c).close.pct_change() for c in coins if K.daily_bars(c) is not None})
    return r.mean(axis=1)


def positions(chart, coins):
    """The idea's position held into each day, per coin (its record's daily file: the position at the previous close),
    on every coin it trades but the final ones (a research run's coins may be outside the portfolio's)."""
    c = pd.read_csv(chart)
    c["day"] = pd.to_datetime(c.timestamp).dt.normalize()
    c["coin"] = c.coin.str.replace("USD", "", regex=False)
    import coins as coin_rules
    c = c[~c.coin.isin(coin_rules.FINAL)].sort_values(["coin", "window", "day"])
    c["pos"] = c.groupby(["coin", "window"]).position.shift(1)
    return c.dropna(subset=["pos"]).drop_duplicates(["coin", "day"])[["day", "coin", "pos"]]


def side_points(p, mkt, days):
    """The idea's side points on `days`, per unit of weight: its mean position over its coins each day x the market's
    move, summed (x 100)."""
    d = p[p.day.isin(days)].groupby("day").pos.mean()
    m = mkt.reindex(d.index)
    return round(100 * float((d * m).sum()), 2), int((d.abs() > 1e-9).sum())


def window_falls(need):
    """The need's five deepest falls (2016-2021): every day from each fall's first to its last day."""
    days = []
    for f in need["metric"]["by fall"]:
        days += list(pd.date_range(f["from"], f["to"]))
    return days


def portfolio_file(portfolio):
    """The need's portfolio file: as written when it exists, else read from the cards' folder or the repository's
    root (a need written on another machine stores a relative path). A file that is nowhere is an error: the judge
    never reads another portfolio's falls in its place."""
    for f in (Path(portfolio), STEPS / portfolio, STEPS.parents[1] / portfolio):
        if f.exists():
            return str(f.resolve())   # always the full path, wherever the caller runs from
    raise FileNotFoundError(f"the need's portfolio file is not found: {portfolio}")


def outside_falls(portfolio=None):
    """The portfolio's five deepest falls from 2022 on, on its common records (the sizing's series)."""
    import portfolio_book as pb
    import sizing as sz
    import compare
    B = pb.Book(538.0, portfolio_file(portfolio) if portfolio else pb.LIVE)
    R, P, w = B.common_records()
    f = sz.factors(R, P, w, [c + "USD" for c in B.coins])
    ret = sz.combined(R, w)
    ret = ret[ret.index.get_level_values("coin").isin([c + "USD" for c in B.coins])]
    _, day = sz.at_coin_factors(ret, f["coin_factor"])
    day = day[day.index >= OUTSIDE_FROM]
    return list(compare.falls_of(day.sort_index()))


def groups(p, need, cuts):
    """Each coin-day's group for the characteristics the why named, with the cuts it recorded."""
    named = need["metric"].get("by coin group") or []
    if not named:
        return p, []
    cols = {g["column"] for g in named}
    t = K.traits(sorted(p.coin.unique()))
    t["day"] = pd.to_datetime(t["day"])
    p = p.merge(t, on=["day", "coin"], how="left")
    if "box_regime" in cols:
        p["box_regime"] = K.market_types(p)
    for col in cols:
        p[f"cg:{col}"] = (p[col].fillna("unknown") if col == "box_regime"
                          else [K.group_of_value(col, v, cuts[col]) for v in p[col]])
    return p, named


def judge(name, chart, need, cuts, coins, mkt, in_days, out_days):
    p = positions(chart, coins)
    p_in = p[p.day <= WINDOW_END]
    total, held = side_points(p_in, mkt, in_days)
    pg, named = groups(p_in, need, cuts)
    on = {g["coins"]: side_points(pg[pg[f"cg:{g['column']}"] == g["group"]], mkt, in_days)[0] for g in named}
    out, out_held = side_points(p[p.day >= OUTSIDE_FROM], mkt, out_days)
    return {"idea": name, "in the window": {"points": total, "days held in the falls": held, "on the coins named": on},
            "outside the window": {"points": out, "days held in the falls": out_held},
            "reduces the cause": total > 0,
            "confirmed outside": (out > 0) if out_held else None}


def markdown(rows, need, groups_named):
    out = [f"# The judge: does the idea reduce the cause? ({need['sentence']})", "",
           "The idea's own side points on the portfolio's worst-fall days, per unit of weight: the sign of its marginal "
           "effect on the need's metric (above 0: it reduces the loss).", "",
           "| Idea | In the window (2016-2021) | " + " | ".join(f"on {g}" for g in groups_named) + " | Outside (2022 on) | Reduces the cause | Confirmed outside |",
           "|---|---|" + "---|" * len(groups_named) + "---|---|---|"]
    for r in rows:
        w, o = r["in the window"], r["outside the window"]
        out.append(f"| {r['idea']} | {w['points']:+.2f} ({w['days held in the falls']} days held) | "
                   + " | ".join(f"{w['on the coins named'].get(g, 0):+.2f}" for g in groups_named)
                   + f" | {o['points']:+.2f} ({o['days held in the falls']} days) | {'yes' if r['reduces the cause'] else 'no'} | "
                   f"{'—' if r['confirmed outside'] is None else ('yes' if r['confirmed outside'] else 'no')} |")
    return "\n".join(out) + "\n"


def register_keys():
    """Every register book (step 5 confirmed: kinds confirmed and paying) with a common record, not held by the live
    portfolio."""
    import portfolio_book as pb
    held = set(pb.Book(538.0).weights)
    rows = json.loads((STEPS / "orchestration/ideas_similarities_check/register/books.json").read_text())
    return [r["key"] for r in rows if r["key"] not in held
            and (STEPS / "04_backtest" / r["run"] / "common/backtests" / r["id"] / "chart_bars.csv.gz").exists()]


def charts_of(keys):
    rows = {r["key"]: r for r in json.loads((STEPS / "orchestration/ideas_similarities_check/register/books.json").read_text())}
    return [(k.split("__")[-1], STEPS / "04_backtest" / rows[k]["run"] / "common/backtests" / rows[k]["id"] / "chart_bars.csv.gz") for k in keys]


def judge_one(campaign, chart):
    """One idea's answer (inside a research run: its own record, on the run's coins and windows)."""
    need = json.loads((REASONING / "need" / f"{campaign}_run" / "need.json").read_text())
    chain = json.loads((REASONING / "why" / f"{campaign}_run" / "chain.json").read_text())
    cuts = (chain["chain"][0]["measures"].get("on which coins") or {}).get("thresholds", {})
    coins = coins_read()
    return judge(Path(chart).parent.name, chart, need, cuts, coins, market(coins), window_falls(need),
                 outside_falls(need.get("portfolio")))


def run(campaign, ideas, name="check"):
    need = json.loads((REASONING / "need" / f"{campaign}_run" / "need.json").read_text())
    chain = json.loads((REASONING / "why" / f"{campaign}_run" / "chain.json").read_text())
    cuts = (chain["chain"][0]["measures"].get("on which coins") or {}).get("thresholds", {})
    coins = coins_read()
    mkt = market(coins)
    in_days, out_days = window_falls(need), outside_falls(need.get("portfolio"))
    rows = [judge(n, c, need, cuts, coins, mkt, in_days, out_days) for n, c in ideas]
    named = [g["coins"] for g in need["metric"].get("by coin group") or []]
    d = STEP / f"{campaign}_run"
    d.mkdir(parents=True, exist_ok=True)
    (d / f"{name}.json").write_text(json.dumps({"need": need["sentence"], "ideas": rows}, indent=1) + "\n")
    (d / f"{name}.md").write_text(markdown(rows, need, named))
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--campaign", required=True)
    ap.add_argument("--key", nargs="*", default=[])
    ap.add_argument("--chart", nargs="*", default=[])
    ap.add_argument("--register", action="store_true", help="every register book with a common record, not held")
    ap.add_argument("--name", default="check", help="the output files' name")
    ap.add_argument("--out", type=Path, help="one idea (one --chart): its answer written to this file (inside a run)")
    a = ap.parse_args(argv)
    if a.out:
        if len(a.chart) != 1:
            raise SystemExit("--out takes exactly one --chart")
        r = judge_one(a.campaign, Path(a.chart[0]))
        a.out.parent.mkdir(parents=True, exist_ok=True)
        a.out.write_text(json.dumps(r, indent=1) + "\n")
        print(r["idea"], r["in the window"]["points"], r["outside the window"]["points"], r["reduces the cause"])
        return
    keys = list(a.key) + (register_keys() if a.register else [])
    ideas = charts_of(keys) + [(Path(c).parent.name, Path(c)) for c in a.chart]
    for r in run(a.campaign, ideas, a.name):
        print(r["idea"][:50], r["in the window"]["points"], r["outside the window"]["points"], r["reduces the cause"])


if __name__ == "__main__":
    import pinned
    pinned.ensure()
    main()
