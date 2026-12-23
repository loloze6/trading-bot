"""Do the other markets' hours line up with Kraken's, and are their values sane? No signal, no result: moves of the SAME hour only.  VENV_PYTHON check_data.py"""
import wave1 as w, pandas as pd, numpy as np, os
px = w.fast.panel("1h"); C = px["close"]; r = C.pct_change(fill_method=None); T = {}
def lag(x, y): return " ".join(f"{k:+d}h {x.shift(k).corr(y):.2f}" for k in (-1, 0, 1))
b = w.load("binance"); d = w.load("deribit"); cb = w.load("coinbase")["close"]
for c in ("BTC", "ETH", "ADA", "CRV"): print(c, "binance spot / kraken:", lag(b["spot", "close"][c].pct_change(fill_method=None), r[c]), "| perp:", lag(b["perp", "close"][c].pct_change(fill_method=None), r[c]))
print("coinbase BTC:", lag(cb.BTC.pct_change(fill_method=None), r.BTC), "| deribit BTC:", lag(d["close"].BTC.pct_change(fill_method=None), r.BTC), "| its index:", lag(d["index"].BTC.pct_change(fill_method=None), r.BTC))
P = b["premium", "close"]; print("Binance premium, bps:\n", (1e4 * P).describe().T[["count", "mean", "std", "min", "50%", "max"]].round(1).to_string())
g = b["perp", "close"] / b["spot", "close"] - 1; print("its correlation with perp / spot, BTC ETH ADA CRV:", [round(P[c].corr(g[c]), 2) for c in ("BTC", "ETH", "ADA", "CRV")])
q = d["close"] / d["index"] - 1; print("Deribit premium, bps:\n", (1e4 * q).describe().T.round(1).to_string(), "\nwith Binance's, hourly:", round(q.BTC.corr(P.BTC), 2), "daily:", round(q.BTC.resample("D").mean().corr(P.BTC.resample("D").mean()), 2), "| funding hours missing", d["funding"].BTC["2019-05":].isna().sum(), "| funding a year % by year", (d["funding"].BTC.groupby(d["funding"].index.year).mean() * 876000).round(1).to_dict())
if os.path.exists("/root/premium_cache/upbit.pkl"): u = w.load("upbit"); print("upbit BTC:", lag(u["close"].BTC.pct_change(fill_method=None), r.BTC), "| missing", u["close"].isna().sum().to_dict(), "| won", u["won"].iloc[[0, -1]].to_dict())
if os.path.exists("/root/premium_cache/bitfinex.pkl"): u = w.load("bitfinex")["close"]; print("bitfinex BTC:", lag(u.BTC.pct_change(fill_method=None), r.BTC), "| lend2 a year %", (u.lend2.groupby(u.index.year).median() * 36500).round(1).to_dict(), "missing", u.isna().sum().to_dict())
