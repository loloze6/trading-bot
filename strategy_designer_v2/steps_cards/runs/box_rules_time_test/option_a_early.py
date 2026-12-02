"""Option B, approximation (operator, 2026-12-02): each strategy trades only in the boxes where it earned, the boxes
chosen on 2016-2021 only (windows 1 to 18), measured on 2022 onwards (windows 19+). Approximation: a strategy's return
on a coin-day outside its allowed boxes is set to 0 (its trades are not re-simulated). The box of a coin-day = the
coin's regime at the previous close (unknown regime counted as its own box) x the side of the position held then.
Compared, on 2022+, with the same strategies and weights unmasked ("proven real" portfolio) and with option A."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import binom
STEPS = Path("/home/user/trading-bot/strategy_designer_v2/steps_cards")
for p in ("orchestration/combine/helper", "orchestration/portfolio_analysis/helper"):
    sys.path.insert(0, str(STEPS / p))
import update as up, combine as cb, analyse_portfolio as A
books = json.loads((cb.REG / "books.json").read_text()); rows = {r["key"]: r for r in books}
keys = json.loads((STEPS / "orchestration/combine/portfolios/v7/portfolio.json").read_text())["candidates"]
ans = {k: json.loads((STEPS / "orchestration/common_record" / rows[k]["run"] / f"{rows[k]['id']}.json").read_text()) for k in keys}
real = [k for k in keys if (ans[k].get("step5") or {}).get("status") == "confirmed"]
C = up.cells(rows, keys); ib = C[C.in_boxes]
every = set(ib.groupby("key")["return"].apply(lambda x: bool((x > 0).all())).loc[lambda x: x].index)
_, W_real, _, _, _ = up.select(real, rows, c=C)
_, W_A, _, _, _ = up.select([k for k in real if k in every], rows, c=C)
# option A with its box check read on 2016-2021 only (each placed box's mean return on its held coin-days of windows 1-18)
def every_early(k):
    b = A.book_coin_days(rows[k]); b = b[(b.w <= 18) & (b.prev_position.abs() > 1e-9) & b.regime.notna()]
    side = np.where(b.prev_position > 0, "long", "short")
    m = b.assign(box=b.regime + " " + side).groupby("box").ret.mean()
    placed = [f"{p} {s}" for p, s in zip(ib[ib.key == k].regime, ib[ib.key == k].box_side)]
    return all((m.get(x) is None) or (m.get(x) > 0) for x in placed)
early = [k for k in real if every_early(k)]
print("proven real:", len(real), "| earn in every box, whole period:", sum(k in every for k in real), "| on 2016-2021:", len(early))
_, W_Ae, _, _, _ = up.select(early, rows, c=C)
EXPLORE = 18
def coin_days(k):
    b = A.book_coin_days(rows[k]).copy()
    side = np.where(b.prev_position > 1e-9, "long", np.where(b.prev_position < -1e-9, "short", None))
    b["box"] = [f"{r if isinstance(r, str) else 'unknown'} {s}" if s else None for r, s in zip(b.regime, side)]
    return b
def portfolio(W, mask):
    parts = []
    for k, w in W.items():
        b = coin_days(k)
        if mask:
            e = b[(b.w <= EXPLORE) & b.box.notna()]
            m = e.groupby("box").ret.mean()
            allowed = set(m[m > 0].index)
            seen = set(m.index)
            keep = b.box.isna() | b.box.isin(allowed) | ~b.box.isin(seen)   # a box never seen before 2022: unchanged
            b.loc[~keep, "ret"] = 0.0
        parts.append(b.set_index(["day", "coin"]).ret.rename(k) * w)
    R = pd.concat(parts, axis=1).sum(axis=1, min_count=1).dropna()
    d = R.groupby(level="day").mean()
    wday = pd.concat([coin_days(k)[["day", "w"]] for k in W]).drop_duplicates("day").set_index("day").w
    return d, wday.reindex(d.index)
out = {}
for name, W, mask in (("proven real", W_real, False), ("option B on proven real", W_real, True), ("option A", W_A, False), ("option A, boxes read on 2016-2021", W_Ae, False)):
    d, wd = portfolio(W, mask)
    late = d[wd >= EXPLORE + 1]
    s = cb.stats(late); a = up.at_fall(late)
    eq = (1 + late * a["scale"]).groupby(wd[wd >= EXPLORE + 1].to_numpy()).prod() - 1
    out[name] = eq
    print(f"{name}: 2022+ days {len(late)}; Sharpe {s['sharpe']:.2f}; yearly {s['yearly']:+.1%}; worst fall {s['worst_fall']:.1%}; at a 20 % fall {a['yearly']:+.1%}")
base = out["proven real"]
for n in ("option B on proven real", "option A", "option A, boxes read on 2016-2021"):
    b = int((out[n] > base + 1e-12).sum()); print(f"{n} beats 'proven real' in {b} of {len(base)} windows from 2022 (by luck: {binom.sf(b-1, len(base), 0.5):.3f})")
