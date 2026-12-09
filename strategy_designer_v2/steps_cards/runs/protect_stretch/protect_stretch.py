"""Protect a stretched rise (runs/PROTECT_STRETCH_RUN.md): the live portfolio with every strategy's position halved
while its coin is stretched in the position's direction (long and stretch > +2, short and stretch < -2, the stretch
being the Bollinger measure at the previous close), against no protection. Sensitivity: +-1.5, reported only.

    VENV_PYTHON protect_stretch.py [--account 538]

Writes in this folder: result.json, measures.csv, falls.csv.
The live portfolio's arithmetic is `Book` of runs/rise_breaks/rise_breaks.py (imported, unchanged): a scale per
(coin-day, strategy), the trade a change of scale makes charged at the measured cost.
Why this cannot leak: the stretch of day d is computed from closes of bars up to d-1 (shifted one day; Kraken daily
bars are labelled by their open and close at 23:59:59 UTC), the position it reads is the record's position at that
same close, and the scale is decided before day d's return. Nothing is fitted.
"""
import argparse, json, sys
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "rise_breaks"))
import rise_breaks as rb  # noqa: E402  (sets the paths, imports pinned)

SPLIT = rb.SPLIT
SCALE = 0.5
SETTINGS = {"stretch 2 (the protection)": 2.0, "stretch 1.5 (sensitivity)": 1.5}
FILE_SIZE = json.loads(rb.PORTFOLIO.read_text())["size"]
ACCEPTED = 0.40


def stretch(C):
    """Per day d (row) and coin: (close - mean of the last 20 closes) / their population std, at the close of bar d-1."""
    mean = C.rolling(20, min_periods=20).mean()
    std = C.rolling(20, min_periods=20).std(ddof=0)
    return ((C - mean) / std.replace(0, np.nan)).shift(1)


def scale_frame(B, Z, level):
    """0.5 where the position at the previous close is long and the stretch > level, or short and < -level."""
    ix = B.R.index
    day, coin = ix.get_level_values("day"), ix.get_level_values("coin").str[:-3]
    s = Z.stack(future_stack=True)
    s.index.names = ["day", "coin"]
    z = pd.Series(s.reindex(pd.MultiIndex.from_arrays([day, coin])).to_numpy(), index=ix)
    up, down = (z > level).to_numpy()[:, None], (z < -level).to_numpy()[:, None]
    acts = ((B.P > 0) & up) | ((B.P < 0) & down)
    acts &= B.R.notna()
    return acts.astype(float).mul(-(1 - SCALE)).add(1.0), acts


def measures(day):
    eq = (1 + day).cumprod()
    yearly = float(eq.iloc[-1] ** (365 / len(day)) - 1)
    wf = float((1 - eq / eq.cummax()).max())
    sharpe = float(day.mean() / day.std() * np.sqrt(365))
    return {"yearly": round(yearly, 4), "worst_fall": round(wf, 4), "calmar": round(yearly / wf, 3), "sharpe": round(sharpe, 3)}


def deepest_falls(day, n=5):
    """The n deepest distinct falls of the daily equity: (peak day, trough day, recovery day or end, depth)."""
    eq = (1 + day).cumprod()
    peak = eq.cummax()
    dd = 1 - eq / peak
    out, i, days = [], 0, eq.index
    while i < len(eq):
        if dd.iloc[i] <= 0:
            i += 1
            continue
        start = i - 1 if i > 0 else 0
        j = i
        while j < len(eq) and dd.iloc[j] > 0:
            j += 1
        seg = dd.iloc[i:j]
        out.append({"peak": days[start], "trough": seg.idxmax(), "recovery": days[j] if j < len(eq) else days[-1],
                    "recovered": j < len(eq), "depth": float(seg.max())})
        i = j
    return sorted(out, key=lambda r: -r["depth"])[:n]


def fall_in(day, a, b):
    eq = (1 + day[(day.index > a) & (day.index <= b)]).cumprod()
    eq = pd.concat([pd.Series([1.0], index=[a]), eq])
    return float((1 - eq / eq.cummax()).max())


def main(account):
    B = rb.Book(account)
    w0 = dict(B.weights)
    base = B.daily(w0)
    ref = pd.read_csv(rb.DAILY, parse_dates=["day"]).set_index("day")["after measured costs"].dropna()
    j = ref.index.intersection(base.index)
    base_f = B.factors_fall(w0)
    res = {"portfolio": str(rb.PORTFOLIO.relative_to(rb.REPO)), "account": account, "scale": SCALE, "file_size": FILE_SIZE,
           "check": {"days": int(len(base)), "days_common": int(len(j)), "max_abs_difference": float((base[j] - ref[j]).abs().max()),
                     "worst_fall_at_the_factors": base_f}}
    print(res["check"], flush=True)

    Z = stretch(rb.closes(B.coins))
    held = (B.P != 0) & B.R.notna()
    m0 = B.m.copy()
    variants = {"no protection": (None, None)}
    for name, level in SETTINGS.items():
        variants[name] = scale_frame(B, Z, level)

    rows, curves = [], {}
    for name, (K, acts) in variants.items():
        B.m = m0
        day = B.daily(w0, K)
        curves[name] = day
        f_all, f_22 = B.factors_fall(w0, K), B.factors_fall(w0, K, SPLIT)
        size = ACCEPTED / (2 * f_all)
        B.m = m0 * size / FILE_SIZE
        day_s = B.daily(w0, K)
        B.m = m0
        row = {"variant": name}
        for span, s, s2 in (("all years", day, day_s), ("2022-26", day[day.index >= SPLIT], day_s[day_s.index >= SPLIT])):
            for k, v in measures(s).items():
                row[f"{k} {span}"] = v
            ms = measures(s2)
            row[f"yearly at the accepted fall {span}"] = ms["yearly"]
            row[f"worst fall at the accepted fall {span}"] = ms["worst_fall"]
        row["worst fall at the factors, all years"] = round(f_all, 4)
        row["worst fall at the factors, 2022-26"] = round(f_22, 4)
        row["size it gives"] = round(size, 4)
        if acts is not None:
            a = acts.where(held, False)
            row["share of held coin-days scaled"] = round(float(a.to_numpy().sum() / held.to_numpy().sum()), 4)
            a22 = a[a.index.get_level_values("day") >= SPLIT]
            h22 = held[held.index.get_level_values("day") >= SPLIT]
            row["share of held coin-days scaled 2022-26"] = round(float(a22.to_numpy().sum() / h22.to_numpy().sum()), 4)
            pday = a.any(axis=1).groupby(level="day").any().reindex(day.index).fillna(False)
            row["share of portfolio days with a position scaled"] = round(float(pday.mean()), 4)
            row["held coin-days scaled, per strategy"] = {rb.short(k): round(float(a[k].sum() / max(held[k].sum(), 1)), 4) for k in a.columns if held[k].any()}
        rows.append(row)
        print({k: v for k, v in row.items() if "per strategy" not in k}, flush=True)

    falls = []
    for r in deepest_falls(curves["no protection"]):
        f = {"peak": r["peak"].date(), "trough": r["trough"].date(), "end": r["recovery"].date(), "recovered": r["recovered"],
             "no protection": round(r["depth"], 4)}
        for name in SETTINGS:
            f[name] = round(fall_in(curves[name], r["peak"], r["recovery"]), 4)
        falls.append(f)
    for name in SETTINGS:      # the protected portfolio's own 5 deepest, for reading
        res[f"own deepest falls, {name}"] = [{"peak": str(r["peak"].date()), "trough": str(r["trough"].date()), "depth": round(r["depth"], 4)}
                                             for r in deepest_falls(curves[name])]
    res["variants"] = rows
    res["baseline's 5 deepest falls"] = falls
    pd.DataFrame([{k: v for k, v in r.items() if "per strategy" not in k} for r in rows]).to_csv(HERE / "measures.csv", index=False)
    pd.DataFrame(falls).to_csv(HERE / "falls.csv", index=False)
    (HERE / "result.json").write_text(json.dumps(res, indent=1, default=str) + "\n")
    print(pd.DataFrame(falls).to_string(), flush=True)


if __name__ == "__main__":
    rb.pinned.ensure()
    a = argparse.ArgumentParser()
    a.add_argument("--account", type=float, default=538)
    a.add_argument("--python")
    x = a.parse_args()
    main(x.account)
