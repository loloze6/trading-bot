"""Dig 10, third look, 2: did days become harder to tell apart for ANY rule, or did FOLLOWING stop paying?   VENV_PYTHON plain.py   -> plain.json, plain.md
The 50 pairs most traded at the time (look.py), 2018-01 to 2026-08. Plain rules nobody wrote for the bot, known at the close, held the next day, every coin the same size, 1 or -1 (0 = out):
 FOLLOW: the sign of the coin's last 1, 5, 20 days (three rules) | HIGH: bought when a new 20-day high in the last 5 days | LOW: sold when a new 20-day low in the last 5 days. The other way round is the same figure with the sign turned: not counted twice.
 NOT FOLLOWING: FALL IN AGITATION: bought after a day down by more than its usual day (30-day deviation) when the average coin's last day moved more than 4 days in 5 of its past year | WEEK-END: held Saturday and Sunday.
CHOICE OF DAYS, as for the bot: gain a dollar held less that of the same side at the year's average day of the average coin. One vote a day (the coins of a day averaged by dollars). Its size in ERRORS (blocks of 20 days). Split: THE DAY (the average coin's move that day) and THE COIN (the rest).
TWO READINGS by year: SIGNED = is following paid; SIZE = the average of |errors| over the 7 rules, whichever way: can days be told apart at all. Luck for the size: the rules slid together in time inside the year, 200 times.
MARKS, before the result: "FOLLOWING STOPPED PAYING" if the five following rules' average choice is 2 errors above 0 in the good years (2019-21, 2023-24), under 1 error in the hard ones (2022, 2025, 2026), and the difference is 2 errors. "HARDER FOR ANY RULE" if the size in the hard years is inside luck's 95 of 100 while the good years' is over it. Both, one or none.
EXPECTED: following stopped paying (from +20 to about 0 a dollar a day); size: near luck in most years, so "harder for any rule" cannot be said. 7 rules x 9 years = 63 cells x 3 parts.
CAN'T LEAK: signals end at the close before the day; quarter lists use the quarter before; the year's average is hindsight that splits."""
import json; from look import *
HARD, GOOD = (2022, 2025, 2026), (2019, 2020, 2021, 2023, 2024); FOL = ["follow 1 day", "follow 5 days", "follow 20 days", "high: buy", "low: sell"]
def rules(c, m):
    f = c.ffill(); r = c.pct_change(fill_method=None); s = lambda k: np.sign(f / f.shift(k) - 1); up = (c > c.shift(1).rolling(20, min_periods=20).max()).rolling(5, min_periods=1).max(); dn = (c < c.shift(1).rolling(20, min_periods=20).min()).rolling(5, min_periods=1).max(); a = r.where(m).abs().mean(axis=1); hot = a > a.rolling(365, min_periods=120).quantile(.8).shift(1); fall = (r < -r.rolling(30, min_periods=20).std().shift(1)).mul(hot, axis=0)
    we = pd.DataFrame(np.repeat((c.index.dayofweek.isin((4, 5)))[:, None], c.shape[1], 1).astype(float), c.index, c.columns); return {"follow 1 day": s(1), "follow 5 days": s(5), "follow 20 days": s(20), "high: buy": up, "low: sell": -dn, "fall in agitation: buy": fall.astype(float), "week-end: buy": we}      # stamped at the close; earned the next day
def daily():
    D = data(); G = {}; mk = []
    for c, m, a, z in times(*D).values():
        r = c.ffill().pct_change(fill_method=None).where(c.notna() | c.shift(1).notna()); n = r.shift(-1); av = n.where(m).mean(axis=1); mk.append(av[a:z])
        for k, s in rules(c, m).items(): s = s.where(m).where(n.notna()).fillna(0); G.setdefault(k, []).append(pd.DataFrame({"g": (s * n.fillna(0)).sum(axis=1), "net": s.sum(axis=1), "h": s.abs().sum(axis=1), "n": m.sum(axis=1)})[a:z])
    return {k: pd.concat(v) for k, v in G.items()}, pd.concat(mk).fillna(0)
def parts(G, mk):
    y = mk.groupby(mk.index.year).transform("mean"); o = {}
    for k, g in G.items(): h = g.h.replace(0, np.nan); o[k] = pd.DataFrame({"choice": (g.g - g.net * y) / h, "day": g.net * (mk - y) / h, "coin": (g.g - g.net * mk) / h, "held": g.net / g.n})
    return o
def size(P, ys, n=100): return float(np.mean([abs((v := p.choice[p.index.year.isin(ys)].dropna()).mean() / err(v, n=n)) for p in P.values()]))
if __name__ == "__main__":
    G, mk = daily(); P = parts(G, mk); Y = list(range(2018, 2027)); T = {"GOOD": GOOD, "HARD": HARD, **{str(y): (y,) for y in Y}}; f = lambda v: f"{1e4 * v.mean():+.0f} ({v.mean() / err(v):+.1f})"; pick = lambda s, ys: s[s.index.year.isin(ys)].dropna(); O = {}; fol = pd.concat([P[k].choice for k in FOL], axis=1).mean(axis=1)
    for part in ("choice", "day", "coin"): O[part] = {k: {n: f(pick(p[part], ys)) for n, ys in T.items()} for k, p in P.items()}
    O["five following rules, average"] = {n: f(pick(fol, ys)) for n, ys in T.items()}; O["days held, of 100"] = {k: round(100 * float(p.choice.notna().mean())) for k, p in P.items()}; O["size"] = {n: round(size(P, ys), 2) for n, ys in T.items()}; r = np.random.default_rng(0); N = {n: [] for n in T}
    for _ in range(200):
        k = {y: int(r.integers(20, 340 if y < 2026 else 220)) for y in Y}; m2 = pd.concat([pd.Series(np.roll(g.to_numpy(), k[y]), g.index) for y, g in mk.groupby(mk.index.year)]); yb = m2.groupby(m2.index.year).transform("mean"); Q = {}
        for n, g in G.items(): own = pd.concat([pd.Series(np.roll(v.to_numpy(), k[y]), v.index) for y, v in (g.g - g.net * mk).groupby(mk.index.year)]) * np.sign(r.normal()); Q[n] = pd.DataFrame({"choice": (g.net * (m2 - yb) + own - own.groupby(own.index.year).transform("mean")) / g.h.replace(0, np.nan)})
        for n, ys in T.items(): N[n].append(size(Q, ys, 60))
    O["size by luck: middle, 95 of 100"] = {n: [round(float(np.quantile(v, q)), 2) for q in (.5, .95)] for n, v in N.items()}; a, b = pick(fol, GOOD), pick(fol, HARD); e = float(np.hypot(err(a), err(b))); O["following, good less hard, errors"] = round(float((a.mean() - b.mean()) / e), 1); O["FOLLOWING STOPPED PAYING"] = bool(a.mean() / err(a) >= 2 and b.mean() / err(b) < 1 and (a.mean() - b.mean()) / e >= 2); O["HARDER FOR ANY RULE"] = bool(O["size"]["HARD"] <= O["size by luck: middle, 95 of 100"]["HARD"][1] and O["size"]["GOOD"] > O["size by luck: middle, 95 of 100"]["GOOD"][1])
    md = []
    for part, t in (("choice", "Choice of days, bps a dollar held a day (errors)"), ("day", "of it the market's day"), ("coin", "of it the coin")): md += [f"\n**{t}**", "| | " + " | ".join(T) + " |", "|" + "---|" * (len(T) + 1)] + [f"| {k} | " + " | ".join(v.values()) + " |" for k, v in O[part].items()]
    md += [""] + [f"- {k}: {json.dumps(v)}" for k, v in O.items() if k not in ("choice", "day", "coin")]; print("\n".join(md)); (HERE / "plain.md").write_text("\n".join(md) + "\n"); (HERE / "plain.json").write_text(json.dumps(O) + "\n")
