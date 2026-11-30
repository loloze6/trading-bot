"""B24 proof (e): with every window counted, the direction's box is today's target box.
(1) today's rule as in force (`target_box.choose`: the shares from the last version's boxes.csv);
(2) the analysis's shares on every window (`market_shares(windows=None)`), against boxes.csv's, regime by regime;
(3) the direction on those shares."""
import json, sys
from pathlib import Path
import pandas as pd
STEPS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STEPS / "orchestration" / "portfolio_analysis" / "helper"))
import analyse_portfolio as A
TB, up = A.TB, A.up
today = TB.choose()
print("(1) today's target box (target_box.py auto):", today["box"], "shares from", today["shares_from"])
v, cands = up.last_list()
p, rows, _ = A.version(v)
shares, n = A.market_shares(cands, rows, None)
csvshares, _, _ = TB.market_shares()
print(f"(2) shares on every window, {n} candidates read; boxes.csv of {v} beside:")
for k in shares:
    print(f"    {k}: {shares[k]:.4f} against {csvshares[k]:.4f} (difference {shares[k] - csvshares[k]:+.4f})")
strategies = TB.map_strategies()
d = TB.choose(strategies=strategies, shares=shares)
print("(3) the direction's box, every window:", d["box"], "| same as today's:", d["box"] == today["box"])
d2 = TB.choose(strategies=strategies, shares=csvshares)
print("    the direction's rule on boxes.csv's own shares:", d2["box"], "| same:", d2["box"] == today["box"])
