"""Are Coin Metrics' free daily values rewritten after they are first published? (session D, night 2026-12-18;
record: runs/NIGHT_20261218_DATA_SOURCES_RUN.md.) Coin Metrics publishes no revision policy and its free tier has no
point-in-time series (catalog read); the night before marked its history "recomputed" from its documentation. This
measures the short-term part directly: the same values fetched twice, hours apart.

  VENV_PYTHON -I .../coinmetrics_revisions.py snap CACHE_DIR NAME     # fetch and keep a snapshot
  VENV_PYTHON -I .../coinmetrics_revisions.py compare CACHE_DIR A B   # compare two snapshots

https://community-api.coinmetrics.io/v4/timeseries/asset-metrics (no key), daily, the last 45 days, assets BTC, ETH,
LTC, USDT (non-final coins only), metrics: active addresses, transactions, MVRV, supply, exchange inflow, reported
spot volume. Compare: per metric, how many (asset, day) values changed, by how much, and on which days (how old a
value was when it changed).
Why this cannot leak: it compares two fetches after the fact; no decision reads it.
Writes coinmetrics_revisions.json beside this script (compare).
"""
import json, sys, urllib.request
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
METRICS = "AdrActCnt,TxCnt,CapMVRVCur,SplyCur,FlowInExNtv,volume_reported_spot_usd_1d"
ASSETS = "btc,eth,ltc,usdt"


def snap(cache, name):
    start = (pd.Timestamp.utcnow().normalize() - pd.Timedelta(days=45)).strftime("%Y-%m-%d")
    u = (f"https://community-api.coinmetrics.io/v4/timeseries/asset-metrics?assets={ASSETS}&metrics={METRICS}"
         f"&frequency=1d&start_time={start}&page_size=10000&ignore_unsupported_errors=true")
    rows = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read())["data"]
    (cache / f"cm_{name}.json").write_text(json.dumps({"fetched": pd.Timestamp.utcnow().isoformat(), "rows": rows}))
    print(name, len(rows), "rows; last day", max(r["time"] for r in rows)[:10])


def frame(cache, name):
    d = json.loads((cache / f"cm_{name}.json").read_text())
    df = pd.DataFrame(d["rows"]).set_index(["asset", "time"])
    return d["fetched"], df.apply(pd.to_numeric, errors="coerce")


def compare(cache, a, b):
    ta, A = frame(cache, a)
    tb, B = frame(cache, b)
    out = {"first_fetch": ta, "second_fetch": tb, "metrics": {}}
    common = A.index.intersection(B.index)
    for m in [c for c in A.columns if c in B.columns]:
        x, y = A.loc[common, m], B.loc[common, m]
        both = x.notna() & y.notna()
        ch = both & ((x - y).abs() > 1e-9 * y.abs().clip(lower=1))
        new = x.isna() & y.notna()
        out["metrics"][m] = {"values_compared": int(both.sum()), "changed": int(ch.sum()),
                             "changed_days": sorted({t[:10] for _, t in x[ch].index}),
                             "largest_relative_change": float(((x - y).abs() / y.abs())[ch].max()) if ch.any() else 0.0,
                             "filled_in_later": int(new.sum())}
    (HERE / "coinmetrics_revisions.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    cache = Path(sys.argv[2]); cache.mkdir(parents=True, exist_ok=True)
    snap(cache, sys.argv[3]) if sys.argv[1] == "snap" else compare(cache, sys.argv[3], sys.argv[4])
