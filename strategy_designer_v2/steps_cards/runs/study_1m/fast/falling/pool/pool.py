"""Direction 25 (b): among all ideas ever tried, which earn when coins FALL, and does it hold in the falling months of the next unseen year?   VENV_PYTHON pool.py   -> tables/pool.json, pool.md
RULES, written and committed before any figure by kind of month. A measure: no strategy is proposed. LIMIT: the ideas were written knowing these years; the comparison counts, not the level.
- Months: months.py (falling under -5 %, flat, rising). They are known only when over: "earns in falling months" describes a bet, it cannot be traded by itself.
- Unit: one SIDE (long or short) of one idea (sides.py), after 9.5 bps and a long's funding. At each Y = 2020 to 2025 it counts if its past has 2 calendar years and 24 days held in falling months, and Y has 5 days held.
- CHOICE (F): t of its days in the past's falling months at 2 or more. Beside: (N) no choice, every side that counts; (A) t of 2 on all the past's days.
- BOOK of the kept: each at 1 / its past swing, averaged, the book at 20 % a year on its past swing; weights known before Y. Gain a month in Y's falling, flat, rising months, points of the account; the 6 years joined; error from the months. Long, short, both.
- THE TRAP: a short earns in falling months because coins fall, and gives it back when they rise. So beside each book: PLAIN SHORT (the 25 research coins sold all the time) and SHORT UNDER THE AVERAGE (sold only while their index is under its 20-day average, known the day before; 9.5 bps),
  at the same 20 %; and what is LEFT once the market is taken out of the book's unseen days (a line on the market's day): points a month and t.
- IT EARNS WHEN COINS FALL, really, only if on unseen years: falling months above 0 by 2 errors or more; all months together above 0; and LEFT has t of 2 or more. Six books are read (F, N; long, short, both): one lone pass near the edge is not a finding.
- LUCK: the side drawn at random: each family's gain before costs gets a sign, + or -, at random each month (one sign for the whole family: cousins move together), costs kept; how many sides would then pass F? 200 draws, beside the number that pass.
KNOWN: +39 points in 2022 and 0 in 2025 for ideas asked to earn in falling months too (choose); four nights of searches for sells found little.
EXPECTED: many shorts pass F, more than by luck, because they are short; on unseen falling months they earn, less than the plain short; they lose in rising months; LEFT near 0. Longs that pass: buyers of falls; they hold in part.
Why this can't leak: choice, swings and weights from days before Y; months' kinds only judge."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE.parents[1] / "choose")]; import choose as c, months as mo
YS = range(2020, 2026); K = ("falling", "flat", "rising"); T = HERE / "tables"; SC = .2 / 365 ** .5
def load():
    D = pd.read_pickle(Path.home() / "fade_cache/sides.pkl"); ix = pd.date_range("2016-01-02", "2025-12-31"); f = lambda s, x: pd.DataFrame({f"{k}|{s}": v[s][x] for k, v in D.items()}).reindex(ix)
    G, C, O = (pd.concat([f("long", x), f("short", x)], axis=1) for x in ("gross", "cost", "on")); M = mo.months(); kind = pd.Series(ix.to_period("M").to_timestamp(), ix).map(M.kind); return G.astype("float32"), C.astype("float32"), O.fillna(False).astype(bool), kind, M
def tv(x): n = x.notna().sum(); return x.mean() / x.std() * n ** .5
def kept(net, O, kind, Y):
    p = net[:str(Y - 1)]; fa = (kind[:str(Y - 1)] == "falling").to_numpy(); yrs = p.notna().groupby(p.index.year).any().sum(); ok = (yrs >= 2) & (O[:str(Y - 1)][fa].sum() >= 24) & (O.loc[str(Y)].sum() >= 5); q = pd.DataFrame({"tF": tv(p[fa]), "tA": tv(p), "sd": p.std()})[ok]; q = q[q.sd > 0]; return {"N": q.index, "F": q.index[q.tF >= 2], "A": q.index[q.tA >= 2]}, q
def scaled(series, Y): return series.loc[str(Y)].fillna(0) * SC / series[:str(Y - 1)].std()
def bk(ks, q, net, Y): w = (net[ks] / q.sd[ks]); s = w[:str(Y)].mean(axis=1); return scaled(s, Y)
def plain():
    m, _ = c.prices(); I = (1 + m).cumprod(); under = (I < I.rolling(20).mean()).shift(1, fill_value=False); return m, {"plain short": -m, "short under the average": -m * under - under.astype(int).diff().abs().fillna(0) * 9.5e-4}
def bymonth(d, M): z = 100 * d.resample("MS").sum(); k = M.kind.reindex(z.index); return {n: [round(float(z[k == n].mean()), 2), round(float(z[k == n].std() / max((k == n).sum(), 1) ** .5), 2)] for n in K} | {"all": [round(float(z.mean()), 2), round(float(z.std() / len(z) ** .5), 2)]}
def left(d, m): x = m.reindex(d.index).to_numpy(); X = np.column_stack([np.ones(len(x)), x]); b = np.linalg.lstsq(X, d, rcond=None)[0]; e = d - X @ b; return [round(3041.7 * float(b[0]), 2), round(float(b[0] / (e.var(ddof=2) * np.linalg.inv(X.T @ X)[0, 0]) ** .5), 1), round(float(b[1]), 2)]
if __name__ == "__main__":
    G, C, O, kind, M = load(); net = G - C; m, PL = plain(); R = {"months": {str(y): M.loc[str(y)].kind.value_counts().to_dict() for y in range(2018, 2026)}, "count": {}}; B = {}; rng = np.random.default_rng(0); fam = pd.Series([k.split("_")[0].split(".")[0] for k in net], net.columns); code = pd.factorize(fam)[0]
    for Y in YS:
        S, q = kept(net, O, kind, Y); s = {"long": lambda i: i[i.str.endswith("|long")], "short": lambda i: i[i.str.endswith("|short")], "both": lambda i: i}; R["count"][Y] = {f"{r} {n}": len(g(S[r])) for r in S for n, g in s.items()}
        for r in S:
            for n, g in s.items():
                ks = g(S[r])
                if len(ks) >= 5: B.setdefault(f"{r} {n}", []).append(bk(ks, q, net, Y))
        fa = kind[:str(Y - 1)] == "falling"; g, k = G[:str(Y - 1)][fa.to_numpy()][q.index], C[:str(Y - 1)][fa.to_numpy()][q.index]; per = pd.factorize(g.index.to_period("M"))[0]; cd = pd.Series(code, net.columns)[q.index].to_numpy(); P = {"long": [], "short": []}; ga, ka, n = g.to_numpy(), k.to_numpy(), g.notna().sum().to_numpy(); lg = q.index.str.endswith("|long")
        for _ in range(200): sg = rng.choice([-1., 1.], (per.max() + 1, cd.max() + 1)).astype("float32")[per][:, cd]; x = ga * sg - ka; t = np.nanmean(x, 0) / np.nanstd(x, 0, ddof=1) * n ** .5; P["long"].append(int((t[lg] >= 2).sum())); P["short"].append(int((t[~lg] >= 2).sum()))
        R["count"][Y]["by luck, long: middle, 95th of 100"] = [int(np.quantile(P["long"], v)) for v in (.5, .95)]; R["count"][Y]["by luck, short"] = [int(np.quantile(P["short"], v)) for v in (.5, .95)]
    B = {k: pd.concat(v) for k, v in B.items()}; B |= {n: pd.concat([scaled(v, Y) for Y in YS]) for n, v in PL.items()}; md = ["| Book, on unseen years 2020 to 2025 | Falling month | Flat | Rising | All months | Left without the market: points a month, t | Link: points for 1 of the market | Falling months by year 2020 to 2025 | Really earns |", "|---" * 9 + "|"]
    for n in [f"{r} {s}" for r in ("F", "N", "A") for s in ("short", "long", "both")] + list(PL):
        if n not in B: continue
        d = B[n]; b, l = bymonth(d, M), left(d, m); yr = {Y: bymonth(d[str(Y)], M)["falling"][0] for Y in YS if str(Y) in d.index.strftime("%Y")}; real = b["falling"][0] >= 2 * b["falling"][1] and b["all"][0] > 0 and l[1] >= 2; R[n] = {**b, "left, t, link": l, "falling by year": yr, "sharpe": round(c.sh(d), 2), "really": bool(real)}
        md.append(f"| {n} | " + " | ".join(f"{b[k][0]} +/- {b[k][1]}" for k in (*K, "all")) + f" | {l[0]}, {l[1]} | {l[2]} | " + ", ".join(str(v) for v in yr.values()) + f" | {'yes' if real else 'no'} |")
    R["months judged"] = {n: int((M.loc["2020":"2025"].kind == n).sum()) for n in K}; pd.DataFrame(B).to_csv(T / "books_daily.csv.gz", float_format="%.5g"); (T / "pool.md").write_text("\n".join(md) + "\n"); (T / "pool.json").write_text(json.dumps(R, indent=1, default=str) + "\n"); print(R["months judged"], R["months"]); [print(y, v) for y, v in R["count"].items()]; print("\n".join(md))
