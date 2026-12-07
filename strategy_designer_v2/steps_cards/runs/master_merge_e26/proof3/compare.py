"""Proof 3 comparison: one run of each tree, file by file; for differing records, which columns and coin-days."""
import sys, filecmp, numpy as np, pandas as pd
from pathlib import Path
R = Path("/tmp/claude-0/s/324548152971/scratchpad/proof3/runs")
a, b = R / f"merged_{sys.argv[1]}", R / f"master_{sys.argv[1]}"
files = sorted(p.relative_to(a) for p in a.rglob("*") if p.is_file())
assert files == sorted(p.relative_to(b) for p in b.rglob("*") if p.is_file())
same = [f for f in files if filecmp.cmp(a / f, b / f, shallow=False)]
print(f"{len(files)} files, {len(same)} byte-identical; differ:")
def num(s):
    return pd.to_numeric(s, errors="coerce")
for f in files:
    if f in same: continue
    if f.name != "record.csv" and f.suffix == ".csv":
        x, y = pd.read_csv(a / f), pd.read_csv(b / f)
        print(" ", f, "rows", len(x), len(y))
        if f.name == "coins.csv":
            assert (x.hour.values == y.hour.values).all() and (x.coin.values == y.coin.values).all(); m = x.add_suffix("_m").join(y.add_suffix("_M")); m["hour"], m["coin"] = x.hour, x.coin
            d = m[(m.order_m != m.order_M)]
            print("    orders differing:", len(d), "of", len(m), "; target differs on", int((~np.isclose(m.target_m, m.target_M, rtol=0, atol=0)).sum()))
            for coin, g in d.groupby("coin"):
                print("     ", coin, "hours:", ", ".join(str(h)[:13] for h in g.hour), "| merged", list(g.order_m), "master", list(g.order_M))
        if f.name == "account.csv":
            print("    end total merged", x.total.iloc[-1], "master", y.total.iloc[-1])
        continue
    if f.name == "record.csv":
        x, y = pd.read_csv(a / f), pd.read_csv(b / f)
        cols = [c for c in x.columns if not x[c].equals(y[c])]
        fx, fy = x.forecast, y.forecast
        pos_x, pos_y = num(x["postRebalance_current_allocation"]), num(y["postRebalance_current_allocation"])
        sign_days = [str(t) for t, u, v in zip(x.timestamp, np.sign(fx.round(9)), np.sign(fy.round(9))) if u != v]
        print(" ", f.parent.name, "| cols:", len(cols), "| forecast max abs diff %.3g" % (fx - fy).abs().max(),
              "| forecast-sign days:", sign_days, "| allocation max abs diff %.3g" % (pos_x - pos_y).abs().max())
    else:
        print(" ", f)
