"""Q2: does a box's money left (v9's direction) predict that a strategy found there improves the portfolio?
(b) leave-one-in on v9: every candidate of v11 not in v9, added alone at its rule-5 weight (rules 2 and 4 not applied);
(c) each box's own benchmark (the need's full position), added to v9 at 0.1. Read only.
Writes q2_leave_one_in.csv, q2_box_benchmarks.csv, q2_summary.json."""
import json
import numpy as np
from common_read import *
import analyse_portfolio as A

rng = np.random.default_rng(20261203)
BASE = "v9"
w9 = weights_of(BASE)
p9 = version(BASE)
crowd9 = {}
for b in p9["books"]:
    for x in b["boxes"]:
        crowd9[x] = crowd9.get(x, 0) + 1
money = {f"{r['regime']} {r['side']}": r["score"] for r in json.loads((ANA / BASE / "direction.json").read_text())["table"]}
need = {f"{r['regime']} {r['side']}": r["need"] for r in json.loads((ANA / BASE / "direction.json").read_text())["table"]}
d9 = daily(w9)
wd = wday_from(w9)
split = wd[wd >= 19].index.min()                    # the first day of window 19 (the time split's second half)
y2018 = pd.Timestamp("2018-01-01")


def measures(d):
    first, second = d[d.index < split], d[d.index >= split]
    return {"yearly20": yearly_at_fall(d), "sharpe": stats(d)["sharpe"], "yearly": stats(d)["yearly"],
            "worst_fall": stats(d)["worst_fall"], "yearly20_from2018": yearly_at_fall(d[d.index >= y2018]),
            "yearly20_h1": yearly_at_fall(first), "yearly20_h2": yearly_at_fall(second),
            "sharpe_h1": stats(first)["sharpe"], "sharpe_h2": stats(second)["sharpe"]}


m9 = measures(d9)


def gain(m):
    return {f"gain_{k}": (None if m[k] is None or m9[k] is None else round(m[k] - m9[k], 4)) for k in m}


# (b) leave-one-in
cells = pd.read_csv(PORT / "v11" / "boxes.csv")
cands = version("v11")["candidates"]
rows = []
for k in cands:
    if k in w9 or ROWS.get(k) is None or cr(k) is None:
        continue
    mine = cells[(cells.key == k) & (cells.in_boxes == True)]  # noqa: E712
    if mine.empty:
        rows.append({"key": k, "why": "no box"}); continue
    bxs = [f"{p} {s}" for p, s in zip(mine.regime, mine.box_side)]
    pres = dict(zip(bxs, mine.presence))
    main = max(bxs, key=lambda b: pres[b])
    crowd = dict(crowd9)
    for b in bxs:
        crowd[b] = crowd.get(b, 0) + 1
    wts = {}
    for bk in p9["books"]:
        wts[bk["key"]] = 1 / max(crowd[x] for x in bk["boxes"])
    wts[k] = 1 / max(crowd[x] for x in bxs)
    d = daily(wts)
    m = measures(d)
    alone = cr(k).ret.groupby(level="day").mean().dropna()
    j = pd.concat([alone, d9], axis=1, join="inner").dropna()
    rows.append({"key": k, "main_box": main, "boxes": "; ".join(bxs), "weight": round(wts[k], 4),
                 "money_left_main": money.get(main), "need_main": need.get(main),
                 "money_left_mean": float(np.average([money[b] for b in bxs], weights=[pres[b] for b in bxs])),
                 "alone_sharpe": stats(alone)["sharpe"], "corr_with_v9": round(float(j.corr().iloc[0, 1]), 3),
                 "mean_return_in_boxes": float(mine.return_in_boxes.iloc[0]),
                 **{k2: v for k2, v in m.items()}, **gain(m)})
    print(len(rows), k[:60], rows[-1].get("gain_yearly20"), flush=True)
L = pd.DataFrame(rows)
L.to_csv(OUT / "q2_leave_one_in.csv", index=False)


def spearman(x, y):
    ok = x.notna() & y.notna()
    x, y = x[ok].rank(), y[ok].rank()
    r = float(np.corrcoef(x, y)[0, 1])
    perm = np.array([np.corrcoef(rng.permutation(x.to_numpy()), y.to_numpy())[0, 1] for _ in range(2000)])
    return {"n": int(ok.sum()), "rho": round(r, 3), "luck_one_sided_pos": round(float((perm >= r).mean()), 4),
            "luck_two_sided": round(float((np.abs(perm) >= abs(r)).mean()), 4)}


S = {"base": BASE, "base_measures": m9, "split_first_day_of_w19": str(split.date())}
Lb = L[L.main_box.notna()]
S["leave_one_in"] = {g: {"money_main": spearman(Lb.money_left_main, Lb[g]), "money_mean": spearman(Lb.money_left_mean, Lb[g]),
                         "alone_sharpe": spearman(Lb.alone_sharpe, Lb[g]), "corr_with_v9": spearman(Lb.corr_with_v9, Lb[g])}
                     for g in ["gain_yearly20", "gain_sharpe", "gain_yearly20_from2018", "gain_yearly20_h1", "gain_yearly20_h2",
                               "gain_sharpe_h1", "gain_sharpe_h2"]}
S["by_main_box"] = Lb.groupby("main_box").agg(n=("key", "size"), money_left=("money_left_main", "first"),
                                              mean_gain_yearly20=("gain_yearly20", "mean"), share_gain_pos=("gain_yearly20", lambda s: float((s > 0).mean())),
                                              mean_gain_sharpe=("gain_sharpe", "mean"), share_sharpe_pos=("gain_sharpe", lambda s: float((s > 0).mean())),
                                              mean_gain_from2018=("gain_yearly20_from2018", "mean")).round(4).sort_values("money_left", ascending=False).reset_index().to_dict("records")
S["leave_one_in_counts"] = {"candidates": len(L), "placed": len(Lb), "gain_yearly20_pos": int((Lb.gain_yearly20 > 0).sum()),
                            "gain_sharpe_pos": int((Lb.gain_sharpe > 0).sum()),
                            "gain_from2018_pos": int((Lb.gain_yearly20_from2018 > 0).sum())}

# (c) the boxes' own benchmarks: the need's full position, added to v9 at 0.1
c9 = A.contributions(w9, ROWS)
reg = c9.drop_duplicates(["coin", "day"]).set_index(["day", "coin"]).regime
hcd = up.holding_coin_days(w9, ROWS)                     # (day, coin) -> the coin's close-to-close return
reg = reg.reindex(hcd.index)
bench = []
for box in money:
    p, s = box.rsplit(" ", 1)
    sig = (1 if s == "long" else -1) * hcd.where(reg == p, 0.0).fillna(0.0)
    sig = sig.where(hcd.notna())
    d = daily(w9, extra={f"bench {box}": (0.1, sig)})
    m = measures(d)
    alone = sig.groupby(level="day").mean().dropna()
    j = pd.concat([alone, d9], axis=1, join="inner").dropna()
    beta = float(np.cov(j.iloc[:, 0], j.iloc[:, 1])[0, 1] / j.iloc[:, 1].var())
    resid = j.iloc[:, 0] - beta * j.iloc[:, 1]
    bench.append({"box": box, "need": need[box], "money_left": money[box], "alone_sharpe": stats(alone)["sharpe"],
                  "corr_with_v9": round(float(j.corr().iloc[0, 1]), 3), "beta_on_v9": round(beta, 3),
                  "residual_ir": round(float(resid.mean() / resid.std() * np.sqrt(365)), 3),
                  **m, **gain(m)})
    print(box, bench[-1]["gain_yearly20"], bench[-1]["gain_sharpe"], flush=True)
B = pd.DataFrame(bench).sort_values("money_left", ascending=False)
B.to_csv(OUT / "q2_box_benchmarks.csv", index=False)
S["box_benchmarks"] = {g: spearman(B.money_left, B[g]) for g in ["gain_yearly20", "gain_sharpe", "gain_yearly20_from2018",
                                                                   "gain_yearly20_h1", "gain_yearly20_h2"]}
S["box_benchmarks_long_only"] = {g: spearman(B[B.box.str.endswith("long")].money_left, B[B.box.str.endswith("long")][g])
                                 for g in ["gain_yearly20", "gain_sharpe"]}
json.dump(S, open(OUT / "q2_summary.json", "w"), indent=1, default=str)
print(json.dumps(S, indent=1, default=str)[:8000])
