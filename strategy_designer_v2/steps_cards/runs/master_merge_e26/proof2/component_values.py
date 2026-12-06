"""Proof 2 (MASTER_MERGE_E26): every component value of one v8 config on one coin, bar by bar, computed by the
bot tree given (cwd = that tree's trading-bot/). The bars are the same file for both trees (passed by path).

  VENV python component_values.py CONFIG BAR DATA_CSV START END OUT.npz
Writes: ts (bar times), for each component "<regime>/<id>": ready (bool) and raw (float), plus
required_bars / stable_bars of the strategy in this tree.
"""
import sys, os, json
import numpy as np
import pandas as pd

sys.path.insert(0, os.getcwd())
import logging
logging.disable(logging.CRITICAL)
from strategies.main_strategy import AdvancedStrategy

cfg, bar, data_csv, start, end, out = sys.argv[1:7]
interval = {"1h": 3600, "4h": 14400, "1d": 86400}[bar]
st = AdvancedStrategy(config_path=cfg, candle_interval_seconds=interval)
df = pd.read_csv(data_csv, usecols=["timestamp", "open", "high", "low", "close", "volume"])
df["timestamp"] = pd.to_datetime(df["timestamp"])
df = df[(df["timestamp"] >= pd.Timestamp(start)) & (df["timestamp"] < pd.Timestamp(end) + pd.Timedelta(days=1))]
df = df.reset_index(drop=True)
eng = st.strategy_engine
keys = [(r, c) for r, comps in eng._components.items() for c in comps]
ready = np.zeros((len(df), len(keys)), dtype=bool)
raw = np.full((len(df), len(keys)), np.nan)
for i in range(len(df)):
    st.update(df.iloc[i:i + 1])
    for j, (r, c) in enumerate(keys):
        comp = eng._components[r][c]
        if comp.is_ready():
            ready[i, j] = True
            raw[i, j] = comp.raw_value()
np.savez_compressed(out, ts=df["timestamp"].astype("int64").to_numpy(), keys=np.array([f"{r}/{c}" for r, c in keys]),
                    classes=np.array([type(eng._components[r][c]).__name__ for r, c in keys]),
                    ready=ready, raw=raw, required_bars=st.required_bars,
                    stable_bars=getattr(st, "stable_bars", -1), errors=st.component_error_count)
print(out, len(df), st.required_bars, getattr(st, "stable_bars", -1), st.component_error_count)
