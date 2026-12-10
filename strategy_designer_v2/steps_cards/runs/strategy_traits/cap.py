"""Strategy traits, step (b) (runs/STRATEGY_TRAITS_RUN.md): an exposure cap on the live portfolio's weights, judged.
Why this cannot leak: the days in a position are read on one period (chosen), the portfolio judged on the others."""
import sys, json, warnings
from pathlib import Path
warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
ST = HERE.parents[1]
sys.path[:0] = [str(ST / "common"), str(ST / "reasoning/judge/helper")]
import numpy as np, pandas as pd

def capped(w, d, c):
    """Lower the weights whose exposure share (w*d / sum) is above c/n, until none is; the others unchanged."""
    w = dict(w); n = len(w); cap = c / n
    for _ in range(100):
        e = {k: w[k] * d[k] for k in w}; tot = sum(e.values())
        over = [k for k in w if e[k] / tot > cap + 1e-12]
        if not over: break
        rest = tot - sum(e[k] for k in over)                 # exposure of those under the cap, unchanged
        # each one over the cap gets e_k = cap * T, with T = rest + len(over) * cap * T  ->  T = rest / (1 - len(over) * cap)
        T = rest / (1 - len(over) * cap) if len(over) * cap < 1 else tot
        for k in over: w[k] = cap * T / d[k]
    return w

if __name__ == "__main__":
    import pinned; pinned.ensure()
    import portfolio_book as pb, judge as jg
    B = pb.Book(538.0, pb.LIVE); w0 = dict(B.weights)
    CUT = pd.Timestamp("2022-01-01")
    periods = {"2016-21": (None, CUT), "from 2022": (CUT, None), "all years": (None, None)}
    def days_in(k, lo, hi):
        R, P = B.R[k], B.P[k]; day = R.index.get_level_values("day")
        on = R.notna() & ((day >= lo) if lo is not None else True) & ((day < hi) if hi is not None else True)
        v = float(((P != 0) & on)[on].mean()) if on.any() else 0.0
        return 0.0 if np.isnan(v) else v
    def row(w, name):
        size = pb.ACCEPTED / (2 * B.factors_fall(w)); m0 = B.m
        B.m = m0 * size / B.file["size"]; acc = B.daily(w); B.m = m0
        d = B.daily(w); out = {"portfolio": name, "size": round(size, 3)}
        for p, (lo, hi) in periods.items():
            def sel(s):
                m = np.ones(len(s), bool)
                if lo is not None: m &= s.index >= lo
                if hi is not None: m &= s.index < hi
                return s[m]
            m, ma = pb.measures(sel(d)), pb.measures(sel(acc))
            out[f"{p} | return at accepted fall"] = ma["yearly"]; out[f"{p} | Calmar"] = m["calmar"]
            out[f"{p} | worst fall"] = m["worst_fall"]; out[f"{p} | Sharpe"] = m["sharpe"]
        return out
    res = {"base": row(w0, "today")}; weights = {}
    for chosen, (lo, hi) in (("chosen on 2016-21", (None, CUT)), ("chosen on 2022-26", (CUT, None))):
        d = {k: days_in(k, lo, hi) for k in w0}
        for c in (4/3, 2.0, 3.0):
            w = capped(w0, d, c); name = f"cap {c:.2f}, {chosen}"
            res[name] = row(w, name)
            weights[name] = {pb.short(k): (round(w0[k], 3), round(w[k], 3), round(d[k] * 100, 1)) for k in w0 if abs(w[k] - w0[k]) > 1e-9}
    T = pd.DataFrame(res.values()).set_index("portfolio")
    pd.set_option("display.width", 250); print(T.T.to_string())
    for n, ch in weights.items(): print(n, "| changed (weight today, capped, days in %):", ch)
    json.dump({"rows": res, "weights_changed": weights}, open(HERE / "cap.json", "w"), indent=1, default=str)
