"""Dig 10, fourth look: why did the new highs of LARGE coins go on in the good years, and what is missing in 2022, 2025, 2026? (asked by the study session after the checker's count)   VENV_PYTHON large.py   -> large.json, large.md, held_2022.csv (my cases of 2022, for the checker: its code on my data gives -82, so the gap to its -16 is in the prices or lists)
The 25 most traded pairs of the time first, places 26 to 50 beside. Own part, 5 days, bps, errors; one vote a day. Good: 2019-21, 2023, 2024 and 2018; hard: 2022, 2025, 2026.
1 WITHOUT CHOOSING: every first high, held or not: days 1 to 3, 4 to 8, 9 to 18. (On 50 coins "held" carried a selection.) If days 4 to 8 are not above 0 by 2 errors in the good years, the "solid half" is a selection too.
2 IS IT ONLY SWING? "Own" so far = the coin less the average coin, as if every coin moved one for one with it. A coin at a high may move 1.3 for one: it then beats the average when the average rises (good years) and trails when it falls (hard ones), with nothing of its own. BETA: the coin's last 60 days on the average coin's (known at the close; held between 0 and 3). Own part again less beta x the average.
  IT IS SWING if, once beta is out, the good years fall under half of what they were AND under 2 errors.
3 IS IT BITCOIN'S MONEY? The good years' held highs by bitcoin's own 20 days up to that day (over or under 0) and by its 20 days AFTER (hindsight, to understand only).
4 WHICH: does the coin's age, or its place (1 to 10, 11 to 25) carry it; the 10 heaviest days out.
EXPECTED: 1: +60, about 2 errors; 2: swing takes a third, not all; 3: after a rise of bitcoin only; 4: places 11 to 25. Cells: about 40: 2 at 2 errors by luck.
CAN'T LEAK: list, high, beta known at the close; bitcoin's 20 days after are marked hindsight."""
import json; from look import *
HARD = (2022, 2025, 2026); vote = lambda s: s.groupby(level=0).mean(); f = lambda v: f"{1e4 * v.mean():+.0f} ({v.mean() / err(v):+.1f}; {len(v)})" if len(v) > 9 else ""; D = data(); btc = D[0]["close"]["BTCUSDT"].reindex(pd.date_range("2017-10-01", "2026-08-31")).ffill(); O = {}
def split(v): h = v.index.get_level_values(0).year.isin(HARD); return {"good": f(vote(v[~h])), "hard": f(vote(v[h]))}
def full(v): w = vote(v); return split(v) | {str(y): f(w[w.index.year == y]) for y in range(2018, 2027)}
for nm, (n, k) in {"25 largest": (25, 0), "places 26 to 50": (50, 25), "places 1 to 10": (10, 0), "places 11 to 25": (25, 10)}.items():
    A = {q: [] for q in ("days 1 to 3", "days 4 to 8", "days 9 to 18", "held", "held, beta out", "failed", "failed, beta out", "all, days 4 to 8, beta out", "beta held", "young")}; T5 = times(*D, 50, 0)
    for (c, m, a, z), (_, m50, _, _) in zip(times(*D, n, k).values(), T5.values()):
        p = c.ffill(); r = p.pct_change(fill_method=None); av = r.where(m50.shift(1, fill_value=False)).mean(axis=1).fillna(0); beta = r.rolling(60, min_periods=40).cov(av).div(av.rolling(60, min_periods=40).var(), axis=0).clip(0, 3); F, G, N = events(c, m); mv = lambda i, j: p.shift(-j) / p.shift(-i) - 1; co = lambda i, j: mv(i, j).where(m50).mean(axis=1); st = lambda x, E: x.where(E)[a:z].stack()
        for q, i, j in (("days 1 to 3", 0, 3), ("days 4 to 8", 3, 8), ("days 9 to 18", 8, 18)): A[q].append(st(mv(i, j).sub(co(i, j), axis=0), N))
        w, c5 = mv(0, 5), co(0, 5); bo = w - beta.mul(c5, axis=0); A["held"].append(st(w.sub(c5, axis=0), G)); A["held, beta out"].append(st(bo, G)); A["failed"].append(st(w.sub(c5, axis=0), F)); A["failed, beta out"].append(st(bo, F)); A["all, days 4 to 8, beta out"].append(st(mv(3, 8) - beta.mul(co(3, 8), axis=0), N)); A["beta held"].append(st(beta, G))
    A = {q: pd.concat(v) for q, v in A.items() if v}; O[nm] = {q: full(v) for q, v in A.items() if q != "beta held"}; b = A["beta held"]; h = b.index.get_level_values(0).year.isin(HARD); O[nm]["beta of the coins that held: good, hard"] = [round(float(b[~h].mean()), 2), round(float(b[h].mean()), 2)]
    if nm == "25 largest":
        v = A["held"]; t = v.index.get_level_values(0); O["3 held, by bitcoin"] = {}
        for lab, x in (("its 20 days before", btc / btc.shift(20) - 1), ("its 20 days AFTER (hindsight)", btc.shift(-20) / btc - 1)): u = x.reindex(t).to_numpy(); O["3 held, by bitcoin"] |= {f"{lab}, up": split(v[u > 0]), f"{lab}, down": split(v[u <= 0])}
        w = vote(v); O["4 without the 10 heaviest days"] = {k_: f(s.drop((s - s.mean()).abs().nlargest(10).index)) for k_, s in (("good", w[~w.index.year.isin(HARD)]), ("hard", w[w.index.year.isin(HARD)]))}
        g = O[nm]; val = lambda s: (float(s.split(" ")[0]), float(s.split("(")[1].split(";")[0])); u0, u1 = val(g["held"]["good"]), val(g["held, beta out"]["good"]); O["1 A SELECTION TOO"] = val(g["days 4 to 8"]["good"])[1] < 2; O["2 IT IS SWING"] = bool(u1[0] < u0[0] / 2 and u1[1] < 2)
c, m, a, z = times(*D)["perp"]; W, co = moves(c, m); x = (1e4 * W[5].sub(co[5], axis=0)).where(events(c, m)[1]).loc["2022"].stack().round(1); x.index.names = ["known at the close of", "pair"]; x.rename("own part, 5 days, bps").to_csv(HERE / "held_2022.csv")
cols = ["good", "hard"] + [str(y) for y in range(2018, 2027)]; md = []
for nm in ("25 largest", "places 26 to 50", "places 1 to 10", "places 11 to 25"): md += [f"\n**{nm}**: own part, bps (errors; days)", "| | " + " | ".join(cols) + " |", "|" + "---|" * (len(cols) + 1)] + [f"| {q} | " + " | ".join(v[y] for y in cols) + " |" for q, v in O[nm].items() if isinstance(v, dict)] + [f"\nbeta good, hard: {O[nm]['beta of the coins that held: good, hard']}"]
md += [""] + [f"- {k}: {json.dumps(v)}" for k, v in O.items() if k[0] in "1234"  and "place" not in k]; print("\n".join(md)); (HERE / "large.md").write_text("\n".join(md) + "\n"); (HERE / "large.json").write_text(json.dumps(O) + "\n")
