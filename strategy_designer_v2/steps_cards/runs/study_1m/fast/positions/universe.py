"""The 25 dollar perpetuals most traded over the 30 days before each day (Binance, dead ones in), 2022 to 2024. member(): day x pair, True when in. Why this can't leak: the volumes of the days before only; listed 30 days at least."""
import os, sys
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE.parent.parent)); os.environ.setdefault("STUDY_CACHE", "/root/pos_data"); from cross_section_wide import ok
NOT = {"BTCDOMUSDT", "DEFIUSDT", "BLUEBIRDUSDT", "FOOTBALLUSDT", "USDCUSDT"}
def load(): x = pd.read_pickle("/root/pos_data/perps.pkl"); assert x["close"].index[-1] < pd.Timestamp("2025-01-01"); k = [p for p in x["close"] if ok(p) and p not in NOT]; return {n: v.reindex(columns=k) for n, v in x.items()}
def member(x, n=25): v = x["value"].resample("D").sum(min_count=1); m = v.rolling(30, min_periods=30).mean().shift(1).where(v.notna()); return (m.rank(axis=1, ascending=False) <= n)["2021-12":]
if __name__ == "__main__": M = member(load()); print(" ".join(M.columns[M.any()]))
