"""F16 settled? Ours less alike with the money traded over 12 (24) months close too (later/choice/LONG.md).
  CACHE=DIR LONG=DIR_of_later_choice_tables VENV_PYTHON -W ignore fact_choice3.py    -> fact_choice3.json
Theirs: the engine's coin-days, summed over the daily strategies (all_coins_quarters.csv.gz, and all_coins_long_quarters.csv.gz if there), taken as given. Mine: the match, the line, the error (coins and quarters redrawn together, 2,000 times).
ROWS FIRST: of the nearest coins, how many have a row. Once the long file is there, a coin the engine left out as too young counts as 0, as theirs (3 of them). A nearest coin without a row is dropped from its group and counted ("complete groups" = only groups whose nearest all have one).
Written before the line: HOLDS if on the full rows my 2022-24 net is within half an error of 17 and under 2 errors, and 24 months lies under 12 months. If rows are missing: said as "not settled by me", with the range the missing coins leave open.
Why this can't leak: the match reads the days before each quarter; finished days to 2026-08-31."""
import json, os; from pathlib import Path
import numpy as np, pandas as pd
import fact_choice as F
X = Path(os.environ["LONG"]); K = [pd.read_csv(X / "all_coins_quarters.csv.gz")]; f = X / "all_coins_long_quarters.csv.gz"
if f.exists(): K.append(pd.read_csv(f))
K = pd.concat(K[::-1]).drop_duplicates(["q", "coin"]); ZERO = K.state != "run"; K = K if f.exists() else K[~ZERO]; K.loc[K.state != "run", ["net", "gross"]] = 0.; Nt, Gr = [K.pivot(index="q", columns="coin", values=k) for k in ("net", "gross")]; DQ = K.groupby("q").days_of_quarter.max(); T = {q: t.set_index("coin") for q, t in F.table().groupby("q")}; V = F.raw()[1]; g = np.random.default_rng(3); L = json.loads((X / "match_long.json").read_text()); L["first"] = json.loads((X / "match.json").read_text())["match"]
def mine(m):
    R = {}
    for q, t in T.items():
        c = t[~t.index.isin(F.OURS)]; l = np.log(V.loc[pd.Timestamp(q) - pd.DateOffset(months=m):pd.Timestamp(q) - F.D1].fillna(0).mean().clip(lower=1)); R[q] = {}
        for o in F.OURS:
            if o in t.index: D = [np.abs(np.log(c.money) - np.log(t.money[o])), np.abs(np.log(c.age.clip(1, 1095)) - np.log(min(t.age[o], 1095))), np.abs(l.reindex(c.index) - l[o])]; R[q][o] = list(sum(z ** 2 for z in D)[np.all([z <= np.log(2) + 1e-12 for z in D], axis=0)].nsmallest(3).index)
    return R
def rows(M, H, base=None, full=False):
    r = []
    for q, v in M.items():
        for o, al in v.items():
            if not al or (base is not None and not base[q].get(o)): continue
            a = [H.at[q, x] if x in H and pd.notna(H.at[q, x]) else np.nan for x in al]; k = int(np.isfinite(a).sum())
            if k and not (full and k < len(al)): r.append((q, o, H.at[q, o] if o in H and pd.notna(H.at[q, o]) else 0., float(np.nanmean(a)), DQ[q], len(al) - k, len(al)))
    return pd.DataFrame(r, columns=["q", "c", "o", "a", "d", "gone", "n"])
def say(d):
    if len(d) < 5: return None
    x = d.assign(v=d.o - d.a).pivot(index="q", columns="c", values="v").fillna(0).to_numpy(); D = d.pivot(index="q", columns="c", values="d").fillna(0).to_numpy(); e = [365e3 * x[np.ix_(i, j)].sum() / max(D[np.ix_(i, j)].sum(), 1) for _ in range(2000) for i, j in [(g.integers(0, len(x), len(x)), g.integers(0, x.shape[1], x.shape[1]))]]; z = lambda k: 365e3 * float(d[k].sum() / d.d.sum()); return {"ours, alike": [round(z("o"), 1), round(z("a"), 1)], "left, error": [round(z("o") - z("a"), 1), round(float(np.std(e)), 1)], "coin-quarters": len(d), "nearest without a row, of": [int(d.gone.sum()), int(d.n.sum())]}
P = {"2022-24": lambda q: q < "2025", "2025-26": lambda q: q >= "2025", **{str(y): (lambda q, y=y: q[:4] == str(y)) for y in range(2022, 2027)}}; O = {}; M12, M24 = mine(12), mine(24)
for n, M, H, k in (("net, 12 months, my match", M12, Nt, {}), ("net, 12 months, their match", L["12"], Nt, {}), ("net, 12 months, complete groups only", M12, Nt, dict(full=True)), ("net, 24 months, my match", M24, Nt, {}), ("net, 24 months, complete groups only", M24, Nt, dict(full=True)), ("net, first match, same coin-quarters", L["first"], Nt, dict(base=M12)), ("prices alone, 12 months, my match", M12, Gr, {})):
    d = rows(M, H, **k); O[n] = {p: say(d[d.q.map(f)]) for p, f in P.items()}
W = {p: rows(M12, Nt) for p in ("x",)}["x"]; O["2022-24, 12 months: without 2024; without ZEC; without our 3 best; 3 best and 3 worst"] = [say(z)["left, error"] for z in [W[W.q < "2024"], W[(W.q < "2025") & (W.c != "ZEC")]] + [y[~y.c.isin(s)] for y in [W[W.q < "2025"]] for b in [(y.assign(v=y.o - y.a).groupby("c").v.sum()).sort_values()] for s in (b.index[-3:], list(b.index[-3:]) + list(b.index[:3]))]]
Path(__file__).with_suffix(".json").write_text(json.dumps(O, indent=1) + "\n")
for n, z in O.items(): print(n, *( [z] if isinstance(z, list) else [f"\n   {p}: {json.dumps(v)}" for p, v in z.items()]))
