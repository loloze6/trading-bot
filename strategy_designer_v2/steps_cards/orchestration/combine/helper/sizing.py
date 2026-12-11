"""The sizing factors of a portfolio version (`../../../common/sizing.md`, topic 66): for each coin its coin factor, the
portfolio's correlation factor and its max drawdown factor, measured on the version's common records.

  VENV_PYTHON orchestration/combine/helper/sizing.py VERSION [--coins A,B,...] [--accepted-fall 0.40] [--write]

- coin factor = the reference daily volatility / the coin's daily volatility of its combined return (each strategy's
  return x its weight, summed) on its active days (a strategy holding a position at the previous close);
- correlation factor = the coins' average daily volatility after their coin factors / the portfolio's daily volatility
  (the coins averaged day by day, rule 6);
- max drawdown factor = the accepted fall / (2 x the portfolio's worst fall at the two factors above);
- a coin of `--coins` with no common record (e.g. a final coin) takes the median coin factor and is left out of the
  correlation and drawdown measures (it has no returns there).
`--coins`: the coins traded (default: the version's coins with a record). `--write`: also writes
`combine/portfolios/<VERSION>/sizing.json` (the version's coins and the default fall only; a coin list for live is the
live tool's call). Why this cannot leak: it reads volatilities and a worst fall of past records, never chooses a
strategy or a coin by its result.
"""
import argparse, json, math, subprocess, sys
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import combine as cb  # noqa: E402

REFERENCE = 0.20 / math.sqrt(365)        # the reference daily volatility (20 % a year): a unit, common/sizing.md
ACCEPTED_FALL = 0.40                      # the operator, 2026-12-06: "40 % lose at worst"
PLANNING = 2.0                            # the planning margin on a worst fall (the final test: 1.7 times the research's)
COMMON = "common"


def frames(weights, rows, records=COMMON):
    """Books `weights` ({key: weight}): each one's return and the position it held at the previous close, per (day,
    coin), one column a book; and their weights."""
    R, P, W = {}, {}, {}
    for k, wt in weights.items():
        cr = cb.coin_returns(rows[k], records)
        if cr is None:
            continue
        cr = cr[~cr.index.duplicated()]
        R[k], W[k] = cr.ret, wt
        P[k] = cr.groupby(level="coin").position.shift(1)
    R = pd.DataFrame(R)
    return R, pd.DataFrame(P).reindex(index=R.index, columns=R.columns).fillna(0), pd.Series(W)[R.columns]


def combined(R, w):
    """Each coin's combined return per (day, coin): the books' returns x their weights, summed (a coin-day with no
    book's return is left out)."""
    return (R * w).sum(axis=1, min_count=1).dropna()


def at_coin_factors(ret, coin_factor):
    """The combined returns `ret` (per (day, coin)) x each coin's coin factor (`coin_factor`: {coin with "USD": factor};
    a coin without one is left out of the day's mean), and the portfolio's daily return: the coins averaged day by day
    (rule 6). Returns (scaled, day)."""
    scaled = ret * pd.Series(coin_factor).reindex(ret.index.get_level_values("coin")).to_numpy()
    return scaled, scaled.groupby(level="day").mean()


def worst_fall(day, correlation_factor):
    """The worst fall at the factors: the deepest fall of the daily return `day` (at the coin factors) x the
    correlation factor, unrounded. The one place of this measure: `factors` and `portfolio_book.Book` call it."""
    eq = (1 + day * correlation_factor).cumprod()
    return float((1 - eq / eq.cummax()).max())


def fall_at_factors(R, w, coin_factor, correlation_factor, coins=None):
    """The worst fall at given factors (unrounded) of the books' returns R (per (day, coin), one column a book) with
    weights w, on `coins` (with "USD"; default every coin of R): what `factors` measures at the factors it found, here
    at the factors given (the judge's and the replay's portfolio at other factors, `portfolio_book.Book.at_factors`)."""
    ret = combined(R, w)
    if coins is not None:
        ret = ret[ret.index.get_level_values("coin").isin(list(coins))]
    return worst_fall(at_coin_factors(ret, coin_factor)[1], correlation_factor)


def factors(R, P, w, coins=None, accepted_fall=ACCEPTED_FALL, reference=REFERENCE):
    """The three factors from the books' returns R and previous-close positions P (per (day, coin), one column a
    book) and their weights w (common/sizing.md)."""
    have = sorted(set(R.index.get_level_values("coin")))
    coins = list(coins) if coins else have
    ret = combined(R, w)
    active = (P.abs() > 1e-9).any(axis=1).reindex(ret.index).fillna(False)
    ret = ret[ret.index.get_level_values("coin").isin(coins)]
    active = active.reindex(ret.index)
    vol = {c: r[active.loc[r.index]].std() for c, r in ret.groupby(level="coin")}
    coin_factor = {c: reference / v for c, v in vol.items() if v and v > 0}
    default = float(pd.Series(coin_factor).median())
    scaled, day = at_coin_factors(ret, coin_factor)
    corr = float(scaled.groupby(level="coin").std().mean() / day.std())
    worst = worst_fall(day, corr)
    return {"coin_factor": {c: round(coin_factor.get(c, default), 4) for c in coins},
            "coins_without_record": [c for c in coins if c not in coin_factor],
            "default_coin_factor": round(default, 4), "correlation_factor": round(corr, 4),
            "worst_fall_at_the_factors": round(worst, 4), "accepted_fall": accepted_fall, "planning_margin": PLANNING,
            "max_drawdown_factor": round(accepted_fall / (PLANNING * worst), 4), "reference_daily_vol": round(reference, 6),
            "measured_on": "active days", "days": int(day.shape[0])}


def for_version(version, coins=None, accepted_fall=ACCEPTED_FALL):
    p = json.loads((cb.FUNC / "portfolios" / version / "portfolio.json").read_text())
    rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
    R, P, w = frames({b["key"]: b["weight"] for b in p["books"]}, rows)
    out = factors(R, P, w, coins, accepted_fall)
    sha = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, cwd=cb.STEPS).stdout.strip()
    return {"version": version, "commit": sha, "made_utc": cb.utc_now(), **out}


def main():
    a = argparse.ArgumentParser()
    a.add_argument("version")
    a.add_argument("--coins", default="")
    a.add_argument("--accepted-fall", type=float, default=ACCEPTED_FALL)
    a.add_argument("--write", action="store_true")
    args = a.parse_args()
    coins = [c if c.endswith("USD") else c + "USD" for c in args.coins.split(",") if c]
    res = for_version(args.version, coins or None, args.accepted_fall)
    if args.write:
        if coins or args.accepted_fall != ACCEPTED_FALL:
            sys.exit("--write is for the version's coins and the default fall; give --coins or --accepted-fall without it")
        cb.write_atomic(cb.FUNC / "portfolios" / args.version / "sizing.json", json.dumps(res, indent=1) + "\n")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    sys.path.insert(0, str(cb.STEPS / "common"))
    import pinned  # noqa: E402
    pinned.ensure()
    main()
