"""The fetched tables of /root/later, read once for the looks of why.py. Why this can't leak: reading only; nothing after 2026-08-31 is on disk."""
import json
from pathlib import Path
import pandas as pd
D = Path("/root/later"); P, S, F, OI = (pd.read_pickle(D / f"{n}.pkl") for n in ("perp", "spot", "funding", "open")); assert P["close"].index.max() <= pd.Timestamp("2026-08-31"); pages = {pd.Timestamp(k): v for k, v in json.loads((D / "supply.json").read_text()).items()}
