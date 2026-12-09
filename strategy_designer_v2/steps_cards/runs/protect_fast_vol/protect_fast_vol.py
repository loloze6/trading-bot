"""Protection, faster volatility (runs/PROTECT_FAST_VOL_RUN.md): every strategy of the live portfolio scales its position
on a coin by swing 60 / max(swing 10, swing 60) of the coin's daily returns at the previous close; the portfolio's
Calmar, worst fall at the factors, size, return at the accepted fall, Sharpe and deepest falls, with and without.
Sensitivity (reported, never chosen): swing 20 in place of swing 10.

    VENV_PYTHON protect_fast_vol.py [--account 538]

Writes in this folder: result.json, measures.csv, falls.csv.
The portfolio's arithmetic (`Book`, `closes`, `measures`) is imported from runs/rise_breaks/rise_breaks.py unchanged.
Why this cannot leak: the factor of day d reads daily closes of bars up to d-1 (shift by one day), decided before day
d's return; the setting is fixed in the card, not tuned.
"""
import argparse, json, sys
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "rise_breaks"))
import rise_breaks as rb  # noqa: E402  (also puts common/ and the helpers on the path)
import pinned  # noqa: E402

ACCEPTED = 0.40
FAST = {"protected (10 d / 60 d)": 10, "sensitivity (20 d / 60 d)": 20}
SLOW = 60


def factor(C, fast, slow=SLOW):
    """Per (day, coin) row of the book: swing slow / max(swing fast, swing slow), known at the previous close; 1 if missing."""
    r1 = C.pct_change(fill_method=None)
    sf = r1.rolling(fast, min_periods=fast).std().shift(1)
    ss = r1.rolling(slow, min_periods=slow).std().shift(1)
    return (ss / np.maximum(sf, ss)).where(sf.notna() & ss.notna()).fillna(1.0).clip(upper=1.0)


def as_K(B, f):
    s = f.stack(future_stack=True)
    s.index = pd.MultiIndex.from_arrays([s.index.get_level_values(0), s.index.get_level_values(1) + "USD"], names=["day", "coin"])
    k = s.reindex(B.R.index).fillna(1.0).to_numpy()
    return pd.DataFrame(np.repeat(k[:, None], B.R.shape[1], axis=1), index=B.R.index, columns=B.R.columns)


def at_the_factors(B, w0, K=None):
    """The portfolio as the sizing rule would size it (common/sizing.md, orchestration/combine/helper/sizing.py
    `factors`): coin factors and the correlation factor measured again on the (scaled) records, then the max drawdown
    factor 40 % / (2 x the worst fall at the factors). Returns the daily return at the accepted fall, the factors."""
    import coins as coin_rules
    import sizing as sz
    common = [c + "USD" for c in coin_rules.portfolio_group()]
    on = B.R.index.get_level_values("coin").isin(common)
    K = pd.DataFrame(1.0, index=B.R.index, columns=B.R.columns) if K is None else K
    R, P = (B.R * K)[on], (B.P * K)[on]
    ww = pd.Series(w0).reindex(R.columns).fillna(0.0)
    cols = R.columns[ww > 0]
    out = sz.factors(R[cols], P[cols], ww[cols], [c + "USD" for c in B.coins])
    ret = (R[cols] * ww[cols]).sum(axis=1, min_count=1).dropna()
    ret = ret[ret.index.get_level_values("coin").isin([c + "USD" for c in B.coins])]
    cf = pd.Series(out["coin_factor"]).reindex(ret.index.get_level_values("coin")).to_numpy()
    day = (ret * cf).groupby(level="day").mean() * out["correlation_factor"]
    mdd = ACCEPTED / (2 * out["worst_fall_at_the_factors"])
    return day * mdd, out


def sharpe(day):
    return round(float(day.mean() / day.std() * np.sqrt(365)), 3)


def falls(day, n=None):
    """Separate falls of the daily equity (peak to the next new high): peak day, trough day, depth; deepest first."""
    eq = (1 + day).cumprod()
    peak = eq.cummax()
    dd = 1 - eq / peak
    out, start = [], None
    for t, v in dd.items():
        if v > 0 and start is None:
            start = t
        if v == 0 and start is not None:
            seg = dd[start:t]
            out.append((seg.idxmax(), seg.max(), start))
            start = None
    if start is not None:
        seg = dd[start:]
        out.append((seg.idxmax(), seg.max(), start))
    rows = []
    for trough, depth, first in out:
        pk = eq[:first].index[-2] if len(eq[:first]) > 1 else first     # the last day at the high
        rows.append({"peak": pk.date(), "trough": trough.date(), "depth": round(float(depth), 4)})
    rows.sort(key=lambda r: -r["depth"])
    return rows[:n] if n else rows


def fall_over(day, peak, trough):
    eq = (1 + day[pd.Timestamp(peak):pd.Timestamp(trough)]).cumprod()
    return round(float((1 - eq / eq.cummax()).max()), 4)


def main(account):
    B = rb.Book(account)
    w0 = dict(B.weights)
    w = pd.Series(w0).reindex(B.R.columns).fillna(0.0)
    file_size = json.loads(rb.PORTFOLIO.read_text())["size"]
    base = B.daily(w0)
    ref = pd.read_csv(rb.DAILY, parse_dates=["day"]).set_index("day")["after measured costs"].dropna()
    j = ref.index.intersection(base.index)
    base_f = B.factors_fall(w0)
    res = {"portfolio": str(rb.PORTFOLIO.relative_to(rb.REPO)), "account": account, "file_size": file_size,
           "baseline_check": {"days": int(len(base)), "days_common": int(len(j)),
                              "max_abs_difference": float((base[j] - ref[j]).abs().max()),
                              "worst_fall_at_the_factors": base_f}}
    print(res["baseline_check"], flush=True)

    C = rb.closes(B.coins)
    held = (B.R.notna() & ((B.R != 0) | (B.P != 0)) & (w > 0)).any(axis=1)
    variants = {"baseline": None}
    for name, fast in FAST.items():
        variants[name] = as_K(B, factor(C, fast))
    days, rows = {}, []
    for name, K in variants.items():
        day = base if K is None else B.daily(w0, K)
        days[name] = day
        wf_all = base_f if K is None else B.factors_fall(w0, K)
        wf_22 = B.factors_fall(w0, K, rb.SPLIT)
        size = ACCEPTED / (2 * wf_all)
        acc, fx = at_the_factors(B, w0, K)
        row = {"variant": name, "worst fall at the factors, all years": wf_all, "worst fall at the factors, 2022-26": wf_22,
               "size that follows": round(size, 4)}
        for span, s in (("all years", day), ("2022-26", day[day.index >= rb.SPLIT])):
            m = rb.measures(s)
            row[f"calmar {span}"] = m["calmar"]
            row[f"yearly {span}"] = m["yearly"]
            row[f"deepest fall {span}"] = m["worst_fall"]
            row[f"sharpe {span}"] = sharpe(s)
            a_ = acc if span == "all years" else acc[acc.index >= rb.SPLIT]
            row[f"yearly at the accepted fall {span}"] = rb.measures(a_)["yearly"]
            row[f"deepest fall at the accepted fall {span}"] = rb.measures(a_)["worst_fall"]
        row["mean coin factor (re-measured)"] = round(float(np.mean(list(fx["coin_factor"].values()))), 4)
        row["correlation factor (re-measured)"] = fx["correlation_factor"]
        if K is None:
            row["share of held coin-days it acts"] = 0.0
            row["mean factor on held coin-days"] = 1.0
        else:
            k = K.iloc[:, 0][held]
            row["share of held coin-days it acts"] = round(float((k < 1).mean()), 3)
            row["mean factor on held coin-days"] = round(float(k.mean()), 3)
            row["share of portfolio days it acts on some held coin"] = round(float((k < 1).groupby(level="day").any().mean()), 3)
        rows.append(row)
        print(row, flush=True)
    res["variants"] = rows

    frows = []
    for i, f in enumerate(falls(days["baseline"], 5), 1):
        r = {"rank": i, "peak": f["peak"], "trough": f["trough"], "baseline": f["depth"]}
        for name in FAST:
            r[name + ", same dates"] = fall_over(days[name], f["peak"], f["trough"])
        frows.append(r)
    res["baseline_5_deepest_falls"] = frows
    for name in FAST:
        res[f"{name}: its own 5 deepest falls"] = falls(days[name], 5)
    print(json.dumps(frows, default=str), flush=True)

    pd.DataFrame(rows).to_csv(HERE / "measures.csv", index=False)
    pd.DataFrame(frows).to_csv(HERE / "falls.csv", index=False)
    (HERE / "result.json").write_text(json.dumps(res, indent=1, default=str) + "\n")


if __name__ == "__main__":
    pinned.ensure()
    a = argparse.ArgumentParser()
    a.add_argument("--account", type=float, default=538)
    a.add_argument("--python")
    x = a.parse_args()
    main(x.account)
