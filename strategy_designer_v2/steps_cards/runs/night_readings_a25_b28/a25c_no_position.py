"""A25 (c): what the group "no position at the close" is in the records, how much it costs, and why.

  VENV_PYTHON runs/night_readings_a25_b28/a25c_no_position.py v8 v11    writes runs/night_readings_a25_b28/a25c_<v>.json

Each book's coin-days as the analysis reads them (`analyse_portfolio.record_coin_days`, unchanged), with the position
at the day's close beside the position at the previous close; the contributions from `analyse_portfolio.contributions`
(unchanged). A coin-day's move: flat -> flat, flat -> held (an entry: the position was opened during or at the end of
the day), held -> flat (an exit), held -> held. Why this cannot leak: finished records read after the fact.
"""
import json, sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "orchestration" / "portfolio_analysis" / "helper"))
import analyse_portfolio as AP  # noqa: E402

EPS = 1e-9


def main():
    for v in sys.argv[1:]:
        p, rows, weights = AP.version(v)
        c = AP.contributions(weights, rows)
        parts = []
        for k, w in weights.items():
            b = AP.book_coin_days(rows[k])
            if b is None:
                continue
            parts.append(b[["coin", "day", "position", "prev_position", "ret"]].assign(key=k))
        b = pd.concat(parts, ignore_index=True)
        c = c.merge(b, on=["key", "coin", "day"], how="left", validate="one_to_one")
        c["bar"] = c.key.str.rsplit("_", n=1).str[-1]
        held_before, held_after = c.prev_position.abs() > EPS, c.position.abs() > EPS
        c["move"] = np.select([~held_before & ~held_after, ~held_before & held_after, held_before & ~held_after],
                              ["flat -> flat", "flat -> held (entry)", "held -> flat (exit)"], "held -> held")
        c["pts"] = 100 * c.contribution
        res = {"version": v, "portfolio_points": float(c.pts.sum())}
        nop = c[c.group == AP.NO_POSITION]
        res["no_position_points"] = float(nop.pts.sum())
        res["no_position_by_bar_move"] = {f"{a} | {m}": {"rows": int(len(g)), "moved": int((g.ret.abs() > 1e-12).sum()),
                                                          "points": round(float(g.pts.sum()), 3),
                                                          "negative_share": float((g.ret < -1e-12).mean())}
                                          for (a, m), g in nop.groupby(["bar", "move"])}
        res["no_position_by_book"] = {k: round(float(g.pts.sum()), 3) for k, g in nop.groupby("key")}
        # daily books: an entry day's return is the entry's cost alone (the position is taken at the day's close)
        d1 = c[(c.bar == "1d") & (c.move == "flat -> held (entry)")]
        rate = (-d1.ret / d1.position.abs())
        res["daily_entry_cost_rate"] = {"median": float(rate.median()), "p10": float(rate.quantile(.1)),
                                        "p90": float(rate.quantile(.9)), "entries": int(len(d1)),
                                        "returns_positive": int((d1.ret > 1e-12).sum())}
        # every entry day and every exit day, whichever group they fall in (no box included)
        res["by_move_points"] = {f"{a} | {m}": round(float(g.pts.sum()), 3) for (a, m), g in c.groupby(["bar", "move"])}
        res["by_move_group"] = {f"{m} | {gr}": round(float(g.pts.sum()), 3) for (m, gr), g in
                                c[c.move != "held -> held"].groupby(["move", c.group.where(c.group.isin([AP.NO_BOX, AP.NO_POSITION]), "a box")])}
        # an estimate of the daily books' exit cost: the same rate on the position closed (prev_position)
        r = res["daily_entry_cost_rate"]["median"]
        ex = c[(c.bar == "1d") & (c.move == "held -> flat (exit)")]
        res["daily_exit_cost_estimate_points"] = float(-(ex.key.map(weights) * ex.prev_position.abs() * r / ex.day.map(c.groupby("day").coin.nunique())).sum() * 100)
        en = c[(c.bar == "1d") & (c.move == "flat -> held (entry)")]
        res["daily_entry_points_all_groups"] = float(en.pts.sum())
        # by year
        res["no_position_by_year"] = {int(y): round(float(g.pts.sum()), 3) for y, g in nop.groupby(nop.day.dt.year)}
        (HERE / f"a25c_{v}.json").write_text(json.dumps(res, indent=1))
        print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
