"""Breadth, the reading: K by list and year, then the link needed. Rules in RUN.md, written before. Called by count.py read -> tables/counts.csv, needed.csv, read.json"""
import json, numpy as np, pandas as pd; import count as c; from pathlib import Path
T, O = c.T, c.O; YS = range(2018, 2027)
def coins():
    import sys; sys.path.insert(0, str(c.H.parent / "holes")); sys.argv = ["x", "x"]; import holes as h; C, V = h.prices(); return C, V
def live(): return [x[:-3] for x in json.loads((c.H.parents[3] / "orchestration/combine/portfolios/v28/path_to_live.json").read_text())["2"]["live_coins"]]
def moves(P, y): x = P[(P.index >= f"{y - 1}-12-20") & (P.index <= f"{y}-12-31")]; r = x.pct_change(fill_method=None); r = r[r.index.year == y]; r = r.loc[:, r.notna().mean() >= .95]; r = r.loc[:, r.std() > 1e-6]; return r.dropna(how="all").fillna(0).clip(-.5, 1.)
def main():
    C, V = coins(); L = live(); assert len(L) == 24 and not {"ICP", "CVX", "QNT", "MANA"} & set(L); z = pd.read_pickle(O / "stocks.pkl"); S = z["close"]; assert S.index.max() <= pd.Timestamp("2026-08-31") + pd.Timedelta("1D"); R = []; B, mx = __import__("holes").cost(); Q = {}
    for y in YS:
        top = V[(V.index < f"{y}-01-01") & (V.index >= f"{y - 1}-12-02")].mean().nlargest(100).index; W = {"24 coins": C[[k for k in L if k in C]], "100 coins": C[top], "500 stocks": S[[k for k in z["now"] if k in S]], "26 funds": S[[k for k in c.FUNDS if k in S]]}
        if y == 2018: W["stocks of January 2018"] = S[[k for k in z["old"] if k in S]]
        for n, P in W.items():
            r = moves(P, y); X = r.to_numpy()
            if X.shape[1] < 5: continue
            I, U = c.K(X), c.out(X); o = c.K(U)
            cost = float(np.mean([B.at[k, max(y, 2022)] if k in B.index and B.at[k, max(y, 2022)] == B.at[k, max(y, 2022)] else B[max(y, 2022)].mean() for k in r])) if "coins" in n else np.nan
            R.append({"list": n, "year": y, "things": X.shape[1], "days": len(X), "K in": round(I, 1), "K out": round(o, 1), "held all one way": round(c.oneway(X), 1), "without the remedy, in": round(c.raw(X), 1), "out": round(c.raw(U), 1), "swing a day, bps": round(1e4 * float(X.std(0).mean()), 0), "swing out, bps": round(1e4 * float(U.std(0).mean()), 0), "cost bps": None if cost != cost else round(cost * 1e4, 1), "average link": round(float((c.corr(X).sum() - X.shape[1]) / X.shape[1] / (X.shape[1] - 1)), 2)}); print(R[-1], flush=True)
    R = pd.DataFrame(R); R.to_csv(T / "counts.csv", index=False); D = []
    for (n, y), g in R.groupby(["list", "year"]):
        g = g.iloc[0]; per = 365 if "coins" in n else 252
        for w, k, s in (("in", g["K in"], g["swing a day, bps"]), ("out", g["K out"], g["swing out, bps"])):
            for co in ([g["cost bps"]] if "coins" in n else [1, 3, 5, 8.4, 15]):
                for hold, h in (("a day", 1), ("a week", 7 if per == 365 else 5)): pay = 1.128 * co / (s * h ** .5); D.append({"list": n, "year": y, "common move": w, "cost bps": co, "held": hold, "K": k, "link to pay": round(pay, 4), "link for Sharpe 1": round(pay + 1 / (k * per / h) ** .5, 4)})
    D = pd.DataFrame(D); D.to_csv(T / "needed.csv", index=False); m = R[R.year >= 2018].pivot(index="year", columns="list", values="K out"); q = R.pivot(index="year", columns="list", values="K in"); hard = [2022, 2025, 2026]; f = lambda t, a, b: {"middle of the nine years": round(float((t[a] / t[b]).median()), 1), "lowest": round(float((t[a] / t[b]).min()), 1), "highest": round(float((t[a] / t[b]).max()), 1), "hard years, middle": round(float((t[a] / t[b]).loc[hard].median()), 1)}
    big = m[["24 coins", "100 coins"]].median().idxmax(); o = {"the larger coin list, common move out": big, "THE STOP RULE: 500 stocks over it, common move out": f(m, "500 stocks", big), "over the 24 coins, out": f(m, "500 stocks", "24 coins"), "in: over the 24 coins": f(q, "500 stocks", "24 coins"), "in: over the 100 coins": f(q, "500 stocks", "100 coins"), "funds over 24 coins, out": f(m, "26 funds", "24 coins"), "MET": bool((m["500 stocks"] / m[big]).median() >= 5)}
    x = D[(D.held == "a day") & D.year.isin(hard) & (D.list == "24 coins")].groupby("common move")["link for Sharpe 1"].mean().round(3).to_dict(); o["first check, 24 coins, hard years (finding 90: 0.061 in, 0.060 out)"] = x; (T / "read.json").write_text(json.dumps(o, indent=1) + "\n"); print(json.dumps(o, indent=1)); print(D[(D["cost bps"].isin([3]) | D.list.str.contains("coins")) & D.year.isin(hard)].groupby(["list", "common move", "held"])[["K", "link to pay", "link for Sharpe 1"]].mean().round(4).to_string())
