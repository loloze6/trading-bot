"""Freezes the vote of the daily ideas: writes every constant of frozen_vote.md, all from days before 2022.   VENV_PYTHON calm/freeze_vote.py   -> calm/tables/frozen_vote.csv (idea, family, mean, swing), frozen_vote.json (swing of the vote, days needed)
DAYS NEEDED to tell a yearly Sharpe S from 0, right 8 times in 10 at 5 in 100 on one side: ((1.64 + 0.84) / S)^2 years."""
import json, pandas as pd, numpy as np, vote as V
from look1 import T
W = ("weekend", "saturday", "sunday", "thursday", "midweek", "friday", "monday", "week-"); B = ("rebound", "bounce", "fall", "drop", "low-close", "reversal", "fade", "steep"); last = lambda k: k.split("_")[-2]; fam = lambda k: "weekend" if any(x in last(k) for x in W) else "fall" if any(x in last(k) for x in B) else "other"
R = []
for k in V.P: e = V.S[k].reindex(V.Q.index); o = e[:"2021"].dropna(); R.append({"idea": k, "family": fam(k), "mean before 2022": o.mean(), "swing of side x market day before 2022": (o * V.M.reindex(o.index)).std()})
O = pd.DataFrame(R); O.to_csv(T / "frozen_vote.csv", index=False, float_format="%.8g"); G = {"JUDGED: all daily ideas": list(O.idea), "beside: falls and weekend only": list(O.idea[O.family != "other"])}; J = {}
for n, ks in G.items():
    v = V.w[ks].mean(axis=1); p, t, g, net, late = V.run(v); J[n] = {"ideas": len(ks), "swing of the vote before 2022": float(v["2018":"2021"].std()), "already seen, net and an hour late, Sharpe": {y: round(V.sh(late[y]), 2) for y in ("2022", "2023", "2024", "2025")} | {"2018-21": round(V.sh(late["2018-09":"2021"]), 2), "2026": round(V.sh(late["2026":"2026-08-30"]), 2), "2022-26": round(V.sh(late["2022":"2026-08-30"]), 2)}, "traded a day at a position of 1, %": round(100 * float(t["2022":"2025"].mean() / p["2022":"2025"].abs().mean()))}
J["years needed for a true Sharpe of"] = {str(s): round((2.48 / s) ** 2, 1) for s in (.5, 1, 1.15, 1.5, 2)}; J["families"] = O.family.value_counts().to_dict(); (T / "frozen_vote.json").write_text(json.dumps(J, indent=1) + "\n"); print(json.dumps(J, indent=1))
