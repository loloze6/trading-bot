"""Q2 (b'), out of sample: the box scores read on the first half (windows 1-18) only, judged by the leave-one-in gains of
the candidates on the second half (windows 19-32). Two scores, each read per box on the first half:
- money left (the direction's: need minus supply, points), as in force;
- the box benchmark's residual information ratio against v9 (the box's full position, its daily return regressed on
  the portfolio's, the residual's mean over its standard deviation, yearly): the standard "what the portfolio lacks at
  equal risk" (an addition raises the Sharpe when its own Sharpe exceeds its correlation times the portfolio's).
Also the candidate's own correlation with v9 on the first half. Read only. Writes q2b_out_of_sample.json."""
import json
import numpy as np
from common_read import *
import analyse_portfolio as A

rng = np.random.default_rng(7)
w9 = weights_of("v9")
d9 = daily(w9)
wd = wday_from(w9)
split = wd[wd >= 19].index.min()
c9 = A.contributions(w9, ROWS)
reg = c9.drop_duplicates(["coin", "day"]).set_index(["day", "coin"]).regime
hcd = up.holding_coin_days(w9, ROWS)
reg = reg.reindex(hcd.index)
n_d = c9.groupby("day").coin.nunique()
day_of = hcd.index.get_level_values("day")
h1 = day_of < split


def box_scores(mask_days):
    out = {}
    for p in ["rising calm", "rising agitated", "choppy calm", "choppy agitated", "falling calm", "falling agitated"]:
        for s in ["long", "short"]:
            sg = 1 if s == "long" else -1
            sig = (sg * hcd.where(reg == p, 0.0)).where(hcd.notna())
            m = mask_days(sig.index.get_level_values("day"))
            sig = sig[m]
            need = 100 * float((sig / pd.Series(sig.index.get_level_values("day")).map(n_d).to_numpy()).sum())
            cc = c9[(c9.group == f"{p} {s}") & mask_days(pd.DatetimeIndex(c9.day))]
            supply = 100 * float(cc.contribution.sum())
            b = sig.groupby(level="day").mean().dropna()
            j = pd.concat([b, d9], axis=1, join="inner").dropna()
            beta = float(np.cov(j.iloc[:, 0], j.iloc[:, 1])[0, 1] / j.iloc[:, 1].var())
            r = j.iloc[:, 0] - beta * j.iloc[:, 1]
            out[f"{p} {s}"] = {"money_left": round(need - supply, 2), "residual_ir": round(float(r.mean() / r.std() * np.sqrt(365)), 3),
                               "bench_sharpe": stats(b)["sharpe"], "corr": round(float(j.corr().iloc[0, 1]), 3)}
    return out


first = box_scores(lambda d: np.asarray(d < split))
second = box_scores(lambda d: np.asarray(d >= split))
L = pd.read_csv(OUT / "q2_leave_one_in.csv")
L["money_h1"] = L.main_box.map({k: v["money_left"] for k, v in first.items()})
L["rir_h1"] = L.main_box.map({k: v["residual_ir"] for k, v in first.items()})
corr_h1 = {}
for k in L.key:
    a = cr(k).ret.groupby(level="day").mean().dropna()
    j = pd.concat([a, d9], axis=1, join="inner").dropna()
    j = j[j.index < split]
    corr_h1[k] = float(j.corr().iloc[0, 1]) if len(j) > 30 else np.nan
L["corr_h1"] = L.key.map(corr_h1)


def spearman(x, y):
    ok = x.notna() & y.notna()
    x, y = x[ok].rank(), y[ok].rank()
    r = float(np.corrcoef(x, y)[0, 1])
    perm = np.array([np.corrcoef(rng.permutation(x.to_numpy()), y.to_numpy())[0, 1] for _ in range(2000)])
    return {"n": int(ok.sum()), "rho": round(r, 3), "luck_one_sided": round(float((perm >= r).mean() if r > 0 else (perm <= r).mean()), 4)}


res = {"split": str(split.date()), "boxes_first_half": first, "boxes_second_half": second,
       "box_rank_stability": {"money_left": spearman(pd.Series({k: v["money_left"] for k, v in first.items()}),
                                                     pd.Series({k: v["money_left"] for k, v in second.items()})),
                              "residual_ir": spearman(pd.Series({k: v["residual_ir"] for k, v in first.items()}),
                                                      pd.Series({k: v["residual_ir"] for k, v in second.items()}))},
       "predict_h2": {}}
for g in ["gain_yearly20_h2", "gain_sharpe_h2"]:
    res["predict_h2"][g] = {"money_left_h1": spearman(L.money_h1, L[g]), "residual_ir_h1": spearman(L.rir_h1, L[g]),
                            "minus_corr_h1": spearman(-L.corr_h1, L[g])}
json.dump(res, open(OUT / "q2b_out_of_sample.json", "w"), indent=1)
print(json.dumps(res, indent=1)[:6000])
