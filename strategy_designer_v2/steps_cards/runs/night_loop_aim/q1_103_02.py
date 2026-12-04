"""Q1: why v10 (v9 + 103-02) is no better at equal risk. Read only. Writes q1_103_02.json and q1_windows.csv."""
import json
from common_read import *
import analyse_portfolio as A

NEW = "loop20261203b_r02_run__103-02.g1.d1.b1_wide-day-lift-more-coins_1d"
BOX = "choppy calm long"
WEAK = [12, 18, 19, 21, 28, 30, 31]
res = {}

w9, w10 = weights_of("v9"), weights_of("v10")
res["weights_changed"] = {k: [w9.get(k), w10.get(k)] for k in set(w9) | set(w10) if w9.get(k) != w10.get(k)}

# (a) its box cells (v10 boxes.csv)
bxs = pd.read_csv(PORT / "v10" / "boxes.csv")
mine = bxs[bxs.key == NEW]
res["cells"] = mine[["regime", "box_side", "presence", "market", "return", "days", "in_boxes"]].to_dict("records")
res["return_in_boxes"] = float(mine.return_in_boxes.iloc[0]); res["days_held"] = int(mine.days_held.iloc[0])
v10b = version("v10")["books"]
mates = [b["key"] for b in v10b if BOX in b["boxes"] and b["key"] != NEW]
res["box_mates"] = len(mates)

# its record alone (weight 1) and its contribution in v10, by window
alone = A.weighted({NEW: (1.0, A.book_coin_days(ROWS[NEW]))})
contrib10 = pd.read_csv(ANA / "v10" / "contributions.csv.gz")
c_new = contrib10[contrib10.key == NEW].groupby("w").contribution.sum()
alone_w = alone.groupby("w").contribution.sum()
res["alone"] = {"sum_points": round(100 * float(alone.contribution.sum()), 2),
                "stats": stats(alone.groupby("day").contribution.sum())}
res["in_v10_points"] = round(100 * float(c_new.sum()), 2)
res["in_v10_points_weak"] = round(100 * float(c_new[c_new.index.isin(WEAK)].sum()), 2)
res["in_v10_by_box"] = (100 * contrib10[contrib10.key == NEW].groupby("group").contribution.sum()).round(2).to_dict()

# (b) rule 4's correlation with each box mate on the shared boxes' days
f_new = cb.coin_day_regimes(ROWS[NEW], "common")
boxes_of = {b["key"]: b["boxes"] for b in v10b}
corr = []
for k in mates:
    shared = set(boxes_of[k]) & set(boxes_of[NEW])
    regs = {s.rsplit(" ", 1)[0] for s in shared}
    n, c = cb.shared_days_correlation(f_new, cb.coin_day_regimes(ROWS[k], "common"), regs)
    corr.append({"mate": k, "weight_v10": w10[k], "shared_boxes": sorted(shared), "days": n, "corr_in_size": round(float(c), 3)})
# also with every other v10 book on the days of the choppy calm regime (for reading)
res["rule4"] = sorted(corr, key=lambda x: -x["corr_in_size"])

# (d) exposure: its coin-days in a position (position at the previous close), held by no v9 book
def held_cd(k):
    b = A.book_coin_days(ROWS[k])
    b = b[b.prev_position.abs() > 1e-9]
    return pd.MultiIndex.from_arrays([b.day, b.coin]), b
idx_new, bnew = held_cd(NEW)
others = None
for k in w9:
    i, _ = held_cd(k)
    others = i if others is None else others.union(i)
alone_cd = idx_new.difference(others)
bnew["alone"] = ~pd.MultiIndex.from_arrays([bnew.day, bnew.coin]).isin(others)
bnew["weak"] = bnew.w.isin(WEAK)
res["exposure"] = {"coin_days_held": int(len(idx_new)), "held_by_no_v9_book": int(len(alone_cd)),
                   "share_in_weak_windows": round(float(bnew.weak.mean()), 3),
                   "v10_share_of_coin_days_in_weak_windows": None,
                   "return_bps_on_coin_days_alone": round(1e4 * float(bnew[bnew.alone].ret.mean()), 1),
                   "return_bps_on_coin_days_shared": round(1e4 * float(bnew[~bnew.alone].ret.mean()), 1),
                   "by_group": bnew.groupby("regime").size().to_dict()}
cd10 = contrib10.groupby("w").coin_days.sum()

# (e) per window, v10 minus v9 at each version's own scale, and unscaled; the parts
d9, d10 = daily(w9), daily(w10)
k9, k10 = at_fall(d9)["scale"], at_fall(d10)["scale"]
wday = A.book_coin_days(ROWS[NEW])  # windows from the records
wd = wday_from(w10)
rows = []
for w in sorted(set(wd)):
    days = wd[wd == w].index
    a, b = d9.reindex(days).fillna(0), d10.reindex(days).fillna(0)
    rows.append({"w": w, "weak": w in WEAK, "v9_sum": 100 * a.sum(), "v10_sum": 100 * b.sum(),
                 "v9_scaled": 100 * k9 * a.sum(), "v10_scaled": 100 * k10 * b.sum(),
                 "new_contribution": 100 * float(c_new.get(w, 0.0)),
                 "v9_fall_scaled": up.worst_fall(k9 * a), "v10_fall_scaled": up.worst_fall(k10 * b)})
W = pd.DataFrame(rows)
W["diff_scaled"] = W.v10_scaled - W.v9_scaled; W["diff_sum"] = W.v10_sum - W.v9_sum
W.round(4).to_csv(OUT / "q1_windows.csv", index=False)
res["scales"] = {"v9": k9, "v10": k10}
res["sum_points"] = {"v9": round(100 * d9.sum(), 2), "v10": round(100 * d10.sum(), 2)}
res["sum_points_scaled"] = {"v9": round(100 * k9 * d9.sum(), 1), "v10": round(100 * k10 * d10.sum(), 1)}
res["windows_v10_better_scaled"] = int((W.diff_scaled > 0).sum()); res["windows"] = len(W)
res["worst_windows_scaled"] = W.nsmallest(5, "diff_scaled")[["w", "weak", "diff_scaled", "new_contribution"]].round(2).to_dict("records")
for n, d, k in (("v9", d9, k9), ("v10", d10, k10)):
    c = (1 + k * d).cumprod(); dd = 1 - c / c.cummax()
    res[f"worst_fall_{n}"] = {"fall": round(float(dd.max()), 4), "trough": str(dd.idxmax().date()),
                              "peak": str(c.loc[:dd.idxmax()].idxmax().date()), "unscaled": round(up.worst_fall(d), 4)}
    res[f"stats_{n}"] = stats(d)
# the drop's split: return part and risk part
res["unscaled_yearly"] = {"v9": stats(d9)["yearly"], "v10": stats(d10)["yearly"]}

# (f) the similarity register
reg = json.loads((cb.REG / "comparisons" / f"{NEW}.json").read_text())
res["register"] = {"nearest_relative": reg.get("nearest_relative"), "nearest_held": reg.get("nearest_held"),
                   "against_holding": reg.get("against_holding"), "parent": reg.get("parent")}
ot = [{"other": o["other"]["key"], "share_explained": round(o["share_explained"], 3), "who_leads": o["who_leads"],
       "left_t": round(o.get("what_is_left_t") or 0, 2)} for o in reg["others"] if o.get("comparable")]
res["register_in_v9"] = sorted([o for o in ot if o["other"] in w9], key=lambda x: -x["share_explained"])[:5]
json.dump(res, open(OUT / "q1_103_02.json", "w"), indent=1, default=str)
print(json.dumps({k: v for k, v in res.items() if k not in ("cells",)}, indent=1, default=str)[:6000])
