"""B20 (runs/B20_RUN.md): two states of the whole market, known at the previous day's close, and what holding and
the portfolio do in each. No model call, no engine. WHY THIS CANNOT LEAK: each state uses closes up to the previous
day; the return read is the day's own."""
import sys
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import diagnosis as dg  # noqa: E402

LONG = 200


def states(d):
    btc = pd.read_csv(dg.bx.DATA / "kraken_BTCUSD_1d.csv", usecols=["timestamp", "close"])
    btc["day"] = pd.to_datetime(btc.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
    c = btc.drop_duplicates("day").set_index("day").close.astype(float)
    above = (c > c.rolling(LONG).mean()).where(c.rolling(LONG).mean().notna())
    d["btc"] = d.day.map(above.shift(1)).map({True: "BTC above its 200-day mean", False: "BTC below its 200-day mean"})
    known = d[d.profile != "not known yet"]
    share = known.assign(f=known.profile.str.startswith("falling")).groupby("day").f.mean()   # profiles are already yesterday's
    band = pd.cut(share, [-0.01, 1 / 3, 2 / 3, 1.01], labels=["under a third of the coins falling", "a third to two thirds falling", "over two thirds falling"])
    d["breadth"] = d.day.map(band).astype(object)
    d["trend"] = d.profile.str.split().str[0].where(d.profile != "not known yet")
    return d


def t_of(x):
    """Mean a day (bps) and t of the day's mean over coins, summed by week."""
    day = x.groupby("day").hold.mean()
    w = day.resample("7D").sum()
    w = w[day.resample("7D").count() > 0]
    return 1e4 * x.hold.mean(), (w.mean() / w.std(ddof=1) * np.sqrt(len(w)) if len(w) > 8 and w.std(ddof=1) > 0 else float("nan")), len(w)


def main():
    d = states(dg.frame())
    weak = d.day.dt.year.isin(dg.WEAK)
    out = []
    for col in ("btc", "breadth"):
        print(f"\n=== {col}")
        print(f"{'state':38} {'where':16} {'coin-days %':>11} {'holding bps/day':>15} {'t':>6} {'weeks':>5} {'portfolio bps/day':>17}")
        for st in [s for s in d[col].dropna().unique()]:
            for where, m in (("all years", slice(None)), ("the weak years", weak), ("the other years", ~weak)):
                x = d[m][d[m][col] == st] if not isinstance(m, slice) else d[d[col] == st]
                base = d[m] if not isinstance(m, slice) else d
                if len(x) < 50:
                    continue
                bps, t, n = t_of(x)
                out.append({"state_kind": col, "state": st, "where": where, "coin_days_share": round(len(x) / len(base), 3),
                            "holding_bps_day": round(bps, 1), "t": round(t, 2), "weeks": n, "portfolio_bps_day": round(1e4 * x.port.mean(), 2)})
                print(f"{st:38} {where:16} {100 * len(x) / len(base):11.1f} {bps:15.1f} {t:6.2f} {n:5d} {1e4 * x.port.mean():17.2f}")
        print(f"\n  inside each state, by the coin's own trend: holding bps/day (coin-days) | portfolio bps/day")
        for st in [s for s in d[col].dropna().unique()]:
            x = d[d[col] == st]
            print(f"  {st:38} " + "  ".join(f"{tr}: {1e4 * x[x.trend == tr].hold.mean():+6.1f} ({(x.trend == tr).sum()}) | {1e4 * x[x.trend == tr].port.mean():+5.2f}" for tr in ("rising", "choppy", "falling")))
    print("\n=== how the weak years sit in the states (share of each year's coin-days)")
    for y in sorted(d.day.dt.year.unique()):
        g = d[d.day.dt.year == y]
        print(f"  {y}{' *' if y in dg.WEAK else '  '} BTC below its 200-day mean: {100 * (g.btc == 'BTC below its 200-day mean').mean():5.1f} %   over two thirds falling: {100 * (g.breadth == 'over two thirds falling').mean():5.1f} %   under a third: {100 * (g.breadth == 'under a third of the coins falling').mean():5.1f} %")
    pd.DataFrame(out).to_csv(HERE / "market_state.csv", index=False)


if __name__ == "__main__":
    main()
