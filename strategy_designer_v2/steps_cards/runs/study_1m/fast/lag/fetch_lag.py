"""Direction 11's minutes, 2022-03-24 to 2024-12-31 ONLY (rule 6: nothing from 2025 is asked for).  STUDY_CACHE=DIR VENV_PYTHON fetch_lag.py perp | trade | mark
Binance's perpetual, Kraken Futures' trades and mark price, one-minute candles, by direction 5's routes (limits/fetch_minutes.py); one file a coin in STUDY_CACHE/min/lag_*; resumes.
PEPE is 1000PEPE on Binance (only its moves are used). Why this can't leak: the last date is in every request and asserted on the rows."""
import sys; from concurrent.futures import ProcessPoolExecutor; from pathlib import Path
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H.parent / "limits"), str(H.parent)]
import pandas as pd, fetch_minutes as fm; from fast_coins import COINS
if __name__ == "__main__":
    k = sys.argv[1]
    with ProcessPoolExecutor(4) as ex:
        if k == "perp":
            for r in ex.map(fm.coin, [("lag_perp", "futures/um", "1000PEPE" if c == "PEPE" else c, pd.period_range("2022-03", "2024-12", freq="M"), "2025-01-01") for c in COINS]): print(k, *r, flush=True)
        else:
            for r in ex.map(fm.kraken, COINS, [k] * len(COINS), [f"lag_{k}"] * len(COINS), ["2025-01-01"] * len(COINS)): print(k, *r, flush=True)
