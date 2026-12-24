"""The first minute of every hour on Binance's perpetuals, our 25 coins, 2022-01 to 2026-08: open and close of the one-minute candle hh:00 -> CACHE/m0/COIN.pkl.   CACHE=DIR VENV_PYTHON minute_fetch.py
Why this can't leak: finished candles; nothing after 2026-08 is asked for."""
import facts_fetch as F, pandas as pd
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
D = F.C / "m0"; D.mkdir(exist_ok=True)
def one(a):
    c, m = a; f = D / f"{c}_{m}.pkl"
    if f.exists(): return
    try: x = F.rows(f"data/futures/um/monthly/klines/{c}USDT/1m/{c}USDT-1m-{m}.zip", [0, 1, 4])
    except RuntimeError: x = None
    if x is not None: x.index = pd.to_datetime(x[0], unit="ms"); x = x[x.index.minute == 0][[1, 4]].set_axis(["open", "close"], axis=1)
    pd.to_pickle(x, f)
if __name__ == "__main__":
    J = [(c, str(m)) for c in F.OURS for m in pd.period_range("2022-01", "2026-08", freq="M")]
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(10) as ex: list(ex.map(one, J))
    print("done", len(list(D.glob("*.pkl"))))
