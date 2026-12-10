"""Strategy traits, step (a) (runs/STRATEGY_TRAITS_RUN.md): the loss traits split into how often (days in a position)
and how much when in (per day in a position, per unit of position held), their stability from 2016-2021 to 2022-2026,
and whether they tell each strategy's share of the live portfolio's falls on the other period.
Why this cannot leak: finished records and daily closes; each measure is read on one period and set against the other.
    VENV exposure.py        (writes exposure.csv beside it; 4 processes)"""
import sys, json, warnings
from pathlib import Path
from multiprocessing import Pool
warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
ST = HERE.parents[1]
sys.path[:0] = [str(ST / "common"), str(ST / "reasoning/judge/helper")]
import numpy as np, pandas as pd
CUT = pd.Timestamp("2022-01-01")


def fall_days(d, n=3):
    import portfolio_book as pb
    m = pd.Series(False, index=d.index)
    for f in pb.falls(d, n):
        m |= (d.index > pd.Timestamp(f["peak"])) & (d.index <= pd.Timestamp(f["trough"]))
    return m


def chunk(keys):
    import portfolio_book as pb, judge as jg
    B = pb.Book(538.0, pb.LIVE)
    held = dict(B.weights)
    for k in keys:
        if k not in B.R.columns:
            jg.join_candidate(B, k)
    ret = pb.closes(B.coins).pct_change(fill_method=None)
    mk = ret.mean(axis=1)                                             # the market's move that day (equal weight)
    x = ret.stack(); x.index.names = ["day", "coin"]
    x.index = x.index.set_levels([x.index.levels[0], x.index.levels[1] + "USD"])
    rows = []
    for k in keys:
        r = {"key": k, "held": k in held}
        R, P = B.R[k], B.P[k]
        on = R.notna()
        with_k = B.daily({**held, k: held.get(k, 0.1)})
        rest = B.daily({q: v for q, v in held.items() if q != k})
        c = (with_k - rest.reindex(with_k.index).fillna(0))           # its part of the portfolio's daily return
        for p, sel in (("16_21", lambda i: i < CUT), ("22_26", lambda i: i >= CUT)):
            day = R.index.get_level_values("day")
            o = on & sel(day); h = o & (P != 0)
            r[f"{p}|HOW OFTEN: days in a position %"] = h[o].mean() * 100 if o.any() else np.nan
            if h.sum() >= 30:
                u = (R[h] / P[h].abs())                                # return per unit of position, on days held
                q = u.quantile(0.05)
                r[f"{p}|HOW MUCH: mean of its worst 5% days held, per unit"] = u[u <= q].mean()
                dh = u.index.get_level_values("day")
                m_on = mk.reindex(dh).to_numpy()
                worst = m_on <= np.nanquantile(mk[sel(mk.index)], 0.10)
                r[f"{p}|HOW MUCH: mean on the market's worst 10% days, held, per unit"] = u[worst].mean() if worst.any() else np.nan
                dn = m_on < 0
                r[f"{p}|HOW MUCH: downside capture when held"] = u[dn].mean() / np.nanmean(m_on[dn]) if dn.any() else np.nan
            d = with_k[sel(with_k.index)]
            fm = fall_days(d)
            loss = d[fm].sum()
            r[f"{p}|TARGET: its share of the portfolio's 3 deepest falls"] = c.reindex(d.index)[fm].sum() / loss if loss else np.nan
        rows.append(r)
    return rows


if __name__ == "__main__":
    import pinned
    pinned.ensure()
    cands = json.load(open(ST / "orchestration/combine/portfolios/v8/portfolio.json"))["candidates"]
    with Pool(4) as pool:
        rows = [r for part in pool.map(chunk, [cands[i::4] for i in range(4)]) for r in part]
    pd.DataFrame(rows).set_index("key").to_csv(HERE / "exposure.csv")
    print("done", len(rows))
