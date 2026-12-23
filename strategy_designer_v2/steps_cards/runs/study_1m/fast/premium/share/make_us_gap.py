"""Makes share/us_gap_1h.csv.gz: how dear bitcoin and ether are on Coinbase against five references at once (one value for the market, hourly, to 2021-12-31).
  VENV_PYTHON share/make_us_gap.py   (after ../fetch.py)
Unit: z (0 = usual for the last 30 days, 2 = the level `us_buyers` buys at). A row is stamped at its hour's START and known at the hour's END: use it with fast.py as any
hour's close. Why this can't leak: closed hours only, the 30-day average ends at that hour; Coinbase's candle is served 5 minutes late (its trades at once)."""
import sys; from pathlib import Path; H = Path(__file__).resolve().parent; sys.path.insert(0, str(H.parent)); import wave1 as w, wave2 as w2, pandas as pd
b, cb, bf, d, K, ix = w.load("binance"), w.load("coinbase")["close"].reindex(w2.ix), w.load("bitfinex")["close"], w.load("deribit"), w2.K, w2.ix; gap = lambda a, k: w.z((a / k.reindex(ix) - 1).rolling(4).mean())
A = w.z(pd.concat([gap(cb.BTC, K.BTC), gap(cb.BTC, bf.BTC), gap(cb.BTC, b["spot", "close"].BTC), gap(cb.BTC, d["index"].BTC), gap(cb.ETH, K.ETH)], axis=1).mean(axis=1))
x = w2.build()["avg24 long"].BTC; assert ((w.extreme(A, 24).clip(lower=0) - x).where(w2.C.BTC.notna()).abs().max()) == 0; A = A.dropna(); A.rename("us_gap_z").rename_axis("hour").round(3).to_csv(H / "us_gap_1h.csv.gz"); print(len(A), A.index[0], A.index[-1])
