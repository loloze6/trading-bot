"""Is v28 better than v8 on coins that looked like the bot's? (later/two). The paired line from the author's coin-days at each portfolio's weights; the match, the swing, the errors and what breaks it are mine.
  CACHE=DIR TWO=DIR_of_later_two VENV_PYTHON -W ignore fact_two.py    -> fact_two.json
UNIT: euros a year on 1,000 euros given to one coin. LINE THAT DECIDES: v28 less v8 on the alike coins, net, v28 brought to v8's swing.
Written before any figure of mine (25 December, 00:20 Paris):
 HOLDS         my line in 2022-26 is within half an error of 43 and has the sign and the "under 2 errors" they say, in 2022-24 and 2025-26 too.
 MORE WEAKLY   the sign stays but it is one event: without its 10 best days OR without 2022 OR without the 3 coins that give most (the 3 that take most taken out too, to be fair) it is at or under 0.
 BROKEN        another fair match, or one vote a day, turns the sign.
 2022 is ONE EVENT if 10 days or 1 month of 2022 make half of its lead.
Why this can't leak: finished coin-days to 2026-08-31 (asserted); alike coins from the quarter before; both portfolios were chosen knowing these years, which is said and not corrected."""
import json, os; from pathlib import Path
import numpy as np, pandas as pd
import fact_choice as F
W2 = Path(os.environ["TWO"]); BOT = ["1000SHIB" if c == "SHIBUSD" else c[:-3] for c in json.loads((W2 / "pf_v28.json").read_text())["coins"]]; g = np.random.default_rng(0); O = {}; Z = pd.Timestamp("2026-08-31")
X = {v: pd.read_csv(W2 / f"tables/days_{v}.csv.gz", parse_dates=["day"]) for v in ("v8", "v28")}; assert all(x.day.max() <= Z for x in X.values())
days = pd.date_range("2022-01-01", Z); T = F.table(); TQ = {q: t.set_index("coin") for q, t in T.groupby("q")}; QS = sorted(TQ); ql = {q: min(pd.Timestamp(q) + pd.DateOffset(months=3), Z + F.D1) - pd.Timestamp(q) for q in QS}; qd = {q: v.days for q, v in ql.items()}; TH = json.loads((W2 / "tables/match.json").read_text())["match"]
cells = {(v, k): x.assign(q=x.day.dt.to_period("Q").dt.start_time.dt.strftime("%Y-%m-%d")).pivot_table(index="q", columns="coin", values=k, aggfunc="sum") for v, x in X.items() for k in ("net", "gross", "traded")}
MD = {(v, k): x.pivot(index="day", columns="coin", values=k).reindex(days).fillna(0) for v, x in X.items() for k in ("net", "gross", "traded")}
out = set(BOT) | set(F.OURS)
def mine(**k): return {q: F.alike(TQ[q], BOT, out, **k) for q in QS}
MA = {"mine": mine(), "theirs": TH, "factor 1.5": mine(f=1.5), "1 nearest": mine(near=1), "5 nearest": mine(near=5), "money only": mine(money_only=True)}
def weights(M, who):
    """each day the matched coins of the bot share one unit equally; an alike group shares its coin's part"""
    w = pd.DataFrame(0., days, sorted(set(MD["v8", "net"].columns) | set(MD["v28", "net"].columns)))
    for q in QS:
        m = {c: v for c, v in M[q].items() if v}; s = slice(pd.Timestamp(q), pd.Timestamp(q) + ql[q] - F.D1)
        for c, v in m.items():
            for a in ([c] if who == "bot" else v):
                if a in w: w.loc[s, a] += 1 / len(m) / (1 if who == "bot" else len(v))
    return w
def rows(M, k="net"):
    r = []
    for q in QS:
        for c, v in M[q].items():
            if v: r.append((q, c, qd[q], *[np.mean([cells[p, k].at[q, a] if a in cells[p, k] and q in cells[p, k].index and pd.notna(cells[p, k].at[q, a]) else 0. for a in cs]) for p in ("v8", "v28") for cs in ([c], v)]))
    return pd.DataFrame(r, columns=["q", "coin", "d", "v8 bot", "v8 alike", "v28 bot", "v28 alike"])
eu = lambda z, v: 365e3 * float(v.sum()) / float(z.d.sum())
def err(z, v, n=2000):
    a = z.assign(v=v); D = a.pivot(index="q", columns="coin", values="d").fillna(0).to_numpy(); V = a.pivot(index="q", columns="coin", values="v").fillna(0).to_numpy(); u = []
    for _ in range(n): i, j = g.integers(0, len(V), len(V)), g.integers(0, V.shape[1], V.shape[1]); u.append(365e3 * V[np.ix_(i, j)].sum() / max(D[np.ix_(i, j)].sum(), 1))
    return float(np.std(u))
def book(M, who, p, k="net"): w = weights(M, who); return (MD[p, k].reindex(columns=w.columns).fillna(0) * w).sum(axis=1)
def swing(M, who): return float(book(M, who, "v8").std() / book(M, who, "v28").std())
PER = {"2022-26": lambda q: True, "2022-24": lambda q: q < "2025", "2025-26": lambda q: q >= "2025", "without 2022": lambda q: q >= "2023", **{str(y): (lambda q, y=y: q[:4] == str(y)) for y in range(2022, 2027)}}
def say(z, v, per=PER): return {p: [round(eu(z[m], v[m]), 1), round(err(z[m], v[m]), 1)] for p, f in per.items() for m in [z.q.map(f).astype(bool)]}
def blocks(v, n=4000, L=30): k = len(v) // L; u = v.to_numpy()[:k * L].reshape(k, L); return float(np.std([u[g.integers(0, k, k)].mean() for _ in range(n)]))
B = MA["mine"]; R = rows(B); K = {w: swing(B, w) for w in ("bot", "alike")}; O["v28 multiplied by, equal swing"] = {k: round(v, 3) for k, v in K.items()}; O["coin-quarters, alike coins; theirs"] = [len(R), len({a for q in QS for v in B[q].values() for a in v}), sum(bool(v) for q in QS for v in TH[q].values())]; O["alike coins the runs do not hold, of 100"] = round(100 * np.mean([a not in MD["v8", "net"] for q in QS for v in B[q].values() for a in v]), 1)
O["1. LINE, alike coins"] = say(R, R["v28 alike"] * K["alike"] - R["v8 alike"]); O["1. bot's coins"] = say(R, R["v28 bot"] * K["bot"] - R["v8 bot"]); O["1. levels"] = {f"{c}, {w}": say(R, R[c] * (K[c.split()[1]] if "v28" in c and w == "equal swing" else 1)) for c in ("v8 bot", "v28 bot", "v8 alike", "v28 alike") for w in ("as they are", "equal swing") if not (w == "equal swing" and "v8" in c)}
G = rows(B, "gross"); O["1. before costs: alike, bot"] = [say(G, G[f"v28 {w}"] * K[w] - G[f"v8 {w}"], dict(list(PER.items())[:4])) for w in ("alike", "bot")]
O["other matches: alike, 2022-26, 22-24, 25-26, without 2022"] = {n: say(r, r["v28 alike"] * k - r["v8 alike"], dict(list(PER.items())[:4])) for n, M in MA.items() if n != "mine" for r, k in [(rows(M), swing(M, "alike"))]}
S3 = {}
for w in ("alike", "bot"):
    a, b = book(B, w, "v28") * K[w], book(B, w, "v8"); d = 365e3 * (a - b); s = d.sort_values(); r = {"one vote a day: line, error (blocks of 30 days)": {p: [round(float(d[x].mean()), 1), round(blocks(d[x]), 1)] for p, x in (("2022-26", slice(None)), ("2022-24", slice(None, "2024")), ("2025-26", slice("2025", None)), ("without 2022", slice("2023", None)))}}
    r["without its 10 best days; without 10 best and 10 worst"] = [round(float(s[:-10].mean()), 1), round(float(s[10:-10].mean()), 1)]; y = d["2022"]; m = y.groupby(y.index.month).sum() / 365; r["2022, euros of the year by month"] = [round(float(v)) for v in m]; r["2022: whole; its 10 best days; 10 worst; days above 0 of"] = [round(float(y.sum() / 365)), round(float(y.nlargest(10).sum() / 365)), round(float(y.nsmallest(10).sum() / 365)), int((y > 0).sum()), len(y)]; r["2022's 10 best days"] = {str(i.date()): round(float(v / 365)) for i, v in y.nlargest(10).items()}
    v = R[f"v28 {w}"] * K[w] - R[f"v8 {w}"]; by = (v.groupby(R.coin).sum() * 365e3 / R.d.sum()).sort_values(); top, low = list(by.index[-3:]), list(by.index[:3]); no3, no6 = ~R.coin.isin(top), ~R.coin.isin(top + low); r["without the 3 coins that give most; and without the 3 that take most"] = [", ".join(top), round(eu(R[no3], v[no3]), 1), ", ".join(low), round(eu(R[no6], v[no6]), 1)]; r["bot's coins (or their groups) above 0"] = f"{int((by > 0).sum())} of {len(by)}"
    q = 365e3 * v.groupby(R.q).sum() / R.groupby("q").d.sum(); r["by quarter"] = {k: round(float(x)) for k, x in q.items()}; r["quarters above 0"] = f"{int((q > 0).sum())} of {len(q)}"; S3[w] = r
    sh = lambda u: float(u.mean() / u.std() * 365 ** .5); r["Sharpe v8, v28: 22-26, 22-24, 25-26, without 2022"] = [[round(sh(u[x]), 2) for u in (b, a)] for x in (slice(None), slice(None, "2024"), slice("2025", None), slice("2023", None))]
O["4. what breaks it"] = S3
print(json.dumps(O, indent=1)); Path(__file__).with_suffix(".json").write_text(json.dumps(O, indent=1) + "\n")
