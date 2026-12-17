"""Iteration 10: does v8 earn less on young coins, on both parts? And the age rule alone.

(A) Coin-windows (every window start from 2017-01; the pool's 28 coins and ZEC, XMR as data; a coin counted from its
    first window with 365 days of record before it): the coin's net return at its coin factor in the window, less the
    mean of the window's coins (the year's effect removed), by the coin's age at the window start (days since its first
    traded day in our daily file): under 2 years, 2 to 3, 3 to 4, 4 and more. Per part (before 2022, from 2022): each
    group's mean excess (in points of yearly return at the coin factors), its coin-windows, and the young-minus-old gap
    per window with its t over the windows.
(B) The rule "a coin is traded once it is Y years old" alone (no liquidity test), Y = 1.5 to 4.5, reviewed at every
    window start, judged before 2022 (reviews from 2018) and from 2022, against all eligible coins and random lists.

Age caveat: the first day in our files is the coin's first day on Kraken (or on Binance for CFX, AXS; on the venue's
futures for APT), not always its launch.
Coins read: pool 28 (+ ZEC, XMR in (A) only). Years: records 2016-2026-08, judged per part.
Why this cannot leak: a coin's age and coin factor at d0 use days before d0; the outcome is after d0.
"""
import json
import numpy as np
import pandas as pd
import cslib as lib
import rules
import iter2_traits as it

T = it.T
N, G, A = T["net"], T["gross"], T["active"]
first = it.first
coins = lib.POOL + lib.DATA_ONLY
rows = []
for d0, d1 in zip(rules.WINDOWS[:-1], rules.WINDOWS[1:]):
    if d0 < pd.Timestamp("2017-01-01"):
        continue
    cf = lib.coin_factors(G, A, d0)
    el = [c for c in coins if N[c][N.index < d0].notna().sum() >= 365 and N[c][(N.index >= d0) & (N.index < d1)].notna().sum() > 30]
    if len(el) < 4:
        continue
    x = N[(N.index >= d0) & (N.index < d1)][el] * pd.Series(cf)[el]
    m = x.mean() * 365 * 100
    for c in el:
        rows.append({"d0": d0, "coin": c, "age_y": (d0 - first[c]).days / 365, "ret": m[c], "excess": m[c] - m.mean()})
P = pd.DataFrame(rows)
P["age"] = pd.cut(P.age_y, [0, 2, 3, 4, 99], right=False, labels=["<2", "2-3", "3-4", ">=4"])
out = {"A": {}}
for part, q in (("before 2022", P.d0 < "2022-01-01"), ("from 2022", P.d0 >= "2022-01-01")):
    p = P[q]
    g = p.groupby("age", observed=False).excess.agg(["mean", "count"]).round(2)
    gaps = []
    for d, y in p.groupby("d0"):
        yy, oo = y[y.age_y < 3], y[y.age_y >= 3]
        if len(yy) and len(oo):
            gaps.append(yy.excess.mean() - oo.excess.mean())
    gaps = np.array(gaps)
    out["A"][part] = {"by_age": g.to_dict(orient="index"),
                      "young_minus_old_per_window": {"mean": round(float(gaps.mean()), 2) if len(gaps) else None,
                                                     "t": round(float(gaps.mean() / gaps.std(ddof=1) * np.sqrt(len(gaps))), 2) if len(gaps) > 2 else None,
                                                     "windows": len(gaps), "share_negative": round(float((gaps < 0).mean()), 2) if len(gaps) else None}}
    print(part, out["A"][part])
P.to_csv(lib.HERE / "iter10_age_panel.csv", index=False, float_format="%.4g")


def age_rule(Y):
    def select(tr, elig):
        d0 = tr.attrs["d0"]
        return [c for c in elig if (d0 - first[c]).days >= 365 * Y]
    return select


_traits = rules.traits


def traits_with_date(d0):
    tr = _traits(d0)
    tr.attrs["d0"] = d0
    return tr


rules.traits = traits_with_date
out["B"] = {}
for Y in (1.5, 2, 2.5, 3, 3.5, 4, 4.5):
    s, r, p = rules.run(age_rule(Y), start="2018-01-01", pool=lib.POOL, draws=300)
    for part, frm, to in (("2018-2021", "2018-01-01", "2022-01-01"), ("from 2022", "2022-01-01", None)):
        m = rules.report(s, r, frm, to)
        ds = [d for d in p if (d >= frm) and (to is None or d < to)]
        n = np.mean([len(p[d]) for d in ds])
        out["B"][f"age >= {Y} years, {part}"] = {"m": m, "coins": round(float(n), 1)}
        print(f"age >= {Y} y, {part:10s} coins {n:4.1f}  rule {m['rule']['sharpe']:.2f} / {m['rule']['at20']:.3f}  tested {m['tested']['sharpe']:.2f} / "
              f"{m['tested']['at20']:.3f}  all {m['all']['sharpe']:.2f} / {m['all']['at20']:.3f}  random {m['random, median']['sharpe']:.2f} / "
              f"{m['random, median']['at20']:.3f}  luck {m['luck']['sharpe']:.3f} / {m['luck']['at20']:.3f}  windows {m['windows_rule_above_tested']}", flush=True)
(lib.HERE / "iter10_age.json").write_text(json.dumps(out, indent=1, default=str))
