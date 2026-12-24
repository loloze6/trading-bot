"""What is the "open" of a Kraken Futures trade candle? Checked against the executions themselves (public history, no key), on days to 2024 only.  STUDY_CACHE=DIR VENV_PYTHON candle_open.py -> candle_open.json
Shown: minutes and hours with a volume whose open equals the close of the candle before; and on whole days, minute by minute, whether the candle's open, high, low and close come from that minute's own trades."""
import json, time, urllib.request, numpy as np, pandas as pd, measure as M; from concurrent.futures import ThreadPoolExecutor
R = {}
def ex(c, day):
    a = pd.Timestamp(day); s, z = int(a.timestamp() * 1000), int((a + pd.Timedelta("1D")).timestamp() * 1000); out, tok = [], None
    while True:
        u = f"https://futures.kraken.com/api/history/v3/market/PF_{'XBT' if c == 'BTC' else c}USD/executions?sort=asc&since={s}&before={z}&count=1000" + (f"&continuationToken={tok}" if tok else "")
        for i in range(5):
            try: d = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-client"}), timeout=40).read()); break
            except Exception: time.sleep(2 ** i)
        out += [(e["timestamp"], float(e["event"]["Execution"]["execution"]["price"]), float(e["event"]["Execution"]["execution"]["quantity"])) for e in d["elements"]]; tok = d.get("continuationToken")
        if not tok or not d["elements"]: break
    return pd.DataFrame(out, columns=["ms", "p", "q"]).sort_values("ms", kind="stable")
def day(j):
    c, d = j; e = ex(c, d); e["m"] = e.ms // 60000 - M.A; g = e.groupby("m").p; K = {k: M.grid(M.C / "lag_trade" / f"{c}.npz", k) for k in "ohlcv"}; m = np.array(sorted(set(e.m))); a = int(pd.Timestamp(d).timestamp()) // 60 - M.A; on = np.flatnonzero(np.nan_to_num(K["v"][a:a + 1440]) > 0) + a; f, l, hi, lo = (g.agg(x).reindex(m).to_numpy() for x in ("first", "last", "max", "min")); eq = lambda x, y: round(100 * float(np.mean(np.abs(x - y) < 1e-9 * np.abs(y))), 1)
    return f"{c} {d}", {"trades": len(e), "minutes with a trade: ours, candles": [len(m), len(on)], "open = the minute's first trade, of 100": eq(K["o"][m], f), "open = the close before": eq(K["o"][m], K["c"][m - 1]), "close = last trade": eq(K["c"][m], l), "low = lowest of its own trades": eq(K["l"][m], lo), "high = highest of its own trades": eq(K["h"][m], hi), "low = lowest with the old close": eq(K["l"][m], np.minimum(lo, K["c"][m - 1])), "open to first trade, size bps": round(1e4 * float(np.mean(np.abs(K["o"][m] / f - 1))), 1)}
if __name__ == "__main__":
    with ThreadPoolExecutor(6) as T:
        for k, v in T.map(day, [(c, d) for c in ("ADA", "GRT", "LTC") for d in ("2022-09-13", "2023-05-10", "2024-05-15")]): R[k] = v; print(k, v, flush=True)
    H = M.HERE.parents[5] / "trading-bot/local_data"; r = {}
    for c in M.__dict__.get("COINS", ["BTC", "ETH", "ADA", "LTC", "GRT", "ZEC", "AAVE"]): d = pd.read_csv(H / f"krakenfutures_{c}USD_price_1h.csv"); d = d[d.timestamp < "2025"]; q = (d.volume > 0) & (d.index > d.index[0]); r[c] = round(100 * float((d.open == d.close.shift())[q].mean()), 1)
    R["the repository's hourly files, hours with a volume where open = the close before, of 100"] = r; print(r); (M.HERE / "candle_open.json").write_text(json.dumps(R, indent=0) + "\n")
