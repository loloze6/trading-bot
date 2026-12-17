"""Iteration 21: two checks of "the N most traded coins" (iteration 20) before calling it a rule.

(1) Both parts: reviewed at every window start from 2018, judged on 2018-2021 (the choice part: 4 to 12 eligible coins,
    where the strategies were found) and on 2022-2026-08, N = 3 to 8 and 12, against all eligible coins.
(2) After funding: each coin-day's funding paid or received by v8's positions (live_preparation/funding/out/
    coin_days.csv.gz, stage 1's check: v8's net position x the day's rate; Binance's rates before 2025-11, Kraken's
    after, an assumed median rate before 2020), taken off the coin's net return; then the same comparison from 2022.
    The largest coins carry the highest funding (BTC, ETH: longs pay most), so a list of them pays more per coin.

Coins read: the tested coins (the funding file covers v8's research coins; the replay coins have none, so (2) is on
the tested pool). Years: 2018-2026-08.
Why this cannot leak: as rules.py; funding is a cost charged after the fact on the positions held, read by no decision.
"""
import json
import numpy as np
import pandas as pd
import cslib as lib
import rules

res = {}


def top(key, n):
    def select(tr, el):
        return list(tr.loc[el, key].dropna().sort_values(ascending=False).index[:n])
    return select


# (1) both parts
for n in (3, 4, 5, 6, 8, 12):
    s, r, p = rules.run(top("volume", n), start="2018-01-01", pool=lib.POOL_TESTED, draws=200)
    for part, frm, to in (("2018-2021", "2018-01-01", "2022-01-01"), ("2022-2026", "2022-01-01", None)):
        m = rules.report(s, r, frm, to)
        k = np.mean([len(v) for d, v in p.items() if d >= frm and (to is None or d < to)])
        res[f"top {n} by volume, {part}"] = m
        print(f"top {n:2d} by volume, {part}: coins {k:4.1f}  rule {m['rule']['sharpe']:.2f} / {m['rule']['at20']:.3f}  all {m['all']['sharpe']:.2f} / {m['all']['at20']:.3f}  "
              f"random {m['random, median']['sharpe']:.2f} / {m['random, median']['at20']:.3f}  luck {m['luck']['sharpe']:.3f} / {m['luck']['at20']:.3f}", flush=True)

# (2) after funding, from 2022
f = pd.read_csv(lib.HERE.parents[4] / "live_preparation/funding/out/coin_days.csv.gz", usecols=["day", "coin", "cost"], parse_dates=["day"])
f["coin"] = f.coin.str[:-3]
F = f.pivot_table(index="day", columns="coin", values="cost").reindex(index=rules.N.index, columns=rules.N.columns)
covered = {c: float(F[c][rules.N[c].notna() & (rules.N.index >= "2022-01-01")].notna().mean()) for c in lib.POOL_TESTED}
res["funding_coverage_from_2022"] = {c: round(v, 3) for c, v in covered.items()}
yearly_cost = {c: round(float(F[c][F.index >= "2022-01-01"].mean() * 365 * 100), 2) for c in lib.POOL_TESTED}
res["funding_points_a_year_per_coin_from_2022_unit_size"] = yearly_cost
print("funding, points a year per coin at its own (unscaled) size, from 2022:", yearly_cost)
rules.N = rules.N - F.fillna(0.0)
for n in (3, 4, 5, 6, 8, 12):
    s, r, p = rules.run(top("volume", n), pool=lib.POOL_TESTED, draws=200)
    m = rules.report(s, r)
    res[f"after funding: top {n} by volume, 2022-2026"] = m
    print(f"after funding: top {n:2d}: rule {m['rule']['sharpe']:.2f} / {m['rule']['at20']:.3f}  present {m['tested']['sharpe']:.2f} / {m['tested']['at20']:.3f}  "
          f"luck {m['luck']['sharpe']:.3f} / {m['luck']['at20']:.3f}", flush=True)
(lib.HERE / "iter21_top_n_checks.json").write_text(json.dumps(res, indent=1, default=str))
