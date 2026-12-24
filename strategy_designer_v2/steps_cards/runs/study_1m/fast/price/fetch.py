"""Raw prices for price/learn.py: the checker's own fetchers, only our 25 coins.   CACHE=DIR VENV_PYTHON price/fetch.py    -> CACHE/fh/COIN.pkl (Binance's perpetuals, hourly), CACHE/mark/COIN.pkl (Kraken's mark, hourly)
Why this can't leak: finished candles; nothing after 2026-08-31 is asked for; none of the 4 final coins."""
import os, shutil, sys; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
F = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(F / "checker")); D = Path(os.environ["CACHE"]); D.mkdir(exist_ok=True)
for f in ("learning/tables/final_changes.csv.gz", "spread/by_coin.csv"): shutil.copy(F / f, D)
import facts_fetch as X, fetch_mark as M
with ThreadPoolExecutor(10) as ex: list(ex.map(X.hour, [(c, "2020-10") for c in X.OURS]))
with ThreadPoolExecutor(5) as ex: list(ex.map(M.coin, M.COINS))
print(len(list((D / "fh").glob("*.pkl"))), len(list((D / "mark").glob("*.pkl"))), "coins")
