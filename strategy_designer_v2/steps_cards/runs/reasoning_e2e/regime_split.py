import sys, pickle, pandas as pd, numpy as np
sys.path.insert(0, "/home/user/trading-bot/strategy_designer_v2/steps_cards/reasoning/why/helper")
import why as W, decisions as D, chain as C
sys.path.insert(0, "/home/user/trading-bot/strategy_designer_v2/steps_cards/orchestration/combine/helper")
import boxes
S = sys.argv[1]; v = sys.argv[2]; port = sys.argv[3]
try:
    x = pd.read_pickle(f"{S}/night/frame_{v}.pkl")
except FileNotFoundError:
    x, info = D.frame(port)
    reg = {}
    for c in x.coin.unique():
        days = sorted(x.loc[x.coin == c, "day"].unique())
        prev = [pd.Timestamp(d) - pd.Timedelta(days=1) for d in days]
        reg.update({(c, d): r for d, r in zip(days, boxes.daily_regimes(c + "USD", prev))})
    x["box_regime"] = [reg.get((c, d)) for c, d in zip(x.coin, x.day)]
    x.to_pickle(f"{S}/night/frame_{v}.pkl")
g = C.groups(x, "market")
costly, opp = ["fell hard", "fell"], ["rose", "rose hard"]
x["exp"] = x.scale * x.pos
x["side_pts"] = x.scale * x.pos * x.market
nf = x.day[g.isin(costly)].nunique(); nr = x.day[g.isin(opp)].nunique()
rows = []
for r, s in x.groupby(x.box_regime.fillna("unknown")):
    gs = g.loc[s.index]
    ef = s.exp[gs.isin(costly)].sum() / nf; er = s.exp[gs.isin(opp)].sum() / nr
    rows.append((r, round(ef, 4), round(er, 4), round(er - ef, 4), round(100 * s.side_pts[gs.isin(costly)].sum(), 1),
                 round(100*s.side_pts[gs.isin(opp)].sum(),1), int(s[["day","coin"]].drop_duplicates().shape[0])))
t = pd.DataFrame(rows, columns=["regime", "exp before falls", "exp before rises", "gap", "side pts in falls", "side pts in rises", "coin-days"])
print(t.sort_values("side pts in falls").to_string(index=False))
print("totals", t[["exp before falls","exp before rises","gap","side pts in falls","side pts in rises"]].sum().round(4).to_dict())
# market itself by regime: all coin-days (full long) move on fall/rise days
m = x.drop_duplicates(["day","coin"])
gm = g.loc[m.index]
print("coin-days by regime on fall days / rise days:")
print(pd.crosstab(m.box_regime.fillna("unknown"), gm).to_string())
