"""Iteration 9: a volatility target on the portfolio (exposure = min(2, sigma_ref / sigma_60 through d-1)), against the
fixed mix, paired over rule 4's 101 orders on four splits.

  /home/user/venv/bin/python runs/night_20261217/portfolio_creation/iter9_vol_target.py

Why this cannot leak: the books and weights are read on the estimation windows (frame.py); sigma_60 at day d uses the
portfolio's returns up to the close of d-1 only; sigma_ref is read on the estimation windows; no return chooses.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import frame as F  # noqa: E402
import iter6_rules_both_ways as I6  # noqa: E402
import iter7_pool as I7  # noqa: E402
import iter8_four_splits as I8  # noqa: E402
import combine as cb  # noqa: E402

CAP = 2.0


def targeted(d, WE, days=60, cap=CAP):
    """The portfolio's daily returns times its exposure: min(cap, sigma_ref / sigma over the `days` before each day)."""
    d = d.sort_index()
    s = d.rolling(days, min_periods=20).std().shift(1)
    ref = I7.on(d, WE).std()
    e = (ref / s).clip(upper=cap).fillna(1.0)
    return d * e, e


if __name__ == "__main__":
    out = {}
    for sname, (WE, WJ) in I7.SPLITS.items():
        adm, boxes = I6.admitted(I6.PAY, WE, ("paying",))
        rng = np.random.default_rng(20261217)
        orders = [list(adm)] + [list(rng.permutation(adm)) for _ in range(100)]
        rows = []
        for o in orders:
            c = I8.chosen_of(o, boxes, WE)
            d = F.portfolio(cb.rule5({k: boxes[k] for k in c})[0]); r = {"fixed": I7.at20(I7.on(d, WJ)), "fixed sharpe": cb.sharpe(I7.on(d, WJ)),
                                                                     "fixed fall": F.up.worst_fall(I7.on(d, WJ))}
            for days in (20, 60, 120):
                v, e = targeted(d, WE, days)
                r[f"vt{days}"] = I7.at20(I7.on(v, WJ)); r[f"vt{days} sharpe"] = cb.sharpe(I7.on(v, WJ))
                r[f"vt{days} won"], r["n"] = I7.windows_won(d, v, WJ)
                if days == 60:
                    r["mean exposure"] = float(I7.on(e, WJ).mean()); r["at cap share"] = float((I7.on(e, WJ) >= CAP - 1e-9).mean())
            rows.append(r)
        R = pd.DataFrame(rows); s = {"fixed brief": R.fixed[0], "fixed mean": round(float(R.fixed.mean()), 4),
                                     "mean exposure (60)": round(float(R["mean exposure"].mean()), 3), "share of days at the cap": round(float(R["at cap share"].mean()), 3)}
        for days in (20, 60, 120):
            k = f"vt{days}"
            s[k] = {"orders above fixed": f"{int((R[k] > R.fixed).sum())} of 101", "mean difference": round(float((R[k] - R.fixed).mean()), 4),
                    "mean": round(float(R[k].mean()), 4), "Sharpe above": int((R[k + ' sharpe'] > R['fixed sharpe']).sum()),
                    "windows won pooled": f"{int(R[k + ' won'].sum())} of {int(R.n.sum())}"}
        out[sname] = s; print(sname, json.dumps(s, default=str), flush=True)
        R.to_csv(Path(__file__).resolve().parent / f"iter9_sets_{sname.replace(' ', '').replace('>', '')}.csv", index=False)
    (Path(__file__).resolve().parent / "iter9_vol_target.json").write_text(json.dumps(out, indent=1, default=str))
