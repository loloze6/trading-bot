"""Iteration 26: session 1's caution at the coin level. 14 of v8's 15 books come from runs on the 6 fixed coins (BTC,
ETH, LTC, XMR, XRP, ZEC; data_use.md section 6: before the data-use draw, folds 2018-2025): their strategies were
selected (steps 5 and 6) on those coins' 2018-2025 records. Does v8 earn more on its selection coins than on the other
tested coins, and does the BTC-ETH lean survive once that is taken into account?

(1) Per coin, v8's Sharpe after costs, 2022-2025 (inside the selection folds) and 2026-01 to 2026-08 (after them):
    selection coins (BTC, ETH, LTC, XRP; ZEC, XMR as data) against the other 15 tested coins; luck: label permutation.
(2) Inside the selection coins: BTC and ETH against LTC and XRP (and ZEC, XMR).
Coins read: the tested 19 and ZEC, XMR (data only). Years: 2022-01 to 2026-08.
Why this cannot leak: a description of finished records; chooses nothing.
"""
import json
import numpy as np
import pandas as pd
import cslib as lib

T = lib.load()
N = T["net"]
SEL = ["BTC", "ETH", "LTC", "XRP"]
OTHER = [c for c in lib.POOL_TESTED if c not in SEL]
sh = lambda s: float(s.mean() / s.std() * np.sqrt(365)) if len(s) > 60 and s.std() > 0 else np.nan
rng = np.random.default_rng(26)
out = {}
for span, a, b in (("2022-2025", "2022-01-01", "2026-01-01"), ("2026-01 to 08", "2026-01-01", "2026-09-01"), ("2022-2026-08", "2022-01-01", "2026-09-01")):
    X = N[(N.index >= a) & (N.index < b)]
    S = pd.Series({c: sh(X[c].dropna()) for c in lib.POOL_TESTED + lib.DATA_ONLY})
    gap = S[SEL].mean() - S[OTHER].mean()
    pool = lib.POOL_TESTED
    null = []
    for _ in range(5000):
        p = rng.permutation(pool)
        null.append(S[p[:4]].mean() - S[p[4:]].mean())
    out[span] = {"selection 4 mean": round(S[SEL].mean(), 3), "other 15 mean": round(S[OTHER].mean(), 3), "gap": round(gap, 3),
                 "luck": round(float((np.array(null) >= gap).mean()), 4),
                 "BTC, ETH": round(S[["BTC", "ETH"]].mean(), 3), "LTC, XRP": round(S[["LTC", "XRP"]].mean(), 3),
                 "ZEC, XMR (data)": round(S[lib.DATA_ONLY].mean(), 3), "per_coin": S.round(2).to_dict()}
    print(span, {k: v for k, v in out[span].items() if k != "per_coin"})
(lib.HERE / "iter26_selection_coins.json").write_text(json.dumps(out, indent=1))
