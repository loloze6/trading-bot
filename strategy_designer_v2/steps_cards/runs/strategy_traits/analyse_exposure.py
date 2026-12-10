"""Step (a)'s reading (runs/STRATEGY_TRAITS_RUN.md): stability of how often and how much, and their link to each
strategy's share of the portfolio's falls (per unit of its weight) on the other period, both ways."""
import json, warnings
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import spearmanr
warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
T = pd.read_csv(HERE / "exposure.csv", index_col=0)
v8 = json.load(open(HERE.parents[1] / "orchestration/combine/portfolios/v8/portfolio.json"))
w = {b["key"]: b["weight"] for b in v8["books"]}
wk = pd.Series({k: w.get(k, 0.1) for k in T.index})
for p in ("16_21", "22_26"):
    T[f"{p}|TARGET per unit of weight"] = T[f"{p}|TARGET: its share of the portfolio's 3 deepest falls"] / wk
    T[f"{p}|HOW OFTEN x HOW MUCH (expected loss on bad days)"] = (T[f"{p}|HOW OFTEN: days in a position %"] / 100
        * -T[f"{p}|HOW MUCH: mean of its worst 5% days held, per unit"])
names = [c.split("|", 1)[1] for c in T.columns if c.startswith("16_21|") and "TARGET" not in c]
def sp(a, b):
    ok = a.notna() & b.notna()
    r = spearmanr(a[ok], b[ok]); return round(r.correlation, 2), round(r.pvalue, 3), int(ok.sum())
rows = []
for n in names:
    a, b = T[f"16_21|{n}"], T[f"22_26|{n}"]
    st = sp(a, b); f1 = sp(a, T["22_26|TARGET per unit of weight"]); f2 = sp(b, T["16_21|TARGET per unit of weight"])
    rows.append({"measure": n, "n": st[2], "stability": st[0], "p": st[1], "16-21 -> share of 22-26 falls": f1[0], "p1": f1[1],
                 "22-26 -> share of 16-21 falls": f2[0], "p2": f2[1]})
pd.set_option("display.width", 250)
print(pd.DataFrame(rows).to_string(index=False))
print("TARGET stability (share of falls per unit of weight, 16-21 vs 22-26):", sp(T["16_21|TARGET per unit of weight"], T["22_26|TARGET per unit of weight"]))
o = T["16_21|HOW OFTEN: days in a position %"]; m = T["16_21|HOW MUCH: mean of its worst 5% days held, per unit"]
print("how often vs how much (16-21), rank corr:", sp(o, m))
