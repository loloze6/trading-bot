"""A25 (a), a check: do the books' records give one coin-day the same regime? (the portfolio's coin-days, by bar size)
  VENV_PYTHON runs/night_readings_a25_b28/a25a_agreement.py v8 v11"""
import json, sys
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "orchestration" / "portfolio_analysis" / "helper"))
import analyse_portfolio as AP  # noqa: E402

for v in sys.argv[1:]:
    p, rows, weights = AP.version(v)
    c = AP.contributions(weights, rows)
    c["bar"] = c.key.str.rsplit("_", n=1).str[-1]
    c["reg"] = c.regime.fillna("unknown")
    daily = c[c.bar == "1d"].drop_duplicates(["coin", "day"]).set_index(["coin", "day"]).reg
    out = {"version": v}
    for bar, g in c.groupby("bar"):
        g = g.drop_duplicates(["key", "coin", "day"])
        d = daily.reindex(pd.MultiIndex.from_arrays([g.coin, g.day])).to_numpy()
        m = pd.notna(d)
        same = (g.reg.to_numpy()[m] == d[m])
        out[bar] = {"book_coin_days": int(len(g)), "compared_with_1d": int(m.sum()), "same_regime": int(same.sum()),
                    "unknown_share": float((g.reg == "unknown").mean()),
                    "unknown_share_1d_same_days": float((d[m] == "unknown").mean()),
                    "points_no_box": float(100 * g[g.group == AP.NO_BOX].contribution.sum()),
                    "points_all": float(100 * g.contribution.sum())}
        diff = pd.DataFrame({"own": g.reg.to_numpy()[m], "daily": d[m]})
        out[bar]["top_differences"] = diff[diff.own != diff.daily].value_counts().head(8).pipe(lambda s: {f"{a} | 1d: {b}": int(n) for (a, b), n in s.items()})
    (HERE / f"a25a_agreement_{v}.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))
