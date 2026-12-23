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
if __name__ == "__main__" and sys.argv[1] == "read":
    import gzip, traded as T, joined_replay as jo, capacity as cp
    jr, STEPS = T.jr, T.STEPS; J = {x: (ws, r) for x, ws, r in jo.jobs()}; day1 = [x for x in J if J[x][1]["bar"] == "1d"]
    D = {x: pd.read_csv(HERE / "noon" / f"{jo.name(x)}.csv.gz", parse_dates=["day"]).set_index(["day", "coin"])[["ret", "prev_pos", "turn"]] for x in day1}
    held = json.load(gzip.open(STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]; alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r))
    W = json.loads((STEPS / "04_backtest/windows/research_2016.json").read_text()); jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])}); l = []
    for k, hs in held.items():
        if int(k) < 18: continue
        w = jr.weights(hs, None, "erc", frozenset(range(1, int(k) + 1)), alls); a, z = W[int(k)]["test"]["start"], W[int(k)]["test"]["end"]
        l += [(D[h][(D[h].index.get_level_values(0) >= a) & (D[h].index.get_level_values(0) <= z)].fillna(0) * v).reset_index() for h, v in w.items() if h in D]
    n = pd.concat(l); n.columns = ["day", "coin", "r", "p", "t"]; n["bar"] = "1d"; n = n.set_index(["day", "coin", "bar"]); P = T.parts()["joined"]; b = P.index.get_level_values("bar")
    mid, no, rest = T.priced(P[b == "1d"], T.COST), T.priced(n, T.COST), T.priced(P[b != "1d"], T.COST); X = pd.concat({"midnight": mid, "noon": no, "rest": rest}, axis=1); print("days", len(X), "missing", X.isna().sum().to_dict()); X = X.dropna(subset=["midnight", "noon"]).fillna(0)
    X["half and half"] = (X.midnight + X.noon) / 2; X["whole book, midnight"] = X.midnight + X.rest; X["whole book, half and half"] = X["half and half"] + X.rest
    wk = X.resample("7D").sum(); sh = lambda z: round(float(z.mean() / z.std() * (365 / 7) ** .5), 2); out = {"correlation of the 7-day sums": round(float(wk.midnight.corr(wk.noon)), 2), "days": len(X)}
    for c in X.columns.drop("rest"):
        s = cp.at20(lambda m: X[c] * m); e = X[c] * s; out[c] = {"sharpe, 7-day sums": sh(wk[c]), "yearly at a 20 % fall": cp.show(e)["yearly"], "size": round(s, 2), "sharpe by year": {int(y): sh(v) for y, v in wk[c].groupby(wk.index.year)}, "sharpe from 2025": sh(wk[c]["2025":])}
    g = np.random.default_rng(1); i = g.integers(0, len(wk), (5000, len(wk))); f = lambda c: (lambda v: v.mean(1) / v.std(1) * (365 / 7) ** .5)(wk[c].to_numpy()[i])
    d = f("half and half") - f("midnight"); out["half and half minus midnight, 1 draw in 10 below / above"] = [round(float(np.quantile(d, q)), 2) for q in (.1, .9)]; r = f("noon") - f("midnight"); out["noon minus midnight, 1 in 10 below / above"] = [round(float(np.quantile(r, q)), 2) for q in (.1, .9)]
    print(json.dumps(out, indent=1)); (HERE / "noon.json").write_text(json.dumps(out, indent=1) + "\n")
