"""RULE5_BOX_OF_THE_DAY_RUN.md: v8 (rule 5 fixed) against the same strategies with rule 5 "box of the day", on the
25 portfolio coins (the common records), the 122 candidates of v8, rules 1 to 4 unchanged. Readings of finished
records; no backtest, no model call; the final coins are never read.

  VENV_PYTHON runs/rule5_box_of_the_day/measure.py

Writes, beside this script: box_of_the_day/ (the variant as update.build writes a version: portfolio.json with the
rules and each book's box_weights, measures.json; not a portfolio version), windows.csv (the windows' table at equal
risk), contributions.csv (by box and side), exposure.csv (gross exposure per coin), measures.json (every number the
reading quotes). Prints the same.
Why this cannot leak: a coin-day's weight is read from its box at the previous close (the record's regime columns,
each bar's states from closes up to that bar; the position decided at that close); the box counts are rule 1's, read
on the whole record as v8's fixed weights are; the check below recomputes the regime on truncated histories.
Ran on commit 069bc3188bc (branch rule5-box-of-the-day), which held the option `combine.RULE5_BOX_OF_THE_DAY`; the option
was removed after the operator's decision (2026-12-03), so this script runs only from a checkout of that commit.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import binom

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
for p in ("orchestration/combine/helper", "orchestration/portfolio_analysis/helper", "common"):
    sys.path.insert(0, str(STEPS / p))
import update as up, combine as cb, analyse_portfolio as A, boxes as bx, regime as R  # noqa: E402

COST = 0.0010              # one way, per unit of position resized: about half the cost model's round trip (17 to 20 bps)
SPLIT = 18                 # windows 1 to 18 = 2016-2021, 19 on = 2022 on (BOX_RULES_TIME_TEST_RUN.md)
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
V8 = STEPS / "orchestration/combine/portfolios/v8"
v8 = json.loads((V8 / "portfolio.json").read_text())
keys = v8["candidates"]

# the variant, built as step 10 builds a version (rules 1 to 4 as v8; rule 5 "box of the day"), in this run's folder
up.PORTFOLIOS = HERE
W, m_var = up.build("box_of_the_day", keys, rows, rule5=cb.RULE5_BOX_OF_THE_DAY)
(HERE / "box_of_the_day" / "boxes.csv").unlink()                # rules 1 to 4 only: the same rows as v8's (proof_v8.py)
(HERE / "INDEX.md").unlink()
p_var = json.loads((HERE / "box_of_the_day" / "portfolio.json").read_text())
W8 = {b["key"]: b["weight"] for b in v8["books"]}
assert {b["key"]: b["weight"] for b in p_var["books"]} == W8, "rules 1 to 4 must give v8's strategies and fixed weights"
DW = up.day_weights_of(p_var)
FORMS = {"v8 (fixed)": None, "box of the day": DW}

out = {"strategies": len(W8), "candidates": len(keys)}

# --- per book coin-days, as combine reads them (deduplicated), with each form's weight -----------------------------
books = {}
for k, w in W8.items():
    d = cb.day_boxes(STEPS / "04_backtest" / rows[k]["run"] / up.COMMON / "backtests" / rows[k]["id"])
    d = d[~d.index.duplicated()].copy()
    d["w_fixed"] = w
    d["w_day"] = cb.day_weight(d, w, DW[k])
    side = np.where(d.prev_position > 1e-9, "long", np.where(d.prev_position < -1e-9, "short", ""))
    d["group"] = np.where(pd.isna(d.prev_regime), A.NO_BOX,
                          np.where(side == "", A.NO_POSITION, d.prev_regime.astype(str) + " " + side))
    d["side"] = side
    books[k] = d

wday = pd.concat([A.book_coin_days(rows[k])[["day", "w"]] for k in W8]).drop_duplicates("day").set_index("day").w
hold = up.holding(W8, rows)
bars = A.rule_bars()
res = {}
for name, dw in FORMS.items():
    day, over = cb.portfolio(W8, rows, up.COMMON, dw)
    meas = up.measure(W8, rows, day_weights=dw)
    s = meas["this version"]
    daily = pd.DataFrame({"day": day.index, "ret": day.to_numpy(), "w": wday.reindex(day.index).to_numpy()})
    per = pd.DataFrame(A.periods(daily, hold, bars)).set_index("window")
    scale = s[up.AT_FALL]["scale"]
    eq = (1 + day * scale).groupby(daily.w.to_numpy()).prod() - 1
    res[name] = {"day": day, "per": per, "eq": eq, "scale": scale}
    out[name] = {k: s[k] for k in ("sharpe", "yearly", "worst_fall", "calmar", up.AT_FALL, "overlap_share", "days")}
    out[name]["holding_sharpe"] = meas[up.HOLDING]["sharpe"]
    out[name]["weak_windows"] = [int(x) for x in per.index[per.weak]]
    print(f"{name}: Sharpe {s['sharpe']}, yearly {s['yearly']:+.1%}, worst fall {s['worst_fall']:.1%}, "
          f"at a 20 % fall {s[up.AT_FALL]['yearly']:+.1%} (x {scale}), weak windows {out[name]['weak_windows']}")
assert out["v8 (fixed)"]["sharpe"] == json.loads((V8 / "measures.json").read_text())["portfolio_coins"]["this version"]["sharpe"]

# --- the windows' table at equal risk (each portfolio at its own whole-period 20 % scale) --------------------------
a, b = res["v8 (fixed)"], res["box of the day"]
tab = pd.DataFrame({"year": [A.year_of(int(w)) for w in a["per"].index],
                    "holding": a["per"].holding_return,
                    "v8_return": a["per"]["return"], "variant_return": b["per"]["return"],
                    "v8_at_equal_risk": a["eq"], "variant_at_equal_risk": b["eq"],
                    "v8_weak": a["per"].weak, "variant_weak": b["per"].weak})
tab["variant_better_at_equal_risk"] = tab.variant_at_equal_risk > tab.v8_at_equal_risk + 1e-12
tab.round(4).to_csv(HERE / "windows.csv", index_label="window")
n_b = int(tab.variant_better_at_equal_risk.sum())
out["windows_better_at_equal_risk"] = {"count": n_b, "of": len(tab), "by_luck": round(float(binom.sf(n_b - 1, len(tab), 0.5)), 4)}
fall = tab.holding < -0.10
out["windows_mean_at_equal_risk"] = {f: {"falling windows (holding under -10 %)": round(float(tab[c][fall].mean()), 4),
                                         "other windows": round(float(tab[c][~fall].mean()), 4)}
                                     for f, c in (("v8", "v8_at_equal_risk"), ("variant", "variant_at_equal_risk"))}
print(f"variant better than v8 at equal risk in {n_b} of {len(tab)} windows (by luck {out['windows_better_at_equal_risk']['by_luck']})")

# --- contributions by box and side (w x r / N_d, N_d the coins with a portfolio return that day; in points) ---------
c = pd.concat([d.reset_index().assign(key=k) for k, d in books.items()], ignore_index=True).dropna(subset=["ret"])
n = c.groupby("day").coin.nunique()
for f, col in (("v8", "w_fixed"), ("variant", "w_day")):
    c[f] = 100 * c[col] * c.ret / c.day.map(n)
con = c.groupby("group")[["v8", "variant"]].sum()
con["coin_days"] = c.groupby("group").size()
con["v8_weight_mean"] = c.groupby("group").w_fixed.mean()
con["variant_weight_mean"] = c.groupby("group").w_day.mean()
con["capital_ratio"] = con.variant_weight_mean / con.v8_weight_mean
con.round(4).sort_values("variant", ascending=False).to_csv(HERE / "contributions.csv")
by_side = c.assign(s=np.where(c.side == "", "none", c.side)).groupby("s")[["v8", "variant"]].sum()
held = c[c.side != ""]
money = held.assign(e8=held.w_fixed * held.prev_position.abs(), ev=held.w_day * held.prev_position.abs()).groupby("side")[["e8", "ev"]].sum()
out["contributions_by_side_points"] = by_side.round(2).to_dict()
out["money_in_position_by_side"] = {s: {"v8": round(float(money.loc[s, "e8"]), 1), "variant": round(float(money.loc[s, "ev"]), 1),
                                        "ratio": round(float(money.loc[s, "ev"] / money.loc[s, "e8"]), 3)} for s in money.index}
print(con.round(3).sort_values("variant", ascending=False).to_string())
print("by side (points):", out["contributions_by_side_points"]); print("money in position by side (weight x |position| summed over coin-days):", out["money_in_position_by_side"])

# --- gross exposure per coin per day: the sum over strategies of weight x |position held during the day| -------------
ex = {}
for f, col in (("v8", "w_fixed"), ("variant", "w_day")):
    ex[f] = pd.concat([(d.prev_position.abs() * d[col]).rename(k) for k, d in books.items()], axis=1).sum(axis=1, min_count=1)
port_cd = cb.per_coin(W8, rows, up.COMMON)[0].index
E = pd.DataFrame({f: s.reindex(port_cd).fillna(0.0) for f, s in ex.items()})
out["gross_exposure_per_coin_day"] = {f: {"max": round(float(E[f].max()), 3), "mean": round(float(E[f].mean()), 4),
                                          "mean_when_in_a_position": round(float(E[f][E[f] > 1e-9].mean()), 4),
                                          "share_of_coin_days_above_1": round(float((E[f] > 1 + 1e-9).mean()), 4)} for f in E}
per_coin_ex = E.groupby(level="coin").agg(["max", "mean"]).round(4)
per_coin_ex.columns = [f"{a}_{b}" for a, b in per_coin_ex.columns]
per_coin_ex.to_csv(HERE / "exposure.csv")
print("gross exposure per coin-day:", out["gross_exposure_per_coin_day"])

# --- the resizes the variant adds (a coin changes regime under a held position): count and an estimated cost --------
rs = []
for k, d in books.items():
    d = d.reset_index().sort_values(["coin", "day"])
    g = d.groupby("coin")
    same = (np.sign(d.prev_position) == np.sign(g.prev_position.shift(1))) & (d.prev_position.abs() > 1e-9)
    dw_ = (d.w_day - g.w_day.shift(1)).abs()
    r = d[same & (dw_ > 1e-12)]
    rs.append(pd.DataFrame({"day": r.day, "coin": r.coin, "cost": COST * dw_[r.index] * r.prev_position.abs()}))
rs = pd.concat(rs)
cost_sum = rs.groupby("day").cost.sum()
cost_day = cost_sum / n.reindex(cost_sum.index)                  # as a contribution: per coin-day, over the day's coins
var_net = res["box of the day"]["day"].sub(cost_day.reindex(res["box of the day"]["day"].index).fillna(0.0))
sn = cb.stats(var_net); an = up.at_fall(var_net)
out["resizes"] = {"count": len(rs), "per_year": round(len(rs) / (len(res["v8 (fixed)"]["day"]) / 365), 1),
                  "cost_assumed_one_way": COST, "cost_points_per_year": round(float(cost_day.sum()) * 100 / (len(var_net) / 365), 3),
                  "variant_after_resize_cost": {"sharpe": sn["sharpe"], "yearly": sn["yearly"], "worst_fall": sn["worst_fall"],
                                                up.AT_FALL: an}}
print("resizes:", out["resizes"])

# --- the time split (BOX_RULES_TIME_TEST_RUN.md: windows 1-18 / 19 on): nothing is chosen on either half ------------
ts = {}
for half, sel in (("2016-2021 (windows 1-18)", lambda w: w <= SPLIT), ("2022 on (windows 19 on)", lambda w: w > SPLIT)):
    r = {}
    for name in FORMS:
        d = res[name]["day"]; wd = wday.reindex(d.index)
        part = d[sel(wd)]
        s = cb.stats(part); at = up.at_fall(part)
        r[name] = {"days": s["days"], "sharpe": s["sharpe"], "yearly": s["yearly"], "worst_fall": s["worst_fall"], up.AT_FALL: at,
                   "eq": (1 + part * at["scale"]).groupby(wd[sel(wd)].to_numpy()).prod() - 1}
    nb = int((r["box of the day"]["eq"] > r["v8 (fixed)"]["eq"] + 1e-12).sum()); nw = len(r["v8 (fixed)"]["eq"])
    ts[half] = {name: {k: v for k, v in x.items() if k != "eq"} for name, x in r.items()}
    ts[half]["variant_better_at_equal_risk"] = {"count": nb, "of": nw, "by_luck": round(float(binom.sf(nb - 1, nw, 0.5)), 4)}
    print(half, json.dumps(ts[half]))
out["time_split"] = ts

# --- the leak check, in code: the regime of day t from closes up to t only equals the record's ---------------------
rng = np.random.default_rng(0)
chk = {"days_checked": 0, "differing": 0}
for coin in ["BTCUSD", "ETHUSD", "XMRUSD", "ADAUSD", "DOGEUSD"]:
    close = R.bar_closes(coin, "1d", bx.DATA)
    full = R.coin_regime(close)
    for t in rng.choice(np.arange(500, len(close)), 40, replace=False):
        cut = R.coin_regime(close.iloc[: t + 1])
        chk["days_checked"] += 1
        chk["differing"] += int(cut.iloc[-1].tolist() != full.iloc[t].tolist())
# and the record's columns are the strategy's own filter: no position on a bar outside the idea's regime
inside = {"books_naming_a_regime": 0, "held_coin_days": 0, "held_outside_its_regime": 0}
for k in W8:
    reg = A.TB_book_regime(rows[k])
    if not reg:
        continue
    rec = STEPS / "04_backtest" / rows[k]["run"] / up.COMMON / "backtests" / rows[k]["id"]
    b = bx.coin_days(rec); b["regime"] = bx.day_regimes(b, rec, bx.DATA)
    h = b[b.position.abs() > 1e-9]
    inside["books_naming_a_regime"] += 1; inside["held_coin_days"] += len(h)
    inside["held_outside_its_regime"] += int(sum(not all(e in (x or "unknown").split() for e in reg.split()) for x in h.regime))
out["leak_check"] = {"regime_from_closes_up_to_t": chk, "positions_inside_the_records_regime": inside}
print("leak check:", out["leak_check"])

(HERE / "measures.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
