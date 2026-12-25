"""Checker B: the lines PLAN.md lists as shown, and why my t differs from the author's (their code opened after my primary number; their daily_pairs.csv.gz of commit 70a2d64d349 copied to /root/d/crowd).   VENV_PYTHON -W ignore more.py"""
import itertools, json, sys
import numpy as np, pandas as pd
import base, mine as M
p = lambda n, d: print(f"{n:58s}", " ".join(f"{k} {v}" for k, v in M.say(d).items() if k in ("t", "sharpe", "2022", "2023", "2024", "traded a day", "net bps a dollar traded", "without its 20 best days")), flush=True)
A = pd.read_csv("/root/d/crowd/daily_pairs.csv.gz", header=[0, 1], index_col=0, parse_dates=True)[("at the time", "pair_crowd_120")]; print("author's days: t %.3f" % (A.mean() / A.std() * len(A) ** .5), len(A))
w, _ = M.book(); wl, _ = M.book(log=True); d, by = M.judge(w); p("PRIMARY: share, tradable prices", d); p("log of the ratio (the author's), tradable prices", M.judge(wl)[0]); p("share, every price at the open", M.judge(w, honest=False)[0]); e, bl = M.judge(wl, honest=False); p("log, every price at the open (the author's way)", e)
print("link of my days with the author's: share %.4f, log at the open %.4f" % (d.net.corr(A), e.net.corr(A)), "| sums, mine x 0.64 %.4f author %.4f" % (.64 * e.net.sum(), A.sum())); q = (.64 * e.net - A).abs().sort_values(ascending=False); print("largest gaps of a day:", {str(i.date()): round(100 * v, 2) for i, v in q[:6].items()})
for n, x in (("share", w), ("log", wl)):
    for h in (True, False):
        s = n + (", tradable" if h else ", at the open"); p(s + ", one hour late", M.judge(x, late=1, honest=h)[0]); p(s + ", without LUNA", M.judge(x, honest=h, out=("LUNAUSDT",))[0]); y = M.judge(x, honest=h)[0]; y.loc["2022-05-12", "net"] = 0; p(s + ", 12 May 2022 at 0", y); p(s + ", trades keeping positions equal paid", M.judge(x, honest=h, drift=True)[0]); p(s + ", double cost", M.judge(x, honest=h, cost=19e-4)[0])
    p(n + ", figure read one hour later", M.judge(M.book(log=n == "log", late=1)[0])[0])
    for hh in (80, 160): p(f"{n}, {hh} hours", M.judge(M.book(hours=hh, log=n == "log")[0])[0])
    o = M.book(log=n == "log", ordinary=True)[0]; p(n + ", ordinary coins only", M.judge(o)[0])
G = []
for lg, n, v, dd, h in itertools.product((False, True), (20, 25, 30), (30,), (20, 30, 40), (True, False)): G.append((lg, n, dd, h, M.say(M.judge(M.book(n=n, days=dd, least=round(dd * 2 / 3), log=lg)[0], honest=h)[0])["t"]))
G = pd.DataFrame(G, columns=["log", "list", "z days", "tradable", "t"]); print(G.pivot_table(index=["log", "list"], columns=["tradable", "z days"], values="t").to_string()); print("equal readings at t 2.9 or more:", int((G.t >= 2.9).sum()), "of", len(G), "| middle", G.t.median())
c = by.sum().sort_values(); print("coins, % of money, most and least:", (100 * c[::-1][:6]).round(1).to_dict(), (100 * c[:4]).round(1).to_dict()); print("May 2022 days:", (100 * d.net["2022-05-09":"2022-05-14"]).round(2).to_dict())
