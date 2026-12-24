"""Does "the more agitated, the more it comes back" hold on calm/'s own list (falls from minutes: two thirds of the coins one usual day down, 64 to 2021, 105 since)?   VENV_PYTHON falls/agit_check.py -> falls/tables/agitated_check.csv
Written before its result. Same measure of agitation at the last closed hour, same cut known at the time; gain after 24 h bought an hour after, from calm/tables/curve2_falls.csv. Also: moments of that list farther than 48 h from any design moment (new ones). TRUE there if more less less is above 0 in both periods."""
import pandas as pd, numpy as np, moments as M, bot as B
from why import save, H1
P = M.prices(); X, *_ = M.state(P); ag = X.mean(axis=1); ag.index = ag.index + H1; d = pd.read_csv(M.HERE.parent / "calm/tables/curve2_falls.csv", parse_dates=["known"]); d["a"] = [ag[:t].iloc[-1] for t in d.known]; K = pd.read_csv(M.HERE / "moments.csv", parse_dates=["known at"]).query("list == 'design'")["known at"]; d["new"] = [np.abs((K - t) / H1).min() > 48 for t in d.known]; d["cut"] = d.a.expanding(20).median().shift(1); d = d[d.cut.notna()]; R = []
for e, a, b in B.ER:
    z = d[(d.known >= a) & (d.known < b)]
    for n, s in (("all", z.new | True), ("farther than 48 h from the design list", z.new)): u = z[s]; v = 'all'; R.append({"years": e, "moments": n, "more agitated": B.f(u[v][u.a > u.cut] / 100), "number": int((u.a > u.cut).sum()), "less": B.f(u[v][u.a <= u.cut] / 100), "number ": int((u.a <= u.cut).sum()), "link": round(float(u.a.corr(u[v], method="spearman")), 2)})
save(R, "agitated_check")
