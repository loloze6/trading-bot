"""The ONE read of 2022-01-01 to 2026-08-31 for the direction's final candidate, panic_worst15 (minutes.py `worst`, unchanged). NOT RUN before the study session answers yes.
  STUDY_CACHE=/root/crowd_data VENV_PYTHON -W ignore runs/study_1m/fast/crowd/final.py dry                     the same code on 2021 only, which was already read: must equal minutes.py
  STUDY_CACHE=/root/crowd_data VENV_PYTHON -W ignore runs/study_1m/fast/crowd/final.py read --study-said-yes   once; refuses a second time (final_reads/crowd_panic_worst15.json, as fast.panel's)
Why its own script: fast.panel has no 15-minute prices (it would build them from hours) and fast.panel_from stops at 2021. The judge is fast.judge, unchanged.
Written before the read (2026-12-24). Prices: Binance spot's 15-minute closes, the source it was chosen on, the 25 research coins as they are listed. IT HOLDS if Sharpe after costs (9.5 bps, funding)
is at least 0.5 AND it still earns one bar (15 minutes) late. Shown beside, not judged: 12, 15 and 20 bps. Only if it holds: the same rule on Kraken Futures' own 15-minute candles from 2022-03, asked
there: Sharpe at least 0.5 too, since that is where the bot would be paid.
Expected: lower than to 2021 (1.69; it is the best of 23 tries). A true Sharpe of 0.8 passes about 3 times in 4. Its weak point is the cost: gone at 20 bps to 2021.
Why this can't leak: the rule is frozen in minutes.py; days before 2022 only warm it up; nothing after 2026-08-31 is fetched or kept."""
import io, json, os, sys, time, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
import crowd as K, minutes as M, fetch_binance_daily as B; fast = K.fast; CACHE = Path(os.environ["STUDY_CACHE"]); NAME = "crowd_panic_worst15"
def month(k):
    z = zipfile.ZipFile(io.BytesIO(B.get(f"https://data.binance.vision/{k}"))); d = pd.read_csv(z.open(z.namelist()[0]), header=None); d = d[pd.to_numeric(d[0], errors="coerce").notna()]; t = d[0].astype("int64"); t = t.where(t < 10 ** 14, t // 1000)
    return pd.DataFrame({"t": pd.to_datetime(t, unit="ms").dt.floor("15min"), "coin": k.split("/")[4][:-4], "close": d[4].astype(float)})
def show(px):
    pos = M.worst(px, 4); j = fast.judge(pos, px, NAME, save=False, verbose=False); h, r, g, c, f, t, n = fast.run(pos, px); D = lambda x: x.sum(axis=1).div(n).fillna(0).resample("D").sum(); d = D(g) - D(f); u = D(t)
    j["at other costs"] = {b: fast.sh(d - u * b / 1e4) for b in (12, 15, 20)}; return j
if __name__ == "__main__":
    old = pd.read_pickle(CACHE / "quarters.pkl")["close"].reindex(columns=fast.COINS).dropna(axis=1, how="all")
    if sys.argv[1] == "dry":
        px = fast.panel_from(old, "15min"); px["from"] = "2021-01-01"; j = show(px); was = json.loads((K.HERE / "minutes.json").read_text())["panic_worst15"]["as decided"]["sharpe by year"]["2021"]
        print(json.dumps(j, indent=1)); print("2021 here", j["as decided"]["sharpe by year"], "in minutes.py", was)
    elif sys.argv[1:] == ["read", "--study-said-yes"]:
        f = fast.HERE / "final_reads" / f"{NAME}.json"; f.parent.mkdir(exist_ok=True); assert not f.exists(), f"already read ({f})"
        f.write_text(json.dumps({"name": NAME, "bar": "15min", "read_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}) + "\n")
        with ThreadPoolExecutor(16) as ex:
            keys = [k for ks in ex.map(lambda c: B.ls(f"data/spot/monthly/klines/{c}USDT/15m/"), fast.COINS) for k in ks if k.endswith(".zip") and "2022-01" <= k[-11:-4] <= "2026-08"]; new = pd.concat(ex.map(month, keys))
        new = new.drop_duplicates(["t", "coin"], keep="last").pivot(index="t", columns="coin", values="close"); C = pd.concat([old, new]).sort_index().reindex(columns=fast.COINS)[:fast.END + " 23:59"].asfreq("15min")
        j = show({"close": C, "bar": "15min", "from": fast.FIRST}); print(json.dumps(j, indent=1)); (K.HERE / "final.json").write_text(json.dumps(j, indent=1) + "\n")
