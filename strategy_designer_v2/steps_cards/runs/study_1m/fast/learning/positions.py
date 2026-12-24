"""Two files asked by the study session from the reading ALREADY done; no new reading, no figure computed or shown.   VENV_PYTHON positions.py
 tables/final_mark_daily.csv.gz   day; before_costs_funding_in = the day's gain on Kraken Futures' mark before costs, funding taken off; traded = dollars traded that day, share of the account.
                                  After costs at k bps a side = before_costs_funding_in - traded x k / 10,000
 tables/final_changes.csv.gz      known_at (UTC, the hour's close at which the position is decided), coin, way (1, -1, 0 = out): the candidate's changes, 2022-01-01 to 2026-08-31, all coins with a signal. A coin whose
                                  mark had not started, or missed that hour, waits for its next price in the daily file.
The positions were not saved by final.py: the same models are taught again (same seed, same rows). Accepted only if at 9.5 bps they give back trees_4h_mark_daily_final.csv.gz; otherwise nothing is written."""
from multiprocessing import get_context
import numpy as np, pandas as pd
import final as F, walk as W, signals as S, fast
if __name__ == "__main__":
    M = pd.read_pickle(S.CACHE / "hours_final" / "mark.pkl.gz"); X, b = S.build(fast.COINS, F.LAST, S.load(fast.COINS, F.LAST, "hours_final")); Q = pd.date_range("2022-01-01", "2026-10-01", freq="QS"); F.JOBS = {"candidate": ("", X, b, None)}
    with get_context("fork").Pool(4) as p: got = p.map(F.part, [("candidate", Q[i:i + 2]) for i in range(len(Q) - 1)][::-1], chunksize=1)[::-1]
    s, w = (pd.concat([g[j] for g in got]).reindex(b["close"].index) for j in (1, 2)); P = W.rule((s * w * b["s"] * 2).where(b["age"] >= 2160)); h, r, g, c, f, t, n = fast.run(P, {"close": M, "bar": "1h", "from": fast.FIRST}); D = lambda x: x.sum(axis=1).div(n).fillna(0).resample("D").sum()
    out = pd.DataFrame({"before_costs_funding_in": D(g) - D(f), "traded": D(t)}); old = pd.read_csv(W.RES / "trees_4h_mark_daily_final.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]; d = (out.before_costs_funding_in - out.traded * 9.5e-4 - old).abs().max(); print("largest difference with the reading's daily series:", d); assert len(old) == len(out) and d < 1e-6, "not the same positions"
    out.to_csv(W.RES / "final_mark_daily.csv.gz", float_format="%.8g"); q = P[fast.FIRST:]; ch = q.ne(q.shift().fillna(0)); x = q.where(ch).stack().rename("way").reset_index(); x.columns = ["known_at", "coin", "way"]; x["known_at"] += pd.Timedelta("1h"); x["way"] = x.way.astype(int); x.to_csv(W.RES / "final_changes.csv.gz", index=False); print("days", len(out), "changes", len(x), "coins", x.coin.nunique(), "changes a day", round(len(x) / len(out), 1))
