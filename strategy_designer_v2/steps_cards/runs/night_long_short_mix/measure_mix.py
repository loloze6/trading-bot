"""Night long/short mix, question A (runs/NIGHT_LONG_SHORT_MIX_RUN.md): v8 with its short sleeve scaled by k.

  /home/user/venv/bin/python runs/night_long_short_mix/measure_mix.py

A strategy's coin-day goes to the long sleeve when its position at the previous close is long, to the short sleeve when
short, to neither when flat at the previous close (left unscaled). The portfolio at mix k: per coin-day the sum over the
strategies of weight x (long + k x short + neither), then the mean over the coins of that day (rule 6). k = 1 is v8.
Writes mix.csv, windows.csv, time_split.csv, sleeves.csv beside it.
Why this cannot leak: reads finished records after the fact; the side is the position known at the previous close; the
mix is a fixed multiplier, and in the time split k is chosen on windows 1-18 only.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import binom

STEPS = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
for p in ("orchestration/combine/helper", "orchestration/portfolio_analysis/helper"):
    sys.path.insert(0, str(STEPS / p))
import update as up, combine as cb, analyse_portfolio as A  # noqa: E402

KS = [0, 0.5, 1, 1.5, 2, 3]
FINE = [round(x, 2) for x in np.arange(0, 3.01, 0.25)]
SPLIT = 18                                   # windows 1-18, then 19 on (BOX_RULES_TIME_TEST_RUN.md)
FALLING = -0.10                              # a falling window: holding below -10 % over the window

p, rows, weights = A.version("v8")
parts = []
for k, w in weights.items():
    b = A.book_coin_days(rows[k])
    pp = b.prev_position
    side = np.where(pp > 1e-9, "long", np.where(pp < -1e-9, "short", "flat"))
    parts.append(pd.DataFrame({"day": b.day.to_numpy(), "coin": b.coin.to_numpy(), "w": b.w.to_numpy(),
                               "key": k, "side": side, "wr": w * b.ret.to_numpy()}))
c = pd.concat(parts, ignore_index=True)
g = c.pivot_table(index=["day", "coin"], columns="side", values="wr", aggfunc="sum").fillna(0.0)
for s in ("long", "short", "flat"):
    if s not in g:
        g[s] = 0.0
wday = c.groupby("day").w.first()

def daily(k, frame=g):
    cd = frame["long"] + k * frame["short"] + frame["flat"]
    return cd.groupby(level="day").mean()

hold = up.holding(weights, rows)
bars = A.rule_bars()

def describe(r):
    d = pd.DataFrame({"day": r.index, "ret": r.to_numpy(), "w": wday.reindex(r.index).to_numpy()})
    return A.periods(d, hold, bars)

base = daily(1.0)
port_check = cb.portfolio(weights, rows, up.COMMON)[0]           # the common records (25 portfolio coins)
print("k=1 equals v8:", float((base - port_check.reindex(base.index)).abs().max()), cb.stats(base))
per1 = describe(base)
falling = {x["window"] for x in per1 if x["holding_return"] is not None and x["holding_return"] < FALLING}
print("falling windows:", sorted(falling))

# the sleeves alone (points: sums of daily contributions, as contribution.md)
sl = {s: g[s].groupby(level="day").mean() for s in ("long", "short", "flat")}
wd = wday.reindex(base.index)
sleeves = []
for s, r in sl.items():
    r = r.reindex(base.index).fillna(0.0)
    sleeves.append({"sleeve": s, "sum_points": round(100 * r.sum(), 2),
                    "falling_windows_points": round(100 * r[wd.isin(falling)].sum(), 2),
                    "other_windows_points": round(100 * r[~wd.isin(falling)].sum(), 2),
                    "sharpe_alone": round(r.mean() / r.std() * np.sqrt(365), 3) if r.std() > 0 else None,
                    "strategy_coin_days": int((c.side == s).sum())})
sleeves.append({"sleeve": "correlation long/short (daily)",
                "sum_points": round(float(sl["long"].corr(sl["short"])), 3)})
pd.DataFrame(sleeves).to_csv(OUT / "sleeves.csv", index=False)
print(pd.DataFrame(sleeves).to_string())

mix, wins = [], []
for k in sorted(set(KS) | set(FINE)):
    r = daily(k)
    s = cb.stats(r); a = up.at_fall(r)
    per = describe(r)
    eq = (1 + r * a["scale"]).groupby(wd.to_numpy()).prod() - 1
    fw = [eq[x] for x in eq.index if x in falling]; ow = [eq[x] for x in eq.index if x not in falling]
    mix.append({"k": k, "sharpe": s["sharpe"], "yearly": s["yearly"], "worst_fall": s["worst_fall"],
                "scale_20": a["scale"], "yearly_20": a["yearly"],
                "weak_windows": " ".join(f"w{x['window']}" for x in per if x["weak"]), "n_weak": sum(x["weak"] for x in per),
                "falling_mean_eq": round(float(np.mean(fw)), 4), "other_mean_eq": round(float(np.mean(ow)), 4),
                "in_grid": k in KS})
    if k in KS:
        for x in eq.index:
            wins.append({"k": k, "window": int(x), "falling": x in falling, "return_eq": round(float(eq[x]), 4)})
M = pd.DataFrame(mix); M.to_csv(OUT / "mix.csv", index=False); print(M.to_string())
W = pd.DataFrame(wins).pivot(index="window", columns="k", values="return_eq")
W.insert(0, "holding", [round(next(x["holding_return"] for x in per1 if x["window"] == w), 4) for w in W.index])
W.to_csv(OUT / "windows.csv"); print(W.to_string())

# the time split
first, second = wd <= SPLIT, wd > SPLIT
rows_ts = []
for k in KS:
    r = daily(k)
    r1, r2 = r[first], r[second]
    a1, a2 = up.at_fall(r1), up.at_fall(r2)
    rows_ts.append({"k": k, "first_sharpe": cb.stats(r1)["sharpe"], "first_yearly_20": a1["yearly"], "first_scale": a1["scale"],
                    "second_sharpe": cb.stats(r2)["sharpe"], "second_yearly_20": a2["yearly"], "second_scale": a2["scale"],
                    "second_yearly_at_first_scale": round(float((1 + a1["scale"] * r2).prod() ** (365 / len(r2)) - 1), 4),
                    "second_worst_fall_at_first_scale": round(up.worst_fall(a1["scale"] * r2), 4)})
T = pd.DataFrame(rows_ts)
chosen = float(T.loc[T.first_yearly_20.idxmax(), "k"])
def second_windows(k, scale):
    r = daily(k)[second]
    return (1 + r * scale).groupby(wd[second].to_numpy()).prod() - 1
for how in ("second", "first"):
    sc = lambda k: float(T.loc[T.k == k, f"{how}_scale"].iloc[0])
    e1 = second_windows(1.0, sc(1.0))
    for k in KS:
        ek = second_windows(k, sc(k))
        b = int((ek > e1 + 1e-12).sum())
        T.loc[T.k == k, f"beats_v8_windows_scale_{how}"] = b
        T.loc[T.k == k, f"luck_scale_{how}"] = round(float(binom.sf(b - 1, len(e1), 0.5)), 3) if k != 1 else None
T["chosen_on_first_half"] = T.k == chosen
T.to_csv(OUT / "time_split.csv", index=False); print(T.to_string()); print("chosen on the first half:", chosen)
json.dump({"falling_windows": sorted(int(x) for x in falling), "chosen_k_first_half": chosen,
           "v8_check_max_diff": float((base - port_check.reindex(base.index)).abs().max())},
          open(OUT / "summary.json", "w"), indent=1)
