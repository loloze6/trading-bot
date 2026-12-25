"""Checker B, dig 20: the size of what could flatter the pair (coin held, perpetual sold, BTC and ETH), measured before the pair is computed. Observation, 2020 to 2026-08-31; nothing later used.   VENV_PYTHON -W ignore traps.py"""
import json; from pathlib import Path
import numpy as np, pandas as pd
R = Path("/home/user/trading-bot"); L = R / "trading-bot/local_data"; END = "2026-08-31 23:59"
def kr(c):
    d = pd.read_csv(L / f"krakenfutures_{c}USD_funding_1h.csv"); t = next(x for x in d if "time" in x.lower()); ts = pd.to_datetime(d[t], unit="ms") if np.issubdtype(d[t].dtype, np.number) else pd.to_datetime(d[t], utc=True, format="ISO8601").dt.tz_localize(None); r = "funding_rate"; return pd.Series(d[r].astype(float).to_numpy(), ts).sort_index()[:END]
def bi(c):
    d = pd.read_csv(R / f"live_preparation/funding/data/binance/{c}.csv.gz"); t = next(x for x in d if "time" in x.lower() or x == "day"); ts = pd.to_datetime(d[t], unit="ms") if np.issubdtype(d[t].dtype, np.number) else pd.to_datetime(d[t], utc=True, format="ISO8601").dt.tz_localize(None); r = next(x for x in d if "rate" in x.lower()); return pd.Series(d[r].astype(float).to_numpy(), ts).sort_index()[:END]
def api(c): d = json.load(open(f"/root/d/kf_PF_{'XBT' if c == 'BTC' else c}USD.json"))["rates"]; return pd.Series([x["relativeFundingRate"] for x in d], pd.to_datetime([x["timestamp"] for x in d]).tz_localize(None)).sort_index()[:END]
def mark(c): a = np.concatenate([np.load(f) for f in Path("/root/d/kh").glob(f"mark-{c}-*.npy")]); return pd.Series(a[:, 4], pd.to_datetime(a[:, 0].astype("int64"), unit="s")).groupby(level=0).last().sort_index()[:END]
def spot(c): a = [np.load(f) for f in Path("/root/d/1h_final").glob(f"{c}USDT-*.npz")]; t = np.concatenate([x["t"] for x in a]); v = np.concatenate([x["x"] for x in a]); return pd.Series(v[:, 3], pd.to_datetime(t, unit="ms")).groupby(level=0).last().sort_index()[:END]
yr = lambda s: s.groupby(s.index.year).sum()
if __name__ == "__main__":
  for c in ("BTC", "ETH"):
    k, b, a = kr(c), bi(c), api(c); h = -k.index.to_series().diff(-1).dt.total_seconds().div(3600); print("\n#", c, "Kraken file", k.index[0], k.index[-1], "rows", len(k), "hours between rows", h.value_counts().head(3).to_dict(), "| largest", h.max())
    right = pd.Series(k.to_numpy() * h.fillna(1).clip(1, 8).to_numpy(), k.index); both = lambda s: s[k.index[0]:]; T = pd.DataFrame({"Kraken, rate x its hours": yr(right), "Kraken, rows summed as they are": yr(k), "Binance, same days": yr(both(b)), "Binance, all": yr(b)}) * 100; print(T.round(2).to_string())
    m = pd.concat([right.resample("D").sum(), b.resample("D").sum()], axis=1).dropna(); print("days: link Kraken-Binance %.2f" % m.corr().iloc[0, 1], "| overlap file-API", len(k.index.intersection(a.index)))
    w = right.resample("W").sum(); print("weeks the seller pays, of 100, by year:", (100 * (w < 0).groupby(w.index.year).mean()).round(0).to_dict(), "| worst week %.3f%%" % (100 * w.min()))
    p, s = mark(c), spot(c); j = pd.concat([p, s], axis=1, keys=["perp", "spot"]).dropna(); g = 1e4 * (j.perp / j.spot - 1); q = g.groupby(g.index.year).agg(["mean", "min", "max"]); print("perpetual's mark (USD) over Binance spot (USDT), bps at the hour's close:\n", q.round(1).to_string()); print("widest hours:", {str(t): round(v) for t, v in g[g.abs().sort_values(ascending=False).index[:6]].items()})
    r = j.spot.pct_change() - j.perp.pct_change(); D = r.groupby(r.index.normalize()).sum(); print("a day of coin less perpetual, before funding: worst %.2f%% on %s; days under -0.5%%: %d" % (100 * D.min(), D.idxmin().date(), (D < -.005).sum()), "| worst inside a day %.2f%%" % (100 * r.cumsum().sub(r.cumsum().cummax()).groupby(r.index.normalize()).min().min()))
    # stamp: is the hour's rate the gap of the hour before it, or of its own hour?
    e = a.reindex(g.index); G = g.where(e.notna()); print("link of the API's hourly rate with the gap k hours after its stamp:", {n: round(float(e.corr(G.shift(-n))), 2) for n in (-4, -3, -2, -1, 0, 1, 2, 3)})
    print("largest rise of the coin in", {f"{n} d": round(100 * float((j.spot / j.spot.shift(24 * n) - 1).max())) for n in (1, 7, 30, 180, 365)}, "%")

