"""The 20 market signals of dig 1, one row an hour, for the other directions to test at their own hours.   VENV_PYTHON rise/share/write_signals.py -> rise/share/market_signals.csv.gz
known_at = the UTC hour from which the row may be used (its figures were all stamped at or before it). Each signal = its rank among its own last 180 days, -1 lowest to 1 highest; empty = no data. hot = 1 when the average coin is agitated (top fifth of its last year) and up over 30 days.
2022-01-01 to 2026-08-31, nothing later. Observed years: they prove nothing alone. Meaning of each signal: observe.py's header.
Why this can't leak: every signal is built and ranked on rows stamped at or before known_at (fetch.py stamps a row at the hour it is KNOWN); the ranking window looks back only. fear is a daily figure, used from the next day."""
import sys; from pathlib import Path
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H.parent))
import pandas as pd, fetch as F
D = pd.read_pickle(F.D / "signals.pkl"); X = D["rank"].round(2); X.insert(0, "hot", D["hot"].astype(int)); X.index.name = "known_at"
assert X.index.max() < pd.Timestamp("2026-09-01") and X.index.is_unique; X.to_csv(H / "market_signals.csv.gz", compression={"method": "gzip", "mtime": 0}); print(X.shape, X.index[0], X.index[-1], X.isna().mean().round(2).to_dict())
