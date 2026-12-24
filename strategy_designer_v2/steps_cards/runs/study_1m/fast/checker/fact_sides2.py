"""B29, second count. Written AFTER fact_sides.py's figures and after reading falls/follow.py, which showed what "the day" is there: the AVERAGE coin's last day, against the sign of each STRATEGY'S NET side over all its coins (fact_sides.py: each coin's own day, bet by bet).
  CACHE=DIR VENV_PYTHON fact_sides2.py   -> fact_sides2.json      (needs fact_sides.py's rows)
Same rows, state, costs, funding, size and rule for the trades as fact_sides.py; one vote a day beside the count by money; errors by day, and by week as theirs.  Why this can't leak: as fact_sides.py."""
import json, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import rebuild_traded as T
from my_judge import COINS
from cost_mark import costs, size
from fact_sides import DAY, D1, X, days, money, shaken, st, vote
R = pd.read_pickle(T.CACHE / "fact_sides.pkl"); n = R.groupby("day").coin.nunique(); N = R.day.map(n); M = DAY.pct_change(fill_method=None).mean(axis=1); LD = M.shift(1)
def week(g, x="gross"): d = g.groupby("day").agg(s=(x, "sum"), m=("abs", "sum")); r = d.s.sum() / d.m.sum(); w = (d.s - r * d.m).groupby(d.index.to_period("W")).sum(); return [round(1e4 * r, 1), round(1e4 * float((w ** 2).sum() ** .5 / d.m.sum()), 1)]
def two(net, t, s, a, z): x, t = net[a:z], t[a:z]; k = len(x); return {"net bps a dollar": round(1e4 * float(x.sum() / t.sum()), 1), "% traded a day": round(100 * s * float(t.sum()) / k, 1), "% a day, error": [round(100 * s * float(x.mean()), 3), round(100 * s * float(x.std() / k ** .5), 3)]}
if __name__ == "__main__":
    g = R.groupby(["h", "day"]); net, nxt = g.prev_pos.transform("sum"), g.next.transform("sum"); sg = lambda p, m: np.where((np.abs(p) < 1e-9) | ~np.isfinite(m) | (m == 0), "none", np.where(np.sign(p) == np.sign(m), "follows", "against")); R["A"], R["A2"] = sg(net, R.day.map(LD).to_numpy()), sg(nxt, (R.day + D1).map(LD).to_numpy())
    whole = ((R.gross - R.cost - R.fund) / N).groupby(R.day).sum(); wm = ((R.mk - R.cost - R.fund) / N).groupby(R.day).sum(); S, SM = size(whole), size(wm); out = {"columns": "bps, error, days"}
    def table(q, more=False):
        sh = shaken(q); on = sh.index[sh]; b = R[R.day.isin(on)]; o = {"shaken days": int(len(on))}; vs = {}
        for side in ("against", "follows"):
            z = b[b.A == side]; v = vote(z).replace([np.inf, -np.inf], np.nan).dropna(); vs[side] = v; o[side] = {"money, %": round(100 * float(z["abs"].sum() / b["abs"].sum())), "by money, error by day": money(z), "error by week": week(z)[1], "by money, by year": {int(y): money(k) for y, k in z.groupby(z.day.dt.year)}, "ONE VOTE A DAY": st(v), "one vote, by year": {int(y): st(k) for y, k in v.groupby(v.index.year)}, "one vote, 2025-26": st(v["2025":]), "by money, 2025-26": money(z[z.day >= "2025"])}
            if more: d = z.groupby("day").gross.sum().sort_values(ascending=False); o[side]["without its 10 best days: by money, one vote"] = [money(z[~z.day.isin(d.index[:10])]), st(v.drop(v.sort_values(ascending=False).index[:10]))]; o[side]["at the mark: by money, one vote"] = [money(z, "mk"), st(vote(z, "mk"))]; o[side]["without 2024, by money"] = money(z[z.day.dt.year != 2024]); o[side]["days above 0, of 100"] = round(100 * float((v > 0).mean()))
        o["against less follows, one vote, same days"] = st((vs["against"] - vs["follows"]).dropna()); d = b.pivot_table(index="day", columns="A", values=["gross", "abs"], aggfunc="sum").fillna(0); r = {s: d["gross", s].sum() / d["abs", s].sum() for s in vs}; i = {s: (d["gross", s] - r[s] * d["abs", s]) / d["abs", s].sum() for s in vs}; o["against less follows, by money, error"] = [round(1e4 * (r["against"] - r["follows"]), 1), round(1e4 * float(((i["against"] - i["follows"]) ** 2).sum() ** .5), 1)]; return o, on
    o, on = table(.8, True); out["SHAKEN, highest fifth"] = o; out["highest quarter"], out["highest third"] = table(.75)[0], table(2 / 3)[0]; q = R[~R.day.isin(on)]; out["the other days"] = {s: {"by money": money(q[q.A == s]), "one vote": st(vote(q[q.A == s]))} for s in ("against", "follows")}
    c1, c2 = R.A != "none", R.A2 != "none"; hot, hot2 = R.day.isin(on), (R.day + D1).isin(on); fac = {}
    for side in ("against", "follows"):
        w = np.where(c1 & c2, .5, np.where(c1, 1., 0.)) * ((R.A == side) & hot) + np.where(c1 & c2, .5, np.where(c2, 1., 0.)) * ((R.A2 == side) & hot2); z = (R.A == side) & hot
        for lab, col, s in (("last trade", "gross", S), ("mark", "mk", SM)):
            f = lambda v: (v / N).groupby(R.day).sum().reindex(whole.index).fillna(0); x, t, h = f(R[col] * z - R.fund * z - R.cost * w), f(R.turn * .82 * w), f(R["abs"] * z); r = x.sum() / h.sum(); d = 1e4 * (x / h.where(h > 0)); fac[f"{side}, {lab}"] = {"net, bps a unit held, by money, error": [round(1e4 * float(r), 1), round(1e4 * float(((x - r * h) ** 2).sum() ** .5 / h.sum()), 1)], "net, by year": {y: round(1e4 * float(x[str(y)].sum() / h[str(y)].sum()), 1) for y in range(2022, 2027)}, "since 2022": two(x, t, s, "2022", "2026"), "from 2025": two(x, t, s, "2025", "2026"), "costs, funding, bps a unit held": [round(1e4 * float(f(k).sum() / h.sum()), 1) for k in (R.cost * w, R.fund * z)]}
    out["NET, the two factors at the bot's size"] = fac; print(json.dumps(out, indent=1)); T.Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=1) + "\n")
