"""Q1 (e): the worst fall at equal risk, v9 against v10: which days, which books moved it. Read only."""
import json
from common_read import *
import analyse_portfolio as A
NEW = "loop20261203b_r02_run__103-02.g1.d1.b1_wide-day-lift-more-coins_1d"
w9, w10 = weights_of("v9"), weights_of("v10")
d9, d10 = daily(w9), daily(w10)
c10 = A.contributions(w10, ROWS); c9 = A.contributions(w9, ROWS)
out = {}
for name, a, b in (("v10_fall", "2017-01-04", "2017-01-11"), ("v9_fall", "2017-03-16", "2017-03-18")):
    days = pd.date_range(a, b)[1:]
    x = c10[c10.day.isin(days)]; y = c9[c9.day.isin(days)]
    out[name] = {"v9_chained": float((1 + d9.reindex(days).fillna(0)).prod() - 1),
                 "v10_chained": float((1 + d10.reindex(days).fillna(0)).prod() - 1),
                 "new_points": round(100 * float(x[x.key == NEW].contribution.sum()), 3),
                 "new_coin_days": int((x.key == NEW).sum()),
                 "coins_per_day_v9": {str(k.date()): int(v) for k, v in y.groupby("day").coin.nunique().items()},
                 "coins_per_day_v10": {str(k.date()): int(v) for k, v in x.groupby("day").coin.nunique().items()},
                 "by_book_v10_minus_v9": ((100 * x.groupby("key").contribution.sum()).sub(100 * y.groupby("key").contribution.sum(), fill_value=0)).round(3).to_dict(),
                 "new_by_coin": (100 * x[x.key == NEW].groupby("coin").contribution.sum()).round(3).to_dict()}
# the same fall without 103-02 but with v10's weights for the others (the reweighting alone)
w_rw = {k: v for k, v in w10.items() if k != NEW}
d_rw = daily(w_rw)
out["reweight_only"] = {"at_fall": at_fall(d_rw), "stats": stats(d_rw)}
# 103-02 added with v9's weights untouched (no reweighting)
w_add = dict(w9); w_add[NEW] = 0.1
d_add = daily(w_add)
out["add_without_reweight"] = {"at_fall": at_fall(d_add), "stats": stats(d_add)}
out["v9"] = {"at_fall": at_fall(d9)}; out["v10"] = {"at_fall": at_fall(d10)}
# the fall measured without its first year (2016-2017): is the equal-risk ranking a single-episode effect?
for n, d in (("v9", d9), ("v10", d10), ("reweight_only", d_rw), ("add_without_reweight", d_add)):
    out.setdefault("from_2018", {})[n] = at_fall(d[d.index >= "2018-01-01"])
    out.setdefault("worst_falls_top5", {})[n] = None
# the 5 deepest falls of each (unscaled), to see whether the ranking rests on one episode
def falls(d, n=5):
    c = (1 + d).cumprod(); peak = c.cummax(); dd = 1 - c / peak
    res, used = [], pd.Series(False, index=d.index)
    grp = (dd == 0).cumsum()
    for g, s in dd.groupby(grp):
        if s.max() > 0:
            res.append({"trough": str(s.idxmax().date()), "fall": round(float(s.max()), 4)})
    return sorted(res, key=lambda x: -x["fall"])[:n]
out["worst_falls_top5"] = {"v9": falls(d9), "v10": falls(d10)}
json.dump(out, open(OUT / "q1_fall.json", "w"), indent=1, default=str)
print(json.dumps(out, indent=1, default=str)[:5000])
