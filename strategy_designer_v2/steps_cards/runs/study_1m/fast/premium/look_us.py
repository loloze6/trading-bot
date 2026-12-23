"""Is wave 1's best line real? `us`, 24 h, with the gap (US buyers lead): t 2.97 after costs, 2.68 one hour late, bar 3.3 NOT reached.  VENV_PYTHON look_us.py -> look_us.json
Written before the run (2026-12-24). It is a look at a result already seen, on the same days: it can break the idea, not prove it. The rule is kept exactly (|z| over 2,
24 h, every coin); only what the gap is measured on changes. 6 more variants (50 with wave 1's 44, bar still 3.3):
  bitfinex, binance, deribit   Coinbase BTC against Bitfinex's BTC, Binance's (in USDT), Deribit's index, in place of Kraken's
  eth                          Coinbase ETH against Kraken ETH
  both                         the average of the z of BTC and ETH, z again
  own                          each coin's own Coinbase gap to Kraken, on that coin alone
IT IS REAL IF: at least 4 of the 6 have t over 1.5 with the gap; the rule keeps over 70 % of its gain a dollar traded on Binance's prices; the gain grows with z;
no single month holds over a third of it. BROKEN IF: only Kraken's gap gives it, or only Kraken's prices do.
Beside it `forced` 4 h (t 1.8, one hour late 0.1) on Binance's prices: a bounce of Kraken's thin trades, or of the market?
Why this can't leak: as wave1.py."""
import json, numpy as np, pandas as pd, wave1 as w
fast = w.fast; px = fast.panel("1h"); C = px["close"]; ix, co = C.index, C.columns; S = w.signals(px); b, cb, bf, d = w.load("binance"), w.load("coinbase")["close"].reindex(ix), w.load("bitfinex")["close"], w.load("deribit")
every = lambda s: pd.DataFrame(np.repeat(s.reindex(ix).to_numpy()[:, None], len(co), 1), ix, co).where(C.notna())
gap = lambda a, k: w.z((a / k.reindex(ix) - 1).rolling(4).mean()); K = C.ffill()
V = {"us bitfinex": ("x", every(gap(cb.BTC, bf.BTC)), 1), "us binance": ("x", every(gap(cb.BTC, b["spot", "close"].BTC)), 1), "us deribit": ("x", every(gap(cb.BTC, d["index"].BTC)), 1), "us eth": ("x", every(gap(cb.ETH, K.ETH)), 1),
     "us both": ("x", every(w.z((gap(cb.BTC, K.BTC) + gap(cb.ETH, K.ETH)) / 2)), 1), "us own": ("x", pd.DataFrame({c: gap(cb[c], K[c]) for c in co if c in cb}).reindex(columns=co), 1)}
w.PX = px; R = dict(map(w.one, [(f"{n} 24h with *", k, x, 24, 1) for n, (k, x, _) in V.items()])); w.table(R)
B = fast.panel_from(b["spot", "close"].reindex(columns=[c for c in co if c in b["spot", "close"]]), "1h"); B["close"] = B["close"].where(C[B["close"].columns].reindex(B["close"].index).notna())
print("\nOn Binance's spot prices, then on Kraken's over the same days and coins"); K2 = fast.panel_from(C[B["close"].columns]["2017-08-17":].where(B["close"].notna()), "1h")
for n, H, s in (("us", 24, 1), ("forced", 4, -1)):
    for v, p in (("binance", B), ("kraken", K2)): w.PX = p; k, o = w.one((f"{n} {H}h on {v}", "x", S[n][1], H, s)); R[k] = o; w.table({k: o})
z = S["us"][1].BTC; m = K.pct_change(fill_method=None).where(C.notna()).mean(axis=1).fillna(0); L = np.log1p(m).cumsum(); print("\nAverage coin's move AFTER the hour, bps, by z of the US gap (hours; next 4 h, 24 h, 72 h; 24 h starting 24 h later)")
T = pd.DataFrame({"4h": L.shift(-5) - L.shift(-1), "24h": L.shift(-25) - L.shift(-1), "72h": L.shift(-73) - L.shift(-1), "24h later": L.shift(-49) - L.shift(-25), "24h before": L - L.shift(24)}) * 1e4
q = pd.cut(z, [-99, -3, -2, -1, 0, 1, 2, 3, 99]); t = T.groupby(q, observed=True).mean().round(0); t.insert(0, "hours", z.groupby(q, observed=True).size()); print(t.to_string()); R["by z"] = json.loads(t.set_index(t.index.astype(str)).to_json(orient="index"))
h, r, g, c, f, tr, n = fast.run(w.extreme(S["us"][1], 24), px); d1 = ((g - c - f).sum(axis=1) / n).fillna(0); mo = d1.resample("ME").sum().sort_values(ascending=False); print("\nGain, % of the account: total", round(100 * d1.sum(), 1), "| best months", {f"{k:%Y-%m}": round(100 * v, 1) for k, v in mo.head(6).items()}, "| worst", {f"{k:%Y-%m}": round(100 * v, 1) for k, v in mo.tail(4).items()})
sg = np.sign(h.sum(axis=1)); print("share of hours long, short:", round(float((sg > 0).mean()), 3), round(float((sg < 0).mean()), 3), "| gain long, short, %:", round(100 * d1[sg > 0].sum(), 1), round(100 * d1[sg < 0].sum(), 1), "| hold every coin the same hours long:", round(1e4 * m[sg > 0].mean(), 2), "bps an hour, short", round(1e4 * m[sg < 0].mean(), 2), "all", round(1e4 * m.mean(), 2))
R["months"] = {f"{k:%Y-%m}": round(100 * v, 1) for k, v in mo.items()}; (w.HERE / "look_us.json").write_text(json.dumps(R, indent=0) + "\n")
