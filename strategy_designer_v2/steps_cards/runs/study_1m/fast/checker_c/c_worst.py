"""The worst lots of the wide test, and the t of 'others' with and without the lots where the coin was exchanged for a new one (a jump no market made)."""
import pickle, numpy as np, pandas as pd
from c_wide import *
R = pickle.load(open(D + "wide.pkl", "rb")); T = pd.concat([x[4][("tick", 0)] for x in R if ("tick", 0) in x[4]]); T["when"] = pd.to_datetime(T.te * 60, unit="s"); print(T.sort_values("net").head(14)[["pair", "when", "E", "X", "net", "target", "last"]].to_string())
for p, w in T.sort_values("net").head(3)[["pair", "te"]].to_numpy(): g = grid(p); i = int(w - g["t0"]); print(p, "closes around:", g["c"][[i - 60, i - 1, i, i + 1, i + 30, i + 120, i + 300]], "minutes with no candle in the next 300:", int((~np.isfinite(g["h"][i:i + 300])).sum()))
V = np.array([r[1] for r in R]); L = np.array([r[2] for r in R]); F20 = np.array([r[0][:-4] in FIRST for r in R]); ok = L & (V >= 30e6) & ~F20[:, None]
for tag, den in (("over the coins allowed", ok), ("over all listed 90 days", L & ~F20[:, None])):
    for cut in (False, True):
        for r in Q:
            N = np.maximum(den.sum(0), 1); y = np.zeros(ND); n = 0
            for j, x in enumerate(R):
                t = x[4].get((r, 0))
                if t is None: continue
                t = t[ok[j, t.day]]; t = t[t.net > -.9] if cut else t; n += len(t)
                w = 1 / 4 / N[t.day]; two = (t.tx // 1440 - D0 > t.day).to_numpy(); np.add.at(y, t.day, w * np.where(two, t.mid, t.net)); np.add.at(y, np.minimum(t.tx // 1440 - D0, ND - 1)[two], (w * (t.net - t.mid))[two])
            s = pd.Series(y)[np.argmax(ok.any(0)):]; print(f"{tag:26s} {'without the swaps' if cut else 'all lots         '} {r:6s} t {tt(s):.2f} Sharpe {sh(s):.2f} lots {n}; worst day {100*s.min():.1f} %")
