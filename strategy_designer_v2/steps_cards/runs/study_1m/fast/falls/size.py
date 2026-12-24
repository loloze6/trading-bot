"""Dig 7, falls: is the bot larger or smaller in the MORE AGITATED half of the shared falls, where they come back?   VENV_PYTHON falls/size.py   -> falls/tables/size.csv
Written before looking. Design list, cut known at the time (the middle one of all earlier moments), positions at the midnight AFTER the moment and before it, % of the account (as falls/bot.py); its gain in the 24 h after the buy, bps of the account; bps a unit of its net side. For the bot, its fall family, the rest.
Then: the bot's own link of size with agitation among moments. Expected: larger in the agitated half, by a quarter (its fall strategies grow with the fall), and most of its gain there."""
import re, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, bot as B
src = open("bot.py").read(); body = src[src.index("def bot():") + 11:src.index("    R, Z = [], {}; allt")]; ns = dict(vars(B)); exec("import textwrap\n" + __import__("textwrap").dedent(body), ns)     # bot.py's own positions and prices, not written twice
E, g24, K = ns["E"], ns["g24"], ns["K"]; G = ns["pd"].concat([e.abs().sum(axis=1) for e in [E["the bot"]]], axis=1); D = pd.read_csv(B.HERE / "moments.csv", parse_dates=["known at"]).query("list == 'design'").set_index("known at").agitation; cut = D.expanding(20).median().shift(1); R = []
for k in ("the bot", "falls", "others"):
    if k == "others": v0, v1 = (pd.DataFrame([g24(t, x) for t in K["known at"]], K["known at"], ["g", "b", "a"]) for x in ("the bot", "falls")); v = v0 - v1
    else: v = pd.DataFrame([g24(t, k) for t in K["known at"]], K["known at"], ["g", "b", "a"])
    hi = D.reindex(v.index) > cut.reindex(v.index)
    for q, a, b in B.ER:
        s = (v.index >= a) & (v.index < b) & cut.reindex(v.index).notna().to_numpy()
        for n, z in (("more agitated", v[s & hi.to_numpy()]), ("less", v[s & ~hi.to_numpy()])): R.append({"who": k, "years": q, "moments": n, "number": len(z), "net side before, %": round(z.b.mean(), 2), "after midnight, %": round(z.a.mean(), 2), "middle": round(z.a.median(), 2), "net long, of 100": round(100 * (z.a > 0).mean()), "gain in 24 h, bps (errors)": B.f(z.g).split(",")[0], "worst": round(z.g.min(), 1), "sum of gain": round(z.g.sum()), **{str(y): f"{u.a.mean():.1f}; {u.g.mean():+.0f}" for y, u in z.groupby(z.index.year)}})
        x = v[s]; print(k, q, "link of agitation with its size after midnight", round(float(D.reindex(x.index).corr(x.a, method="spearman")), 2))
B.save(R, "size")
