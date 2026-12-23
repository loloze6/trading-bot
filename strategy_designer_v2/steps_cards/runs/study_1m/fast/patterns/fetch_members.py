"""One-minute candles to 2021-12 of every coin that was ever among the 25 most traded of its time (scales/at_the_time.py), for rel24_fills.py. Large: outside git, STUDY_CACHE/min/members.
Why this can't leak: the list is made day by day from the 30 days before; direction 5's fetcher asserts that no row is after 2021-12."""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE.parent / "limits"), str(HERE.parent / "scales"), str(HERE.parent / "scales/share")]
import pandas as pd, at_the_time as A, fetch_minutes as fm
if __name__ == "__main__":
    px = A.merged("1h"); M = A.members(px, "1h")["2018-04":]; J = []; C = px["close"]
    for c in M.columns[M.any()]: z = M.index[M[c]]; J.append(("members", "spot", c, list(pd.period_range(max(z[0] - pd.Timedelta("5D"), pd.Timestamp("2017-08-01")), min(z[-1] + pd.Timedelta("2D"), pd.Timestamp("2021-12-31")), freq="M")), "2022-01-01"))
    assert not {j[2] for j in J} & {"ICP", "CVX", "QNT", "MANA"}; print(len(J), "coins", sum(len(j[3]) for j in J), "months", flush=True)
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(fm.coin, sorted(J, key=lambda j: -len(j[3]))): print(*r, flush=True)
