"""Does a candidate that earned in 2016-2021 still earn in 2022-2026? (the operator, 2026-12-10: check before
concluding). Each of v8's 122 candidates alone, at the portfolio's multipliers: its mean daily return and Sharpe per
period; held strategies apart. Why this cannot leak: finished records; each period read on its own.
    VENV gain_persistence.py      (writes gain_persistence.csv beside it; 4 processes)"""
import sys, json, warnings
from pathlib import Path
from multiprocessing import Pool
warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
ST = HERE.parents[1]
sys.path[:0] = [str(ST / "common"), str(ST / "reasoning/judge/helper")]
import numpy as np, pandas as pd
CUT = pd.Timestamp("2022-01-01")

def chunk(keys):
    import portfolio_book as pb, judge as jg
    B = pb.Book(538.0, pb.LIVE); held = dict(B.weights)
    for k in keys:
        if k not in B.R.columns: jg.join_candidate(B, k)
    rows = []
    for k in keys:
        s = B.daily({k: 1.0}); r = {"key": k, "held": k in held}
        for p, x in (("16_21", s[s.index < CUT]), ("22_26", s[s.index >= CUT])):
            r[f"{p} mean bp/day"] = x.mean() * 1e4 if len(x) else np.nan
            r[f"{p} sharpe"] = x.mean() / x.std() * np.sqrt(365) if len(x) > 30 and x.std() else np.nan
        rows.append(r)
    return rows

if __name__ == "__main__":
    import pinned; pinned.ensure()
    cands = json.load(open(ST / "orchestration/combine/portfolios/v8/portfolio.json"))["candidates"]
    with Pool(4) as pool:
        rows = [r for part in pool.map(chunk, [cands[i::4] for i in range(4)]) for r in part]
    pd.DataFrame(rows).set_index("key").to_csv(HERE / "gain_persistence.csv"); print("done", len(rows))
