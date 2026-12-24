"""Dig 2, check of vote.py: does the common choice of days grow with the research's own age?   VENV_PYTHON calm/age.py   -> calm/tables/vote_age.csv
Written before its result. The writers saw 2018 to 2025 (windows of common/unseen_dates.md), never blind. Daily ideas by the number of their brief (the figure before the first dash, in order of writing), in four equal groups; first ideas apart from children. REST of vote.py, before costs, t from weeks: 2018-21, 2022-25, and 2026 (only the ideas that reach it).
If it were learnt from the results, the later groups and the children gain more in 2022-25 than the first ideas of the first briefs. If the first ideas of the first quarter of briefs already have t of 2 in 2022-25, learning is not the whole of it. Expected: grows."""
import re, numpy as np, pandas as pd, vote as W
from look1 import T
from look4 import save
q = pd.Series({k: int(re.match(r"\d+", k).group()) for k in W.r if re.match(r"\d+", k)}); g = pd.Series(np.digitize(q, q.drop_duplicates().quantile([.25, .5, .75])), q.index); dep = pd.Series({k: k.count(".") for k in q.index}); R = []
for i in range(4):
    for lab, s in (("first ideas", dep == 0), ("children", dep > 0), ("both", dep >= 0)):
        ks = list(q.index[(g == i) & s])
        if len(ks) < 5: continue
        v = W.r[ks].mean(axis=1); r = {"briefs": f"{q[ks].min()} to {q[ks].max()}", "ideas": lab, "number": len(ks), "reach 2026": sum(1 for k in ks if W.S[k].index.max() >= pd.Timestamp("2026-08-01"))}
        for p, (a, b) in {"2018-21": ("2018-09", "2021"), "2022-25": ("2022", "2025"), "2026": ("2026", "2026-08-30")}.items(): x = W.H.tim(v, W.M, a, b); r[p] = f"{W.sh(x):.2f} ({W.H.tw(x):+.1f})" if len(x) > 50 and x.std() > 0 else None
        R.append(r)
save(R, "vote_age")
