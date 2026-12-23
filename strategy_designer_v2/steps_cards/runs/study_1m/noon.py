"""Do the daily strategies also earn on days that close at noon UTC? They were found, and run, on days closing at 00:00 UTC.
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/noon.py build                      writes DIR/noon: the joined files, every time label 12 hours earlier
  PRICE_SERIES=joined STUDY_CACHE=DIR unshare -m sh -c 'mount --bind DIR/noon ../../trading-bot/local_data/joined && VENV_PYTHON runs/study_1m/noon.py run 4'
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/noon.py read
RULES, written before any result (2026-12-23):
- The replay's 60 daily strategies, plans unchanged, the windows they were held in (2022 to 2026-08), the replay's own weights, joined prices.
  One other hour only, 12:00, the farthest from 00:00: no hour is searched, none is chosen.
- Reads: (a) the noon book's Sharpe: at least 60 % of the midnight book's: the strategies do not hang on one hour; under 30 %: they do, and
  the honest figure must be cut; (b) half the money on each clock: worth proposing if its Sharpe is at least 0.1 above midnight's.
- Compared on sums of 7 days (the two clocks' days are 12 hours apart). Paid costs, funding, no netting between the clocks.
- Expected: noon 70 to 100 % of midnight; the half and half +0.05 to +0.15.
Why this can't leak: a bar labelled D covers D 12:00 to D+1 12:00 while the engine believes it ends D+1 00:00; so every outside feed (funding,
macro, open interest) is read 12 hours late, never early. Weekday rules see their weekday half a day late."""
import json, os, sys, time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); CACHE = Path(os.environ["STUDY_CACHE"]); SRC = HERE.parents[3] / "trading-bot/local_data/joined"
def shift(f):
    d = pd.read_csv(f, dtype=str); H = pd.Timedelta(hours=12)
    for c, fm in (("timestamp", "%Y-%m-%d %H:%M:%S"), ("close_time", None)):
        t = pd.to_datetime(d[c], format="ISO8601") - H; d[c] = t.dt.strftime(fm) if fm else t.dt.strftime("%Y-%m-%d %H:%M:%S.%f").str[:-3]
    d.to_csv(CACHE / "noon" / f.name, index=False)
    if not f.name.endswith("_1h.csv"): return
    x = d.copy(); x["day"] = x.timestamp.str[:10]; n = ["volume", "quote_asset_volume", "number_of_trades"]; x[n] = x[n].astype(float)
    for c in ("open", "high", "low", "close"): x[c] = x[c].astype(float)
    g = x.groupby("day"); y = g.agg(open=("open", "first"), high=("high", "max"), low=("low", "min"), close=("close", "last"), volume=("volume", "sum"), quote_asset_volume=("quote_asset_volume", "sum"), number_of_trades=("number_of_trades", "sum")).reset_index()
    y["timestamp"] = y.day; y["close_time"] = y.day + " 23:59:59.999"; y["number_of_trades"] = y.number_of_trades.astype(int); y["ignore"] = 0
    y.reindex(columns=d.columns).to_csv(CACHE / "noon" / f.name.replace("_1h", "_1d"), index=False)
if __name__ == "__main__" and sys.argv[1] == "build":
    (CACHE / "noon").mkdir(exist_ok=True); (CACHE / "noon/coverage.yaml").write_bytes((SRC / "coverage.yaml").read_bytes())
    fs = [f for f in sorted(SRC.glob("*.csv")) if not f.name.endswith("_1d.csv")]
    with ProcessPoolExecutor(3) as ex: list(ex.map(shift, fs))
    print(len(list((CACHE / "noon").glob("*.csv"))), "files")
if __name__ == "__main__" and sys.argv[1] == "run":
    import joined_replay as jo
    assert jo.cn.PRICE_SERIES == "joined" and (SRC / "kraken_BTCUSD_1d.csv").read_bytes() == (CACHE / "noon/kraken_BTCUSD_1d.csv").read_bytes(), "the noon files are not mounted"
    jo.OUT = HERE / "noon"; jo.RAW = CACHE / "raw_noon"; todo = [j for j in jo.jobs() if j[2]["bar"] == "1d" and not (jo.OUT / f"{jo.name(j[0])}.csv.gz").exists()]; t0 = time.time()
    with ThreadPoolExecutor(int(sys.argv[2])) as ex:
        for i, (j, res) in enumerate(zip(todo, ex.map(jo._safe, todo)), 1): print(i, len(todo), j[0][:50], len(j[1]), "windows;", res, f"{(time.time()-t0)/60:.0f} min", flush=True)
