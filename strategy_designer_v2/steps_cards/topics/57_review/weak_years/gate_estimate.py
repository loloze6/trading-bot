"""B22's follow-up (runs/B22_RUN.md, "An estimate of the switch"): version v6's portfolio from its saved coin-day
returns, with each strategy's return set to 0 on the days the market's regime is against its side (a long strategy
when BTC is under its 200-day mean at the previous close; a short one when above; a two-sided one unchanged). AN
ESTIMATE, NOT A BACKTEST: a strategy cannot be switched this way by the bot today, and the cost of leaving and
re-entering at each change of regime is not counted. WHY THIS CANNOT LEAK: the regime uses closes up to the previous day."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
sys.path.insert(0, str(STEPS / "orchestration" / "combine" / "helper")); sys.path.insert(0, str(HERE))
import combine as cb  # noqa: E402
import update as up  # noqa: E402
import strategies_by_state as sb  # noqa: E402


def main():
    books = json.loads((cb.REG / "books.json").read_text()); rows = {r["key"]: r for r in books}
    port = json.loads((cb.FUNC / "portfolios" / "v6" / "portfolio.json").read_text())
    btc = pd.read_csv(sb.bc.coins.DATA / "kraken_BTCUSD_1d.csv", usecols=["timestamp", "close"])
    btc["day"] = pd.to_datetime(btc.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
    c = btc.drop_duplicates("day").set_index("day").close.astype(float)
    healthy = (c > c.rolling(sb.LONG).mean()).where(c.rolling(sb.LONG).mean().notna()).shift(1)     # known the day before
    h = healthy[(healthy.index >= "2016-01-01")].dropna()
    print(f"changes of regime: {int((h != h.shift()).sum())} in {len(h) / 365:.1f} years")
    plain, gated = [], []
    for b in port["books"]:
        r = rows[b["key"]]
        cr = cb.coin_returns(r, up.COMMON); cr = cr[~cr.index.duplicated()]
        ok = cr.index.get_level_values("day").map(healthy)
        side = r.get("side")
        keep = np.ones(len(cr), bool) if side not in ("long", "short") else (ok == (side == "long"))
        keep = np.where(pd.isna(ok), True, keep)
        plain.append(cr.ret.rename(b["key"]) * b["weight"])
        gated.append((cr.ret * keep).rename(b["key"]) * b["weight"])
        print(f"  {b['weight']:.3f} {side or 'both':5} {b['key'][-50:]}: off on {100 * (1 - keep.mean()):.0f} % of its coin-days")
    res = {}
    for name, parts in (("as it is", plain), ("with the switch (estimate)", gated)):
        day = pd.concat(parts, axis=1).sum(axis=1, min_count=1).dropna().groupby(level="day").mean()
        s = cb.stats(day); f = up.at_fall(day)
        res[name] = {"all": {**s, "at_20": f["yearly"]}, "years": {int(y): cb.stats(g)["yearly"] for y, g in day.groupby(day.index.year) if len(g) > 100}}
        print(f"{name:28} Sharpe {s['sharpe']:.2f}  yearly {100 * s['yearly']:+.1f} %  worst fall {100 * s['worst_fall']:.1f} %  at a 20 % fall {100 * f['yearly']:+.1f} %")
    print("by year: " + "  ".join(f"{y}: {100 * res['as it is']['years'][y]:+.1f} | {100 * res['with the switch (estimate)']['years'][y]:+.1f}" for y in sorted(res["as it is"]["years"])))
    (HERE / "gate_estimate.json").write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main()
