"""How much of the move is gone before a bot can sell? Description, no variant.  /root/venv/bin/python -W ignore events/late_speed.py   -> events/results/late_speed.json
For the cases of A, D and E with a perpetual (2022 to 2024): the price against the last whole minute before the notice, 1, 2, 5, 15, 60 minutes and 24 h after. And bet C without USDC, a dollar coin that the rule had let in.
Why this can't leak: a description of cases already read by late.py; no new date."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent)); import late as L, study as S; M, H = S.M, S.H
R = pd.read_csv(S.OUT / "trades_late.csv.gz"); m = R[(R.entry == "main") & R.perp.notna()].reset_index(drop=True); out = {}; T = []
for r in m[m.kind.str[0].isin(list("ADE"))].itertuples():
    x = L.path(r.perp, r.t - 10 * M, r.t + 25 * H); x = x[x[:, 4] > 0]; b = x[x[:, 0] + M <= r.t]
    if len(b): T.append([r.kind, r.t] + [100 * (x[x[:, 0] >= r.t + k * M][0, 1] / b[-1, 3] - 1) if (x[:, 0] >= r.t + k * M).any() else np.nan for k in (1, 2, 5, 15, 60, 1441)])
T = pd.DataFrame(T, columns=["kind", "t", "1 min", "2 min", "5 min", "15 min", "60 min", "24 h"])
for k, q in T.groupby("kind"): out[k] = {"cases": len(q), "middle %": q.iloc[:, 2:].median().round(1).to_dict(), "average %": q.iloc[:, 2:].mean().round(1).to_dict()}
c = m[(m.kind.str[0] == "C") & (m.coin != "USDC")].reset_index(drop=True); c["closed"] = c.closed.astype(bool); out["C without USDC"] = {k: v for k, v in L.tell(c).items() if k in ("cases", "after 20 a side, bps", "t by day")}
(S.OUT / "late_speed.json").write_text(json.dumps(out, indent=1) + "\n"); [print(k, v) for k, v in out.items()]
