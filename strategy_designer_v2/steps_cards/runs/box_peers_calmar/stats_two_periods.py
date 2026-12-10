import pandas as pd, numpy as np, warnings
from scipy.stats import spearmanr, mannwhitneyu
warnings.filterwarnings("ignore")
D = str(__import__("pathlib").Path(__file__).parent) + "/"
M = pd.read_csv(D + "two_periods_measures.csv", index_col=0)
y = M["Calmar effect 2022-26"]; h = M["hurts"]
print("candidates", len(M), "| hurt", int(h.sum()), "| held among them", int(M.held.sum()))
rows = []
for c in M.columns:
    if c in ("held", "bar", "Calmar effect 2022-26", "hurts"): continue
    v = M[c]; ok = v.notna()
    if ok.sum() < 20: continue
    rho, p = spearmanr(v[ok], y[ok])
    a, b = v[ok & h], v[ok & ~h]
    auc = mannwhitneyu(a, b).statistic / (len(a) * len(b)) if len(a) and len(b) else np.nan
    rows.append({"measure (2016-21)": c, "n": int(ok.sum()), "rank corr with Calmar effect": round(rho, 2), "p": round(p, 3),
                 "AUC hurts (0.5 = chance)": round(auc, 2), "median if hurts": round(a.median(), 2), "median if not": round(b.median(), 2)})
R = pd.DataFrame(rows).sort_values("p")
print(R.to_string(index=False))
print(M.groupby("bar").hurts.agg(["sum", "count"]))
