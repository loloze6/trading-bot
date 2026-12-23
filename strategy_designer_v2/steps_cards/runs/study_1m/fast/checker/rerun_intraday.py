"""The sixteen 4h and 1h strategies of finding 11 rerun by the engine (joined_replay.one, unchanged) to have their positions bar by bar, which joined/ does not keep.
  PRICE_SERIES=joined STUDY_CACHE=DIR VENV_PYTHON rerun_intraday.py    -> DIR/bars/<name>.pkl; each must give back its joined/ file. Resumable.
Why this can't leak: finished plans on past windows, to 2026-08-31, already read for this figure."""
import shutil, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[2])); import joined_replay as jo
B = jo.RAW.parent / "bars"; B.mkdir(exist_ok=True)
def go(j):
    n = jo.name(j[0]); f = B / f"{n}.pkl"
    if f.exists(): return n, "there"
    d, sec, bad = jo.one(j, out="x"); x = pd.read_csv(jo.RAW / n / "chart_bars.csv.gz", usecols=["coin", "window", "timestamp", "close", "position", "value"]); ref = pd.read_csv(jo.OUT / f"{n}.csv.gz", parse_dates=["day"]); m = d.merge(ref, on=["day", "coin"]); gap = float((m.ret_x - m.ret_y).abs().max())
    x.to_pickle(f); shutil.rmtree(jo.RAW / n); return n, j[2]["bar"], len(d) == len(ref) == len(m), gap, round(sec), bad
if __name__ == "__main__":
    J = [j for j in jo.jobs() if j[2]["bar"] != "1d"]; t = time.time()
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(go, J): print(*r, round(time.time() - t), flush=True)
