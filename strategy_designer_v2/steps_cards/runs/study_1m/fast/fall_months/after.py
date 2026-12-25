"""Fall months, seen after the first reading (not written before; decides nothing).   VENV_PYTHON -W ignore fall_months/after.py x   -> tables/after.json
The group of look 3 was chosen market out and LOSES in falls as it is: how many of the 291 really earn, as it is; and what makes the link as it is: how long each strategy is."""
import sys; sys.argv = ["who.py", "read"]
from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parent)); from who import *
q = pd.read_pickle(O / "fall_days.pkl"); R, P = q["net"], q["pos"]; o = {}; X = {}
for n, Y in (("to 2021", R[:"2021"]), ("from 2022", R["2022":])):
    s = st(Y.index); Z = Y / Y.std(); u = Z[s >= 0].groupby(s[s >= 0]).mean(); X[n] = (u.mean() / (u.std() / u.count() ** .5), Z[s >= 0].mean(), Z[s < 0].mean(), P.reindex(Y.index)[s >= 0].mean(), P.reindex(Y.index)[s < 0].mean())
side = np.sign(P[:"2021"].mean()); t, f_, h, pf, ph = X["to 2021"]; T2, F2, H2, pf2, ph2 = X["from 2022"]; g = [k for k in R if t[k] >= 2 and h[k] >= 0]; o["as it is: above 0 by 2 errors in the falls to 2021"] = int((t >= 2).sum()); o["and not under 0 in the others"] = len(g); o["of them long"] = int((side[g] > 0).sum()); o["those, from 2022"] = [{"name": short(k), "side": "long" if side[k] > 0 else "short", "t in falls": round(float(T2[k]), 1), "falls above 0": bool(F2[k] > 0), "others above 0": bool(H2[k] > 0), "in v8": k in W8, "in v28": k in W28} for k in g]
o["both halves above 0 in falls AND in others, by side"] = {n: [int(((f_ > 0) & (h > 0) & (F2 > 0) & (H2 > 0) & (side == v)).sum()), int((side == v).sum())] for n, v in (("long", 1), ("short", -1))}
b = ((F2 > 0) & (H2 > 0) & (T2 >= 2)); o["from 2022 alone: 2 errors in falls and others above 0"] = {"count": int(b.sum()), "names": [short(k) for k in R if b[k]][:20]}
o["link of the gain in falls (as it is) with how long the strategy is in those falls: to 2021, from 2022"] = [round(float(f_.corr(pf, method="spearman")), 2), round(float(F2.corr(pf2, method="spearman")), 2)]
L = side > 0; o["longs: money held long in falls over that in other months, middle: to 2021, from 2022"] = [round(float((pf[L] / ph[L]).median()), 2), round(float((pf2[L] / ph2[L]).median()), 2)]
(T / "after.json").write_text(json.dumps(o, indent=1) + "\n"); print(json.dumps(o, indent=1))
