"""The model's RAW forecast, every hour and coin, for crossings (the trading rule's positions are in share/signals/).   VENV_PYTHON raw.py -> share/raw/learning_trees_<1|4|8|24>h_<move|size>.csv.gz
First column known_at = the hour's CLOSE (UTC), one column a coin, whole basis points: move = the expected move over the hours ahead, with its sign; size = the expected |move|. Empty = nothing said.
Read:  pd.read_csv(f, index_col=0, parse_dates=True) / 1e4.   Can't leak: said from that hour and before by a model taught on hours before its quarter; 2018-04 to 2021-12."""
import pandas as pd, signals as S, walk as W, fast
X, b = S.build(fast.COINS); D = W.HERE / "share" / "raw"; D.mkdir(parents=True, exist_ok=True)
for h in (1, 4, 8, 24):
    z = pd.read_pickle(S.CACHE / f"said_trees_{h}h_real.pkl"); size = (z["size"] * b["s"] * h ** .5).where(b["age"] >= 2160)
    for n, v in (("size", size), ("move", size * z["way"])): v = (v["2018-04-01":].dropna(axis=1, how="all") * 1e4).round().astype("Int32"); v.index = (v.index + pd.Timedelta("1h")).rename("known_at"); v.to_csv(D / f"learning_trees_{h}h_{n}.csv.gz")
