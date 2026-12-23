"""The ONE final candidate of direction 2: trees, 4 hours, set A, 25 research coins, exactly walk.py's (its header holds every setting and the trading rule). Nothing is chosen here.
  VENV_PYTHON final.py dry     the same code on the years to 2021: must give results/trees_4h_real.json's "kraken" figures (this proves the script; it reads nothing after 2021)
  VENV_PYTHON final.py read    ONCE, only after the study session's yes: 2022-01-01 to 2026-08-31 -> fast/final_reads/learning_trees_4h.json, fast/results/learning_trees_4h_final.json
Signals from Binance spot's hours (as to 2021; a coin Binance no longer lists has no signal, so no position); a new model every 3 months goes on, taught on all the hours before it.
Judged on fast.panel's prices: from 2022-03 those of Kraken Futures, which the bot trades.
and, in the SAME run, on Binance's closes, the source it was chosen on (rule 16) -> results/learning_trees_4h_binance_final.json.
WRITTEN BEFORE (rule 16): it holds only if BOTH give a Sharpe after costs of at least 0.5 and BOTH still earn (Sharpe above 0) one hour late. To 2021: Kraken 3.03, late 2.80; Binance 3.82, late 2.91.
Not before the checker has rebuilt it to 2021 and the study session has said yes.
EXPECTED: much less than to 2021 (more bots, tighter markets): Sharpe 0.5 to 1.5, weaker in 2025 and 2026. Under 0.5: the bet has died or never was, and direction 2 steps back.
Why this can't leak: walk.py's reasons; the positions are made before the judged prices are opened; days after 2026-08-31 are not asked for."""
import os, sys
from concurrent.futures import ThreadPoolExecutor
from multiprocessing import get_context
import pandas as pd
import signals as S, walk as W, fast
NAME = "learning_trees_4h"; LAST = pd.Timestamp("2026-08-31 23:00")
def fetch():
    import io, zipfile, fetch_hours as F
    out = S.CACHE / "hours_final"; out.mkdir(exist_ok=True)
    def month(k):
        z = zipfile.ZipFile(io.BytesIO(F.fb.get(f"https://data.binance.vision/{k}"))); d = pd.read_csv(z.open(z.namelist()[0]), header=None); d = d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float); ms = d[0].where(d[0] < 1e14, d[0] // 1000)
        return pd.DataFrame({"open": d[1], "high": d[2], "low": d[3], "close": d[4], "value": d[7], "trades": d[8], "taker": d[10]}).set_axis(pd.to_datetime(ms.astype("int64"), unit="ms").dt.floor("h"))
    with ThreadPoolExecutor(24) as ex:
        for c in fast.COINS:
            assert c not in F.FINAL4; ks = [k for k in F.fb.ls(f"data/spot/monthly/klines/{c}USDT/1h/") if k.endswith(".zip") and "2022-01" <= k[-11:-4] <= "2026-08"]; old = S.CACHE / "hours" / f"{c}.pkl"; p = ([pd.read_pickle(old)] if old.exists() else []) + list(ex.map(month, ks))
            if p: d = pd.concat(p).sort_index(); d = d[~d.index.duplicated()][:LAST]; d.to_pickle(out / f"{c}.pkl"); print(c, d.index[0], d.index[-1], len(d), flush=True)
def part(q): s, w, *_ = W.walk("trees", 4, X, base, base["close"], quarters=q); return s[q[0]:q[-1] - pd.Timedelta("1h")], w[q[0]:q[-1] - pd.Timedelta("1h")]
if __name__ == "__main__":
    dry = {"dry": True, "read": False}[sys.argv[1]]
    if not dry: fetch()
    X, base = S.build(fast.COINS) if dry else S.build(fast.COINS, LAST, S.load(fast.COINS, LAST, "hours_final")); Q = W.Q if dry else pd.date_range("2022-01-01", "2026-10-01", freq="QS")
    with get_context("fork").Pool(4) as pool: got = pool.map(part, [Q[i:i + 2] for i in range(len(Q) - 1)], chunksize=1)
    size, way = (pd.concat([g[j] for g in got]).reindex(base["close"].index) for j in (0, 1)); pos = W.rule((size * way * base["s"] * 2).where(base["age"] >= 2160))
    px = fast.panel("1h", final=None if dry else NAME)
    pb = {"close": base["close"].where(base["age"] >= 2160)["2018-04-01":], "bar": "1h", "from": px["from"], "read": px["read"]}
    if dry: px["close"] = px["close"]["2018-04-01":]
    for p, n in ((px, NAME), (pb, NAME + "_binance")): fast.judge(pos, p, n, save=not dry)
    if dry:
        for p, n in ((px, "trees_4h"), (pb, "trees_4h_binance")): h, r, g, c, f, t, n_ = fast.run(pos, p); (g - c - f).sum(axis=1).div(n_).fillna(0).resample("D").sum()["2018-04-01":].rename("after_costs").to_csv(W.RES / f"{n}_daily_to_2021.csv.gz", float_format="%.6g")
