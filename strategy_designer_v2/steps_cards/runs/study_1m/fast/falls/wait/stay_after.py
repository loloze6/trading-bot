"""READ AFTER stay.py's verdict (2026-12-24, 12:28 Paris): does the difference between its two branches hang on a few moments? stay_moments.csv -> stay_after.json. No new rule. Why this can't leak: reads finished results only."""
import json
from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; X = pd.read_csv(H / "stay_moments.csv", header=[0, 1], index_col=0, parse_dates=True); out, S = {}, {}
past = lambda v: np.array([np.median(p) if len(p := v[:i][np.isfinite(v[:i])]) >= 10 else np.nan for i in range(len(v))])
for g in ("TIME", "FIVE"):
    x = X[g]; v = x.V.to_numpy(); st = v >= past(v); r = x.r12.to_numpy(); w = (x.index.year >= 2022) & np.isfinite(r); S[g] = st[w]; top = np.argsort(-np.where(w, np.abs(r), 0))[:5]
    def d(n): k = w.copy(); k[top[:n]] = False; return round(1e4 * (r[k & st].mean() - r[k & ~st].mean()))
    out[g] = {"branches' difference": d(0), "without the largest move": d(1), "without the 3 largest": d(3), "without the 5 largest": d(5), "middle moment: stay, leave": [round(1e4 * np.median(r[w & st])), round(1e4 * np.median(r[w & ~st]))], "up of 100: stay, leave": [round(100 * (r[w & st] > 0).mean()), round(100 * (r[w & ~st] > 0).mean())], "largest moves, bps, stay?": {str(x.index[i]): [round(1e4 * r[i]), bool(st[i])] for i in top}}
out["same branch in both groups, of 100"] = round(100 * float((S["TIME"] == S["FIVE"]).mean())); (H / "stay_after.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1))
