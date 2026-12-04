"""A25 (a): the portfolio's coin-days of unknown regime ("no box"), their causes, their money and their risk.

  VENV_PYTHON runs/night_readings_a25_b28/a25a_no_box.py v8 v11      writes runs/night_readings_a25_b28/a25a_<v>.json

Reads (never writes) a version's books' common records, through `analyse_portfolio.contributions` imported unchanged
(the same groups as the analysis), and, to name a cause, the record's regime columns at the previous close and the
coin's daily price file (its first day: the history the regime has). Why this cannot leak: finished records read after
the fact; nothing here feeds a decision.
"""
import json, sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "orchestration" / "portfolio_analysis" / "helper"))
import analyse_portfolio as AP  # noqa: E402
from lib import coin_days  # noqa: E402
import regime as R  # noqa: E402
import boxes as bx  # noqa: E402

DATA = bx.DATA
TREND_DAYS, AGIT_DAYS = 220, 475


def first_day(coin, cache={}):
    if coin not in cache:
        f = Path(DATA) / f"kraken_{coin}_1d.csv"
        cache[coin] = pd.Timestamp(pd.read_csv(f, usecols=["timestamp"], nrows=1).timestamp.iloc[0])
    return cache[coin]


def states(rec):
    """Per (coin, day): the record's trend and agitation at the day's close (its columns, or step 4's calculation)."""
    b = coin_days(rec)
    b = pd.concat([R.with_columns(g.reset_index(drop=True), coin, rec, DATA) for coin, g in b.groupby("coin")],
                  ignore_index=True)
    s = b.set_index(["coin", "day"])[[R.COLUMNS["trend"], R.COLUMNS["agitation"]]]
    s.columns = ["trend", "agitation"]
    return s[~s.index.duplicated()]


def cause_table(c, rows):
    out = []
    for k, g in c[c.group == AP.NO_BOX].groupby("key"):
        s = states(AP.record_of(rows[k]))
        prev = pd.MultiIndex.from_arrays([g.coin, g.day - pd.Timedelta(days=1)])
        st = s.reindex(prev)
        hist = (g.day - pd.Timedelta(days=1) - g.coin.map(first_day)).dt.days.to_numpy() + 1
        t, a = st.trend.to_numpy(), st.agitation.to_numpy()
        cause = np.select(
            [pd.isna(t), (t == R.UNKNOWN) & (hist < TREND_DAYS), (a == R.UNKNOWN) & (hist < AGIT_DAYS),
             (a == R.UNKNOWN), (t == R.UNKNOWN)],
            ["no previous day", "trend warm-up (<220 d)", "agitation warm-up (<475 d)", "agitation unsettled",
             "trend unknown, other"], "other")
        out.append(g.assign(cause=cause, history=hist, trend=t, agitation=a))
    return pd.concat(out)


def main():
    for v in sys.argv[1:]:
        p, rows, weights = AP.version(v)
        c = AP.contributions(weights, rows)
        c["year"] = c.day.dt.year
        nb = cause_table(c, rows)
        port = c.groupby("day").contribution.sum()
        var = port.var()
        groups = c.groupby(["day", "group"]).contribution.sum().unstack(fill_value=0.0).reindex(port.index, fill_value=0.0)
        risk = {gname: float(groups[gname].cov(port) / var) for gname in groups}
        # coin-days of the portfolio (unique coin, day) with any book in no box; and in a position at the previous close
        cd = c.drop_duplicates(["coin", "day"])
        rec = {"version": v, "portfolio_sum_points": 100 * float(port.sum()),
               "coin_days_portfolio": int(len(cd)),
               "rows_book_coin_days": int(len(c)), "rows_no_box": int((c.group == AP.NO_BOX).sum()),
               "coin_days_regime_unknown": int(cd.regime.isna().sum()),
               "by_group_points": {k: 100 * float(x) for k, x in c.groupby("group").contribution.sum().items()},
               "risk_share_by_group": risk,
               "no_box_in_position": int((nb.contribution.abs() > 0).sum())}
        # positions in no box: position at previous close nonzero? rebuild from wr != 0 (a day's return moves only in position or at a trade)
        nb["moved"] = nb.wr.abs() > 1e-12
        cz = nb.groupby("cause").agg(rows=("contribution", "size"), moved=("moved", "sum"),
                                     points=("contribution", lambda x: 100 * x.sum()))
        rec["no_box_by_cause"] = cz.reset_index().to_dict("records")
        cdn = nb.drop_duplicates(["coin", "day"])
        rec["no_box_coin_days_by_cause"] = cdn.cause.value_counts().to_dict()
        rec["no_box_by_year"] = (nb.groupby("year").contribution.sum() * 100).round(2).to_dict()
        rec["no_box_by_year_cause"] = {f"{y} {k}": round(100 * x, 2) for (y, k), x in nb.groupby(["year", "cause"]).contribution.sum().items()}
        rec["all_by_year"] = (c.groupby("year").contribution.sum() * 100).round(2).to_dict()
        coin = nb.groupby("coin").agg(points=("contribution", lambda x: 100 * x.sum()), rows=("contribution", "size"),
                                      first=("coin", lambda s: str(first_day(s.iloc[0]).date())))
        coin["warmup_points"] = nb[nb.cause.str.contains("warm-up")].groupby("coin").contribution.sum() * 100
        rec["no_box_by_coin"] = coin.fillna(0).sort_values("points", ascending=False).round(2).reset_index().to_dict("records")
        rec["no_box_by_book"] = (nb.groupby("key").contribution.sum() * 100).round(2).sort_values().to_dict()
        # the share of the portfolio's coin-days per coin whose regime is unknown, and the coins' first days
        u = cd.assign(unk=cd.regime.isna()).groupby("coin").unk.agg(["sum", "size"])
        rec["unknown_share_by_coin"] = {k: [int(r["sum"]), int(r["size"])] for k, r in u.iterrows()}
        # what the no-box money would be if the warm-up were cut: what is left in agitation unsettled / other
        # standalone measures: the portfolio without the no-box contributions (information only)
        kept = port - c[c.group == AP.NO_BOX].groupby("day").contribution.sum().reindex(port.index, fill_value=0.0)
        sh = lambda r: float(r.mean() / r.std() * np.sqrt(365))
        rec["sharpe_all"], rec["sharpe_without_no_box"] = sh(port), sh(kept)
        nbs = c[c.group == AP.NO_BOX].groupby("day").contribution.sum().reindex(port.index, fill_value=0.0)
        rec["sharpe_no_box_alone_on_portfolio_days"] = sh(nbs)
        (HERE / f"a25a_{v}.json").write_text(json.dumps(rec, indent=1, default=str))
        print(json.dumps(rec, indent=1, default=str)[:6000])


if __name__ == "__main__":
    main()
