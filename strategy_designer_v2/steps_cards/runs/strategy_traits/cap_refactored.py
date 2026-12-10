"""Step (b) again, each portfolio sized as a real version would be (common/sizing.md: the coin factors, the correlation
factor and the size measured again when the weights change; sizing.factors on the common records), not in the judge's
frame (which keeps the live file's coin factors). Why this cannot leak: as cap.py; the factors are read on all years,
as the live file's were (stated as a limit in the run card)."""
import sys, json, warnings
from pathlib import Path
warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
ST = HERE.parents[1]
sys.path[:0] = [str(ST / "common"), str(ST / "orchestration/combine/helper"), str(HERE)]
import numpy as np, pandas as pd
from cap import capped

if __name__ == "__main__":
    import pinned; pinned.ensure()
    import portfolio_book as pb, sizing as sz, coins as coin_rules
    B = pb.Book(538.0, pb.LIVE); w0 = dict(B.weights); CUT = pd.Timestamp("2022-01-01")
    common = [c + "USD" for c in coin_rules.portfolio_group()]
    def version(w):
        on = B.R.index.get_level_values("coin").isin(common)
        ww = pd.Series(w).reindex(B.R.columns).fillna(0.0); cols = B.R.columns[ww > 0]
        f = sz.factors(B.R[on][cols], B.P[on][cols], ww[cols], [c + "USD" for c in B.coins])
        V = B.at_factors(f["coin_factor"], f["correlation_factor"])
        size = pb.ACCEPTED / (2 * f["worst_fall_at_the_factors"])
        V.m = V.m * size / B.file["size"]                  # at_factors is at the file's size: put the version's own
        return V.daily(w), f, size
    def days_in(k, lo, hi):
        R, P = B.R[k], B.P[k]; day = R.index.get_level_values("day")
        on = R.notna() & ((day >= lo) if lo is not None else True) & ((day < hi) if hi is not None else True)
        v = float(((P != 0) & on)[on].mean()) if on.any() else 0.0
        return 0.0 if np.isnan(v) else v
    periods = {"2016-21": (None, CUT), "from 2022": (CUT, None), "all years": (None, None)}
    def sel(s, lo, hi):
        m = np.ones(len(s), bool)
        if lo is not None: m &= s.index >= lo
        if hi is not None: m &= s.index < hi
        return s[m]
    rows = {}
    def row(name, w):
        d, f, size = version(w)
        r = {"size": round(size, 3), "correlation factor": f["correlation_factor"], "worst fall at the factors": f["worst_fall_at_the_factors"]}
        for p, (lo, hi) in periods.items():
            m = pb.measures(sel(d, lo, hi))
            r[f"{p} | yearly return (sized)"] = m["yearly"]; r[f"{p} | worst fall"] = m["worst_fall"]
            r[f"{p} | Calmar"] = m["calmar"]; r[f"{p} | Sharpe"] = m["sharpe"]
        rows[name] = r
    row("today (re-measured)", w0)
    for chosen, (lo, hi) in (("chosen 16-21", (None, CUT)), ("chosen 22-26", (CUT, None))):
        dd = {k: days_in(k, lo, hi) for k in w0}
        for c in (4/3, 2.0, 3.0):
            row(f"cap {c:.2f}, {chosen}", capped(w0, dd, c))
    T = pd.DataFrame(rows)
    pd.set_option("display.width", 250); print(T.to_string())
    T.to_csv(HERE / "cap_refactored.csv")
