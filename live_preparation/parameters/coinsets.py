"""Stage 3 values (03_bot_parameters.md): v8 measured on candidate coin sets from its own records. Read-only."""
import json, sys
from pathlib import Path
import pandas as pd
ROOT = Path("/home/user/trading-bot"); STEPS = ROOT / "strategy_designer_v2" / "steps_cards"
sys.path.insert(0, str(STEPS / "orchestration/combine/helper")); sys.path.insert(0, str(STEPS / "common"))
import combine as cb, update as up
p = json.loads((STEPS / "orchestration/combine/portfolios/v8/portfolio.json").read_text())
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
w = {b["key"]: b["weight"] for b in p["books"]}
port, _ = cb.per_coin(w, rows, up.COMMON)
fin, _ = cb.per_coin(w, rows, "final_XLM-SOL-DASH-UNI-LINK-FET-SHIB")
allc = pd.concat([port, fin])
P25 = sorted(port.index.get_level_values(1).unique()); F7 = sorted(fin.index.get_level_values(1).unique())
part = ["ALGOUSD","ATOMUSD","BCHUSD","CRVUSD","DOTUSD","FILUSD","GRTUSD","LDOUSD","PEPEUSD","ONDOUSD","TAOUSD"]
full14 = [c for c in P25 if c not in part]
sets = {"A  v8's 25 (as measured)": P25, "A' 24 (TAO out)": [c for c in P25 if c != "TAOUSD"],
        "B  14 fully tested + 7 final = 21": full14 + F7, "B' 14 fully tested": full14,
        "C  25 + 7 final = 32": P25 + F7, "F  7 final (as tested)": F7}
for name, cs in sets.items():
    x = allc[allc.index.get_level_values(1).isin(cs)].groupby(level="day").mean().dropna()
    s = cb.stats(x)
    x20 = x.loc["2020":]; s20 = cb.stats(x20)
    print(f"{name:36s} N={len(cs):2d} days={s['days']} sharpe={s['sharpe']} yearly={s['yearly']:.3f} fall={s['worst_fall']:.3f} | since 2020: sharpe={s20['sharpe']} fall={s20['worst_fall']:.3f}")
print(full14)
