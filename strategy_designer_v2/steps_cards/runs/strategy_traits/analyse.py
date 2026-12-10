"""Step 1 (stability) and step 2 (link) on traits.csv (runs/STRATEGY_TRAITS_RUN.md)."""
import warnings
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import spearmanr
warnings.filterwarnings("ignore")
T = pd.read_csv(Path(__file__).resolve().parent / "traits.csv", index_col=0)
names = sorted({c.split("|", 1)[1] for c in T.columns if "|" in c and "EFFECT" not in c})
E1, E2 = T["16_21|EFFECT on the portfolio's Calmar"], T["22_26|EFFECT on the portfolio's Calmar"]
def sp(a, b):
    ok = a.notna() & b.notna()
    if ok.sum() < 20: return np.nan, np.nan, int(ok.sum())
    r = spearmanr(a[ok], b[ok]); return round(r.correlation, 2), round(r.pvalue, 3), int(ok.sum())
rows = []
for n in names:
    a, b = T[f"16_21|{n}"], T[f"22_26|{n}"]
    st = sp(a, b); f1 = sp(a, E2); f2 = sp(b, E1); s1 = sp(a, E1); s2 = sp(b, E2)
    rows.append({"measure": n, "n": st[2], "STABILITY rank corr 16-21 vs 22-26": st[0], "p": st[1],
                 "LINK 16-21 measure -> 22-26 effect": f1[0], "p1": f1[1],
                 "LINK 22-26 measure -> 16-21 effect": f2[0], "p2": f2[1],
                 "same period 16-21": s1[0], "same period 22-26": s2[0]})
R = pd.DataFrame(rows).sort_values("STABILITY rank corr 16-21 vs 22-26", ascending=False)
pd.set_option("display.width", 250)
print(R.to_string(index=False))
print("effect stability (the outcome itself, 16-21 vs 22-26):", sp(E1, E2))
R.to_csv(Path(__file__).resolve().parent / "analysis.csv", index=False)
