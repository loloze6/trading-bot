"""Data of Dig 3: recent/fetch.py's own code, its last day moved from 2024-12-31 to 2026-08-31 (rule 19: 2022 to 2026-08 may be observed). No file, no row after 2026-08-31 is asked for. Outside git, in ~/cells_cache.
  VENV_PYTHON cells/fetch.py spot | all | binance | coinbase | deribit | upbit | bitfinex
Changed in the text before it runs: the dates, the folder, and the stamp of a candle (Binance's spot files count in microseconds from 2025-01).   Why this can't leak: recent/fetch.py's note."""
import sys
from pathlib import Path
SRC = Path(__file__).resolve().parents[1] / "recent/fetch.py"; A, B = 'pd.to_datetime(d[0].astype("int64"), unit="ms")', 'pd.to_datetime(d[0].where(d[0] < 1e14, d[0] // 1000).astype("int64"), unit="ms")'
t = SRC.read_text().replace("2024-12", "2026-08").replace("2025-01-01", "2026-09-01").replace("recent_cache", "cells_cache"); assert t.count(A) == 1
t = t.replace(A, B).replace('.replace("/root/premium_cache", str(OUT))', '.replace("/root/premium_cache", str(OUT)).replace(' + repr(A) + ', ' + repr(B) + ')'); assert "2024-12" not in t and "2025-" not in t and t.count(repr(B)) == 1 and t.count(A) == 1
assert sys.argv[1] in ("spot", "all", "binance", "coinbase", "deribit", "upbit", "bitfinex")
exec(compile(t, str(SRC), "exec"), {"__name__": "__main__", "__file__": str(SRC)})
