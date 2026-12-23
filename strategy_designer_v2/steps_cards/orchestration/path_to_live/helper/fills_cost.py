"""Which cost set is true: what the live bot really paid a trade, against the backtest engine's costs and those measured on Kraken's order book (asked by test 3, path_to_live.py).

  VENV_PYTHON orchestration/path_to_live/helper/fills_cost.py FILLS.csv --fee 0.0005     (columns: hour, sent_utc, coin, order, filled, price, close)

The rule, written 2026-12-23 before any fill was read (its first form, agreed with the operator, measured from the hour's close; the live session showed that the market's own
move in the 25 seconds before the order would hide the answer, so the reference is now Kraken's price at the order's own second, and a second condition is added):
- a fill's cost = (its price - Kraken's mark price one second before it) ÷ that mark price, signed so that paying more is positive, plus the fee;
- averaged over all fills, weighted by the money traded; the same average with each cost set, on the same fills;
- the closer set is named, if the real average is at least 2 standard errors from the other one (whole hours drawn again, 10,000 times), and if the same set is still named
  when each of the 3 hours that traded the most is left out in turn. Else the fills cannot tell.
Shown, deciding nothing: the same cost from the hour's close (it holds the market's move in the delay, which neither set claims to hold).
Why this cannot leak: it reads past fills and chooses a cost, never a strategy; no backtest is read.
"""
import argparse, json, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
DRAWS, APART, LARGEST = 10_000, 2.0, 3
MARKS = "https://futures.kraken.com/api/history/v3/market/{}/price?since={}&before={}&sort=desc"        # public, no key


def mark(coin, at):
    """Kraken Futures' mark price in force one second before `at` (the bot writes the time of Kraken's reply): the last of its one-a-second values, else None."""
    end = int(pd.Timestamp(at, tz="UTC").timestamp() * 1000) - 1000
    url = MARKS.format(f"PF_{'XBT' if coin == 'BTCUSD' else coin[:-3]}USD", end - 60_000, end)
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "python"}), timeout=30) as r:
        e = json.load(r)["elements"]
    return float(e[0]["event"]["MarkPriceChanged"]["price"]) if e else None


def cost_of_fills(f, fee, reference="mark"):
    """Each fill's money and its real cost, a share of the price, from the reference price's column. A refused order (nothing filled) paid nothing: left out."""
    f = f[(f.filled.astype(float).abs() > 0) & f.price.notna() & f[reference].notna()].copy()
    f["money"] = f.filled.astype(float).abs() * f.price.astype(float)
    f["real"] = np.sign(f.order.astype(float)) * (f.price.astype(float) / f[reference].astype(float) - 1) + fee
    return f


def compare(f, engine, measured, seed=0):
    """The averages weighted by the money, the real one's standard error, and the set the rule names (None: the fills cannot tell)."""
    w, ids = f.money.to_numpy(), pd.factorize(f.hour)[0]
    mean = lambda x: float((x * w).sum() / w.sum())
    sets = {"engine": mean(f.coin.map(engine).to_numpy()), "measured": mean(f.coin.map(measured).to_numpy())}
    top, money = np.bincount(ids, f.real * w), np.bincount(ids, w)
    k = np.random.default_rng(seed).integers(0, len(money), (DRAWS, len(money)))
    real, err = mean(f.real.to_numpy()), float((top[k].sum(1) / money[k].sum(1)).std())
    near, far = sorted(sets, key=lambda s: abs(sets[s] - real))
    return {"fills": len(f), "hours": len(money), "money": float(w.sum()), "real": real, "error": err, **sets, "errors_from_the_other": abs(real - sets[far]) / err,
            "costs": near if abs(real - sets[far]) >= APART * err else None}


def answer(f, engine, measured):
    """The rule: the set named on all fills, still named without each of the hours that traded the most."""
    x = compare(f, engine, measured)
    x["without_each_largest_hour"] = {str(h): compare(f[f.hour != h], engine, measured)["costs"] for h in f.groupby("hour").money.sum().nlargest(LARGEST).index}
    return {**x, "answer": x["costs"] if set(x["without_each_largest_hour"].values()) == {x["costs"]} else None}


def main():
    a = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    a.add_argument("fills", type=Path); a.add_argument("--fee", type=float, required=True)
    x = a.parse_args()
    sys.path[:0] = [str(STEPS.parents[1] / "live_preparation/coin_choice/helper")]
    import backtest as bt
    import coin_choice
    venue = coin_choice.venue_table(STEPS / "runs/coin_choice_replay")
    f = pd.read_csv(x.fills)
    f = f[f.filled.astype(float).abs() > 0].copy()
    with ThreadPoolExecutor(6) as ex:
        f["mark"] = list(ex.map(mark, f.coin, f.sent_utc))
    sets = [{k: bt.engine_cost(k[:-3]) for k in f.coin.unique()}, {k: venue[k[:-3]]["fee"] + .5 * venue[k[:-3]]["spread"] + venue[k[:-3]]["slip25"] for k in f.coin.unique()}]
    f.to_csv(x.fills.with_name(x.fills.stem + ".marks.csv"), index=False)
    print(json.dumps({"without_a_mark": int(f.mark.isna().sum()), **answer(cost_of_fills(f, x.fee), *sets), "shown, from the hour's close": compare(cost_of_fills(f, x.fee, "close"), *sets)["real"]}, indent=1))


if __name__ == "__main__":
    sys.path.insert(0, str(STEPS / "common"))
    import pinned  # noqa: E402
    pinned.ensure()
    main()
