"""T67, the test: progressive entry against allocation steps, on a portfolio version's books (v8, v20).

  VENV_PYTHON steps.py [VERSION ...]     writes steps_<version>.json here (default: v8 v20)

Schemes, fixed before measuring, the same for every strategy, applied to each book's effective forecast |e| (bars.py;
the sign kept, the volatility factor applied every bar as today):
  P  progressive (today): the position follows |e|;
  D5 dead zone at 5: 0 under 5 (the topic's "weak forecast"), progressive from 5;
  H  0 / half / full: 0 under 5, 5 from 5 to 10, 10 from 10;
  Q  steps of 5 (the analyzer's edges, rounded down): 0, 5, 10, 15, 20;
  B  on / off: 10 whenever a bet is held.
  Hf, Bf: H and B with the position set when the level (or the side) changes, then kept until it changes again (no
     re-sizing for volatility in between: set positions, the fewest orders).
  REC: the record's own returns and positions (the anchor; P is the same positions with rebuilt returns).
New position = sign x level / 10 x the volatility factor, capped at 2 (the engine's cap). The book's return over a bar
= the position held x the coin's return - the book's cost per unit traded x the change of position (the cost measured
on the book's own record: (gross - net) / units traded). P is rebuilt the same way, and compared with the record (proof).
Portfolio (orchestration/combine, rule 6; runs/f5_sizing/rounding.py, setup 0): coin by coin the books at their
weights, the day's mean over the coins, one multiplier to 20 % a year for each scheme (equal risk).
Measures: Sharpe, yearly return (mean x 365), worst fall, by year; units traded; for 500 and 2,000 USD on 25 coins: the
share of held coin-days rounded to 0 Kraken units, and the orders (coin-days whose rounded units change) per coin a
year; per book: its Sharpe under each scheme.
Why this cannot leak: the schemes' levels are the analyzer's fixed edges, chosen before measuring; an analysis after
the fact on finished records.
"""
import json, math, sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bars as B  # noqa: E402

TARGET = 0.20 / math.sqrt(365)
ACCOUNTS = (500, 2000)
CAP = 2.0


def level(s, a):
    if s in ("P", "REC"):
        return a
    if s == "D5":
        return np.where(a >= 5, a, 0.0)
    if s == "H":
        return np.select([a < 5, a < 10], [0.0, 5.0], 10.0)
    if s == "Q":
        return np.minimum(np.floor(a / 5) * 5, 20.0)
    if s in ("B", "Bf"):
        return np.where(a > 0, 10.0, 0.0)
    if s == "Hf":
        return level("H", a)
    raise ValueError(s)


SCHEMES = ("REC", "P", "D5", "H", "Q", "B", "Hf", "Bf")


def cost_per_unit(b):
    g = b.groupby(["coin", "window"])
    gross = g.pos.shift(1) * b.cr
    dpos = (g.pos.diff().fillna(b.pos)).abs()
    m = dpos > 1e-6
    return float((gross - b.ret)[m].sum() / dpos[m].sum())


def scheme_days(key):
    """Per scheme: the book's daily return per (day, coin), its position at the day's last bar, units traded."""
    b = B.book_bars(key).sort_values(["coin", "window", "ts"]).reset_index(drop=True)
    c = cost_per_unit(b)
    a = b.e.abs().to_numpy()
    sign = np.sign(b.pos.to_numpy())
    known = np.isfinite(a) & np.isfinite(b.vf.to_numpy())
    out, proof = {}, None
    g = b.groupby(["coin", "window"])
    for s in SCHEMES:
        lev = level(s, np.nan_to_num(a))
        pos = np.where(known, np.clip(sign * lev / 10 * np.nan_to_num(b.vf.to_numpy()), -CAP, CAP), b.pos.to_numpy())
        if s in ("P", "REC"):
            pos = b.pos.to_numpy()                                   # today's position, as recorded
        p = pd.Series(pos, index=b.index)
        if s.endswith("f"):                                          # set at a change of level or side, then kept
            key = pd.Series(sign * lev, index=b.index)
            new = key.ne(key.groupby([b.coin, b.window]).shift(1))
            p = p.where(new).groupby([b.coin, b.window]).ffill().fillna(0)
        held = p.groupby([b.coin, b.window]).shift(1).fillna(0)
        dpos = (p - p.groupby([b.coin, b.window]).shift(1).fillna(0)).abs()
        r = held * b.cr - c * dpos
        if s == "REC":
            r = b.ret
        if s == "P":
            proof = {"cost_per_unit_traded": round(c, 5),
                     "rebuilt_vs_recorded_mean_abs_diff": float((r - b.ret).abs().mean()),
                     "rebuilt_vs_recorded_corr": round(float(r.corr(b.ret)), 6)}
        x = pd.DataFrame({"coin": b.coin, "window": b.window, "day": b.day, "g": 1 + r, "pos": p, "dpos": dpos})
        d = x.groupby(["coin", "window", "day"]).agg(g=("g", "prod"), pos=("pos", "last"), dpos=("dpos", "sum")).reset_index()
        d = d.drop_duplicates(["coin", "day"]).set_index(["day", "coin"]).sort_index()
        out[s] = pd.DataFrame({"ret": d.g - 1, "pos": d.pos, "traded": d.dpos})
    return out, proof


def measures(day):
    day = day.fillna(0.0)
    eq = (1 + day).cumprod()
    return {"sharpe": round(float(day.mean() / day.std() * math.sqrt(365)), 3),
            "yearly_mean": round(float(day.mean() * 365), 4),
            "worst_fall": round(float((1 - eq / eq.cummax()).max()), 4)}


def unit_usd(index):
    steps = {r["coin"] + "USD": r["step"] for r in
             json.loads((B.STEPS / "runs/f4_coin_choice/live_history.json").read_text())["coins"]}
    coins = index.get_level_values("coin")
    price = {c: B.closes(c, "1d").groupby(lambda t: t.normalize()).last().shift(1) for c in coins.unique()}
    prev = np.array([price[c].get(d, np.nan) for d, c in index])
    return pd.Series(prev * coins.map(steps).to_numpy(), index=index)


def run(version):
    w = B.books(version)
    per, proofs = {s: {} for s in SCHEMES}, {}
    for k in w:
        days, proofs[k] = scheme_days(k)
        for s in SCHEMES:
            per[s][k] = days[s]
    out = {"version": version, "books": len(w), "proof_progressive_rebuilt": proofs, "schemes": {}, "per_book_sharpe": {}}
    ref_index = None
    for s in SCHEMES:
        R = pd.DataFrame({k: v.ret for k, v in per[s].items()})
        if ref_index is None:
            ref_index = R.index
            units = unit_usd(ref_index)
        R = R.reindex(ref_index)
        P = pd.DataFrame({k: v.pos.groupby(level="coin").shift(1) for k, v in per[s].items()}).reindex(ref_index).fillna(0)
        T = pd.DataFrame({k: v.traded for k, v in per[s].items()}).reindex(ref_index).fillna(0)
        wt = pd.Series(w)[R.columns]
        coin_day = (R * wt).sum(axis=1, min_count=1)
        port = coin_day.dropna().groupby(level="day").mean()
        m = TARGET / port.std()
        res = measures(port * m)
        res["multiplier"] = round(float(m), 3)
        res["by_year"] = {int(y): measures(x * m) for y, x in port.groupby(port.index.year)}
        alloc = (P * wt).sum(axis=1) * m
        res["units_traded_per_coin_year"] = round(float((T * wt).sum(axis=1).mul(m).sum() / alloc.index.get_level_values("coin").nunique()
                                                        / (len(port) / 365)), 2)
        held = alloc.abs() > 1e-12
        res["held_coin_days"] = int(held.sum())
        for acct in ACCOUNTS:
            money = acct / 25
            u = np.round(alloc * money / units)
            changes = u.groupby(level="coin").diff().fillna(u).ne(0)
            n_coins = alloc.index.get_level_values("coin").nunique()
            res[f"{acct}_usd"] = {"held_coin_days_rounded_to_0": round(float((u[held] == 0).mean()), 3),
                                  "orders_per_coin_year": round(float(changes.sum() / n_coins / (len(port) / 365)), 1)}
        out["schemes"][s] = res
        for k in R.columns:
            out["per_book_sharpe"].setdefault(k, {})[s] = round(float(R[k].dropna().groupby(level="day").mean().pipe(
                lambda x: x.mean() / x.std() * math.sqrt(365))), 3)
    (HERE / f"steps_{version}.json").write_text(json.dumps(out, indent=1) + "\n")
    return out


def main():
    for v in (sys.argv[1:] or ["v8", "v20"]):
        o = run(v)
        print(v)
        for s, r in o["schemes"].items():
            print(f"  {s:3s} sharpe {r['sharpe']:.2f} yearly {r['yearly_mean']:+.3f} fall {r['worst_fall']:.3f} "
                  f"units/coin/yr {r['units_traded_per_coin_year']:6.1f} "
                  + " ".join(f"{a}: to0 {r[f'{a}_usd']['held_coin_days_rounded_to_0']:.2f} orders {r[f'{a}_usd']['orders_per_coin_year']:.0f}" for a in ACCOUNTS))


if __name__ == "__main__":
    main()
