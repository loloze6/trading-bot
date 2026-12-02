"""Box pieces (operator, 2026-12-02; run file: runs/BOX_PIECES_PICTURE_RUN.md). Each "proven real" strategy (step 5
confirmed on its common record; 101 of v7's 122) is cut into one piece per box (the coin's regime at the previous close,
unknown as its own box, x the side held at that close). A piece's return on a coin-day: the strategy's return there when
the coin-day is in the piece's box, 0 otherwise (an approximation: trades not re-simulated). The pieces compete under
the portfolio's rules: admission (mean return on its box's held coin-days above 0), rule 4 between pieces of one box
(on that box's days: the coin-days whose regime is the box's, daily mean over coins; 0.6, at least 365 days in common;
brief order), rule 5 (1 / the pieces admitted in the box). Every choice read on windows 1 to 18 (2016-2021); the result
on windows 19+ (2022 onwards). For information, the same chosen on all 32 windows. Compared with the base "proven
real", option A read on 2016-2021 and option B (logic of runs/box_rules_time_test/).
Why this cannot leak: finished records read after the fact; each coin-day's box uses the regime at the previous close
and the position held then; choices read windows 1 to 18 only (except the all-window variant, labelled not fair).

  VENV_PYTHON topics/57_review/box_pieces/box_pieces.py  (writes beside itself: results.json, pieces.csv, windows.csv)
"""
import json, sys, pickle
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import binom

STEPS = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
for p in ("orchestration/combine/helper", "orchestration/portfolio_analysis/helper"):
    sys.path.insert(0, str(STEPS / p))
import update as up, combine as cb, analyse_portfolio as A  # noqa: E402

EXPLORE, LAST = 18, 32
books = json.loads((cb.REG / "books.json").read_text()); rows = {r["key"]: r for r in books}
keys = json.loads((STEPS / "orchestration/combine/portfolios/v7/portfolio.json").read_text())["candidates"]
ans = {k: json.loads((STEPS / "orchestration/common_record" / rows[k]["run"] / f"{rows[k]['id']}.json").read_text()) for k in keys}
real = [k for k in keys if (ans[k].get("step5") or {}).get("status") == "confirmed"]

CACHE = Path(sys.argv[1]) if len(sys.argv) > 1 else None
_cd = pickle.loads(CACHE.read_bytes()) if CACHE and CACHE.exists() else {}
def coin_days(k):
    """A strategy's coin-days (book_coin_days) with its box: '<regime or unknown> <long|short>', None when flat."""
    if k not in _cd:
        b = A.book_coin_days(rows[k]).copy()
        side = np.where(b.prev_position > 1e-9, "long", np.where(b.prev_position < -1e-9, "short", None))
        b["regime"] = [r if isinstance(r, str) else "unknown" for r in b.regime]
        b["box"] = [f"{r} {s}" if s else None for r, s in zip(b.regime, side)]
        _cd[k] = b[["day", "coin", "w", "ret", "regime", "box"]].reset_index(drop=True)
    return _cd[k]
for k in keys:
    coin_days(k)
if CACHE and not CACHE.exists():
    CACHE.write_bytes(pickle.dumps(_cd))

# ---- the base, option A (2016-2021), option B: as in runs/box_rules_time_test/ ----
C = up.cells(rows, keys); ib = C[C.in_boxes]
_, W_real, _, _, _ = up.select(real, rows, c=C)
def every_early(k):
    b = A.book_coin_days(rows[k]); b = b[(b.w <= EXPLORE) & (b.prev_position.abs() > 1e-9) & b.regime.notna()]
    side = np.where(b.prev_position > 0, "long", "short")
    m = b.assign(box=b.regime + " " + side).groupby("box").ret.mean()
    placed = [f"{p} {s}" for p, s in zip(ib[ib.key == k].regime, ib[ib.key == k].box_side)]
    return all((m.get(x) is None) or (m.get(x) > 0) for x in placed)
_, W_Ae, _, _, _ = up.select([k for k in real if every_early(k)], rows, c=C)

def series(parts):
    """Rule 6: per coin-day the weighted sum of the parts' returns, the mean over the day's coins; the day's window."""
    R = pd.concat([p for p, _ in parts], axis=1).sum(axis=1, min_count=1).dropna()
    d = R.groupby(level="day").mean()
    wday = pd.concat([coin_days(k)[["day", "w"]] for _, k in parts]).drop_duplicates("day").set_index("day").w
    return d, wday.reindex(d.index)

def whole(W, mask_B=False):
    parts = []
    for k, w in W.items():
        b = coin_days(k).copy()
        if mask_B:
            e = b[(b.w <= EXPLORE) & b.box.notna()]; m = e.groupby("box").ret.mean()
            keep = b.box.isna() | b.box.isin(set(m[m > 0].index)) | ~b.box.isin(set(m.index))
            b.loc[~keep, "ret"] = 0.0
        parts.append((b.set_index(["day", "coin"]).ret.rename(k) * w, k))
    return series(parts)

# ---- the pieces ----
def box_days_series(k, box, last):
    """A piece's daily return on the days of its box (regime.md, 'the days of a shared box'): the strategy's coin-days
    whose regime is the box's regime, windows up to `last`, mean over the day's coins."""
    b = coin_days(k); reg = box.rsplit(" ", 1)[0]
    b = b[(b.w <= last) & (b.regime == reg)]
    return b.groupby("day").ret.mean()

def pieces(last):
    """Admission, rule 4 and rule 5 on windows 1..last: {(key, box): weight}, and a table of every piece."""
    tab = []
    for k in real:
        b = coin_days(k); e = b[(b.w <= last) & b.box.notna()]
        held = len(e)
        for box, g in e.groupby("box"):
            tab.append({"key": k, "box": box, "days": len(g), "share_of_held": len(g) / held, "mean_ret": g.ret.mean(),
                        "admitted": bool(g.ret.mean() > 0)})
    tab = pd.DataFrame(tab)
    order = {k: (rows[k].get("made_utc", ""), k) for k in real}
    chosen, related_out = {}, []
    ser = {}
    for box, g in tab[tab.admitted].groupby("box"):
        inn = []
        for k in sorted(g.key, key=lambda k: order[k]):
            sk = ser.setdefault((k, box), box_days_series(k, box, last))
            clash = None
            for o in inn:
                so = ser[(o, box)]
                j = pd.concat([sk, so], axis=1, join="inner").dropna()
                if len(j) >= cb.MIN_DAYS and abs(j.corr().iloc[0, 1]) >= cb.RELATED:
                    clash = o; break
            if clash:
                related_out.append((k, box, clash))
            else:
                inn.append(k)
        for k in inn:
            chosen[(k, box)] = 1 / len(inn)
    tab["kept"] = [(k, b) in chosen for k, b in zip(tab.key, tab.box)]
    tab["weight"] = [chosen.get((k, b), 0.0) for k, b in zip(tab.key, tab.box)]
    return chosen, tab, related_out

def pieces_series(chosen):
    by_k = {}
    for (k, box), w in chosen.items():
        by_k.setdefault(k, {})[box] = w
    parts = []
    for k, bw in by_k.items():
        b = coin_days(k)
        wt = b.box.map(bw).fillna(0.0).to_numpy()
        parts.append((pd.Series(b.ret.to_numpy() * wt, index=pd.MultiIndex.from_arrays([b.day, b.coin])).rename(k), k))
    return series(parts)

# ---- measures on 2022+ ----
hold = up.holding_coin_days(W_real, rows).groupby(level="day").mean().dropna()
def measure(d, wd, lo=EXPLORE + 1):
    late = d[wd >= lo]; wl = wd[wd >= lo]
    s = cb.stats(late); a = up.at_fall(late)
    eq = (1 + late * a["scale"]).groupby(wl.to_numpy()).prod() - 1
    return {"days": s["days"], "sharpe": s["sharpe"], "yearly": s["yearly"], "worst_fall": s["worst_fall"],
            "at_20pct_fall": a["yearly"], "scale": a["scale"]}, eq

V = {"proven real (base)": whole(W_real), "option B (boxes from 2016-2021)": whole(W_real, True),
     "option A (every box read on 2016-2021)": whole(W_Ae)}
ch_fair, tab_fair, rel_fair = pieces(EXPLORE)
ch_all, tab_all, rel_all = pieces(LAST)
V["pieces, chosen on 2016-2021 (fair)"] = pieces_series(ch_fair)
V["pieces, chosen on all 32 windows (not fair)"] = pieces_series(ch_all)
d0, wd0 = V["proven real (base)"]
hw = (1 + hold.reindex(d0.index)).groupby(wd0.to_numpy()).prod() - 1
hw = hw[hw.index >= EXPLORE + 1]
falling = hw < -0.10
res, eqs = {}, {}
for n, (d, wd) in V.items():
    m, eq = measure(d, wd); eqs[n] = eq; res[n] = m
base = eqs["proven real (base)"]
for n, m in res.items():
    eq = eqs[n]
    if n != "proven real (base)":
        b = int((eq > base + 1e-12).sum())
        m["beats_base_windows"] = f"{b} of {len(base)}"; m["luck"] = round(float(binom.sf(b - 1, len(base), 0.5)), 3)
    m["equal_risk_falling_windows_mean"] = round(float(eq[falling.reindex(eq.index).values].mean()), 4)
    m["equal_risk_other_windows_mean"] = round(float(eq[~falling.reindex(eq.index).values].mean()), 4)

def describe(chosen, tab, rel):
    ks = {k for k, _ in chosen}
    per_k = pd.Series([k for k, _ in chosen]).value_counts()
    boxes = pd.Series([b for _, b in chosen]).value_counts().to_dict()
    cand = tab.groupby("box").size().to_dict(); adm = tab[tab.admitted].groupby("box").size().to_dict()
    return {"pieces_candidate": len(tab), "pieces_earning": int(tab.admitted.sum()), "related_out": len(rel),
            "pieces_kept": len(chosen), "strategies_used": len(ks), "strategies_in_one_box": int((per_k == 1).sum()),
            "strategies_all_pieces_kept": int(sum(1 for k in ks if tab[(tab.key == k)].kept.all())),
            "kept_under_10pct_of_held": int(tab[tab.kept & (tab.share_of_held < 0.10)].shape[0]),
            "by_box": {b: {"candidates": cand.get(b, 0), "earning": adm.get(b, 0), "kept": boxes.get(b, 0)} for b in sorted(cand)}}
res["_pieces_fair"] = describe(ch_fair, tab_fair, rel_fair)
res["_pieces_all"] = describe(ch_all, tab_all, rel_all)
# carry across time: of the pieces earning on 2016-2021, how many earn on 2022+ (and of those losing)
late = []
for k in real:
    b = coin_days(k); e = b[(b.w > EXPLORE) & b.box.notna()]
    for box, g in e.groupby("box"):
        late.append({"key": k, "box": box, "late_mean": g.ret.mean(), "late_days": len(g)})
tl = tab_fair.merge(pd.DataFrame(late), on=["key", "box"], how="left")
x = tl.dropna(subset=["late_mean"])
res["_carry"] = {"pieces_with_both_periods": len(x),
                 "earning_before_and_after": int(((x.mean_ret > 0) & (x.late_mean > 0)).sum()),
                 "earning_before_losing_after": int(((x.mean_ret > 0) & (x.late_mean <= 0)).sum()),
                 "losing_before_earning_after": int(((x.mean_ret <= 0) & (x.late_mean > 0)).sum()),
                 "losing_before_and_after": int(((x.mean_ret <= 0) & (x.late_mean <= 0)).sum()),
                 "rank_correlation_before_after": round(float(x[["mean_ret", "late_mean"]].corr("spearman").iloc[0, 1]), 3),
                 "unknown_share_of_held_coin_days_2022plus": round(float(sum((coin_days(k).w > EXPLORE).mul(coin_days(k).box.fillna("").str.startswith("unknown")).sum() for k in real) / sum(((coin_days(k).w > EXPLORE) & coin_days(k).box.notna()).sum() for k in real)), 4)}
res["_falling_windows"] = {int(w): round(float(v), 4) for w, v in hw[falling].items()}
(OUT / "results.json").write_text(json.dumps(res, indent=1))
tl.drop(columns=["key"]).assign(key=tl.key.str[:90]).to_csv(OUT / "pieces.csv", index=False)
pd.DataFrame({**{n: e for n, e in eqs.items()}, "holding": hw}).round(4).to_csv(OUT / "windows.csv", index_label="window")
for n, m in res.items():
    print(n, json.dumps(m))
