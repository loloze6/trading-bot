"""Item 8 of the reading (a CHECK): the 1h/4h books' regime differs from the daily one on 17-21 % of their coin-days.
By the regime's contract, or a defect? For each hourly or 4-hour book of a version: its record's two columns at each
day's last bar (as the box reader reads them, boxes.day_regimes) against (1) the contract's own calculation at the
record's bar size (regime.bar_states(coin, bar): the lengths in days times the bars per day) at the same bar, and (2) the
daily calculation (regime.bar_states(coin, '1d')) at that day. Equal to (1): computed as the contract says.

  VENV_PYTHON runs/night_test_entry_day_box/item8_regime_bar_size.py v8      writes item8_<v>.json
Why this cannot leak: finished records read after the fact.
"""
import json, sys
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent; STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "orchestration/portfolio_analysis/helper"))
import analyse_portfolio as A  # noqa: E402
R, bx = A.R, A.bx
for v in sys.argv[1:]:
    p, rows, weights = A.version(v)
    out = {"version": v, "books": []}
    tot = {}
    for k in weights:
        rec = A.record_of(rows[k]); bar = R.record_bar(rec)
        if bar == "1d":
            continue
        b = A.coin_days(rec)
        b = pd.concat([R.with_columns(g.reset_index(drop=True), c, rec, bx.DATA) for c, g in b.groupby("coin")], ignore_index=True)
        ts = pd.to_datetime(b.timestamp, format="ISO8601", utc=True).dt.tz_localize(None)
        own, daily = [], []
        for c, g in b.assign(ts=ts).groupby("coin"):
            s_own = R.bar_states(c, bar, None, bx.DATA).reindex(g.ts.to_numpy())
            s_day = R.bar_states(c, "1d", None, bx.DATA).reindex(g.day.to_numpy())
            own.append(pd.DataFrame({"t": g[R.COLUMNS["trend"]].to_numpy() == s_own[R.COLUMNS["trend"]].fillna(R.UNKNOWN).to_numpy(),
                                     "a": g[R.COLUMNS["agitation"]].to_numpy() == s_own[R.COLUMNS["agitation"]].fillna(R.UNKNOWN).to_numpy()}))
            daily.append(pd.DataFrame({"t": g[R.COLUMNS["trend"]].to_numpy() == s_day[R.COLUMNS["trend"]].fillna(R.UNKNOWN).to_numpy(),
                                       "a": g[R.COLUMNS["agitation"]].to_numpy() == s_day[R.COLUMNS["agitation"]].fillna(R.UNKNOWN).to_numpy()}))
        o, d = pd.concat(own), pd.concat(daily)
        row = {"key": k, "bar": bar, "coin_days": len(o), "has_columns": bool(R.COLUMNS["trend"] in pd.read_csv(rec / "chart_bars.csv.gz", nrows=1).columns),
               "same_as_contract_own_bar": int((o.t & o.a).sum()), "same_as_daily": int((d.t & d.a).sum()),
               "daily_trend_differs": int((~d.t).sum()), "daily_agitation_differs": int((~d.a).sum())}
        out["books"].append(row); print(row, flush=True)
        t = tot.setdefault(bar, {"coin_days": 0, "same_as_contract_own_bar": 0, "same_as_daily": 0, "daily_trend_differs": 0, "daily_agitation_differs": 0})
        for x in t: t[x] += row[x]
    out["by_bar"] = tot
    (HERE / f"item8_{v}.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(tot, indent=1))
