"""Window by window at equal risk: each variant's daily returns times its scale for a 20 % worst fall (update.at_fall),
chained per window; how many of the 32 windows each variant beats v7 in, and its mean in falling / other windows.
Reads results.json and windows.csv (variants.py); writes equal_risk.csv. Finished records only."""
import json, sys
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent; STEPS = HERE.parents[3]
for p in ("orchestration/combine/helper", "orchestration/portfolio_analysis/helper"):
    sys.path.insert(0, str(STEPS / p))
import update as up, combine as cb, analyse_portfolio as A
from scipy.stats import binom
books = json.loads((cb.REG / "books.json").read_text()); rows = {r["key"]: r for r in books}
R = json.loads((HERE / "results.json").read_text())["variants"]
W = pd.read_csv(HERE / "windows.csv"); fall = W[W.variant == "v7"].set_index("window").holding_return < -0.10
out = {}
for n, r in R.items():
    d, _ = cb.portfolio(r["weights"], rows, up.COMMON)
    wday = pd.concat([A.book_coin_days(rows[k])[["day", "w"]] for k in r["weights"]]).drop_duplicates("day").set_index("day").w
    s = (1 + r["scale20"] if False else 1 + d * r["whole"]["scale20"]).groupby(wday.reindex(d.index).to_numpy()).prod() - 1
    out[n] = s
E = pd.DataFrame(out); E.index.name = "window"
rows_ = []
for n in E:
    b = int((E[n] > E["v7"] + 1e-12).sum())
    rows_.append({"variant": n, "beats_v7": b, "p_one_sided": round(float(binom.sf(b - 1, 32, 0.5)), 4) if n != "v7" else None,
                  "mean_falling": round(E[n][fall].mean(), 4), "mean_other": round(E[n][~fall].mean(), 4),
                  "negative_windows": int((E[n] < 0).sum())})
E.round(4).to_csv(HERE / "equal_risk.csv")
print(pd.DataFrame(rows_).to_string(index=False))
