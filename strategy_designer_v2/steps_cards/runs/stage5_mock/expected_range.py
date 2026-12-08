"""Stage 5's expected range (live_preparation/05_mock_paper_trading.md, pass (b)): what a stretch of the mock's length
earned in v8's records, on the live file's coins, at the live file's sizing and account.

    VENV_PYTHON expected_range.py PORTFOLIO_JSON --account 538 --days 98 --out expected_range.json

The daily portfolio returns are the coin-choice tool's (live_preparation/coin_choice/helper/backtest.py, `portfolio`):
v8's records (step 9's common records; the final test's for the final coins), rule-5 weights, rule 6 per coin, the
coins averaged day by day, rounded to the venue's units at the account, after the measured costs (taker fee + half the
spread + the slippage at the order size, the ranking's order books: runs/coin_choice_replay/coins.csv). One change:
each coin's multiplier is the live file's (size x coin scalar x correlation factor), not factors recomputed on the
list, so the returns are those of the file that trades. The engine's costs (what the mock's simulated account charges)
are shown beside them.
Then every stretch of `days` consecutive days: its return, Sharpe (yearly, 365 days), worst fall; the median, 10th and
90th percentiles and the share of stretches that lost, over all years and over stretches starting from 2022.
Not modelled (the records' arithmetic has neither): the cap (3 x the account) and the safety stop.
Why this cannot leak: it reads past records and fixed factors; it chooses nothing.
"""
import argparse, json, math, sys
from pathlib import Path
import numpy as np
import pandas as pd

REPO = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(REPO / "live_preparation" / "coin_choice" / "helper"))
sys.path.insert(0, str(REPO / "strategy_designer_v2" / "steps_cards" / "common"))
import pinned  # noqa: E402


def daily(portfolio_json, account):
    import backtest as bt
    import coin_choice
    p = json.loads(Path(portfolio_json).read_text())
    coins = [c[:-3] for c in p["coins"]]
    venue = coin_choice.venue_table(REPO / "strategy_designer_v2/steps_cards/runs/coin_choice_replay")
    cd, weights = bt.coin_days(p["research_version"], coins)
    cd = cd[cd.coin.isin([c + "USD" for c in coins])]
    R = cd.pivot_table(index=["day", "coin"], columns="book", values="ret")
    P = cd.pivot_table(index=["day", "coin"], columns="book", values="prev_pos").reindex(R.index).fillna(0)
    T = cd.pivot_table(index=["day", "coin"], columns="book", values="turn").reindex(R.index).fillna(0)
    w = pd.Series(weights)[R.columns]
    coin = R.index.get_level_values("coin").str[:-3]
    cs = p["coin_scaling"]
    mult = {c: p["size"] * cs["coin_scalar"].get(c + "USD", cs["default_scalar"]) * cs["correlation_factor"] for c in coins}
    m = np.array([mult[c] for c in coin])
    have = R.notna()
    net = (R * w).sum(axis=1, min_count=1) * m
    turn = (T * w).where(have).sum(axis=1) * m
    gross = net + turn * np.array([bt.engine_cost(c) for c in coin])
    alloc = (P * w).where(have).sum(axis=1) * m
    money = account / len(coins)
    closes = {c: bt.prev_close(c) for c in set(coin)}
    unit = pd.Series([closes[c].get(d, np.nan) * venue[c]["step"] for (d, _), c in zip(R.index, coin)], index=R.index)
    u, ratio = bt.units(alloc, money, unit)
    held = alloc.abs() > 1e-12
    notional = (alloc.abs() * money)[held].groupby(np.asarray(coin)[held.to_numpy()]).median()
    size = {c: bt.order_size(notional.get(c, 0)) for c in set(coin)}
    measured = np.array([venue[c]["fee"] + 0.5 * venue[c]["spread"] + venue[c][f"slip{size[c]}"] for c in coin])
    engine = np.array([bt.engine_cost(c) for c in coin])
    cols = {"after measured costs": bt.charge(gross, turn, ratio, measured),
            "after the engine's costs": bt.charge(gross, turn, ratio, engine),
            "before costs": bt.charge(gross, turn, ratio, 0.0)}
    out = pd.DataFrame({k: v.dropna().groupby(level="day").mean() for k, v in cols.items()})
    # holding the same coins, equal weight, same days (the bar the report shows beside the bot)
    hold = pd.concat({c: closes[c].shift(-1).pct_change(fill_method=None) for c in set(coin)}, axis=1)  # close-to-close of day d
    out["holding the coins"] = hold.reindex(out.index).mean(axis=1)
    return out, {"coins": len(coins), "account": account, "money_per_coin": round(money, 2),
                 "held_coin_days_rounded_to_0": round(float((u[held] == 0).mean()), 3)}


def stretch(r):
    eq = (1 + r).cumprod()
    sd = r.std()
    return {"return": float(eq.iloc[-1] - 1),
            "sharpe": float(r.mean() / sd * math.sqrt(365)) if sd > 0 else float("nan"),
            "worst_fall": float((1 - eq / eq.cummax().clip(lower=1)).max())}


def stretches(day, n):
    rows = [dict(start=str(day.index[i].date()), **stretch(day.iloc[i:i + n])) for i in range(len(day) - n + 1)]
    return pd.DataFrame(rows)


def summary(s):
    q = lambda c, x: round(float(s[c].quantile(x)), 4)
    return {"stretches": int(len(s)), "first_start": s.start.min(), "last_start": s.start.max(),
            **{c: {"p10": q(c, .1), "median": q(c, .5), "p90": q(c, .9)} for c in ("return", "sharpe", "worst_fall")},
            "share_negative": round(float((s["return"] < 0).mean()), 3)}


if __name__ == "__main__":
    pinned.ensure()
    a = argparse.ArgumentParser()
    a.add_argument("portfolio")
    a.add_argument("--account", type=float, default=538)
    a.add_argument("--days", type=int, default=98)
    a.add_argument("--out", type=Path, required=True)
    x = a.parse_args()
    d, info = daily(x.portfolio, x.account)
    d = d.dropna(subset=["after measured costs"])
    # a stretch is consecutive calendar days: the records cover every day from their first (windows are contiguous)
    gaps = int((d.index.to_series().diff().dt.days > 1).sum())
    res = {"portfolio": x.portfolio, "days_per_stretch": x.days, **info, "first_day": str(d.index.min().date()),
           "last_day": str(d.index.max().date()), "days": int(len(d)), "gaps_in_days": gaps, "columns": {}}
    for col in d.columns:
        s = stretches(d[col].fillna(0.0), x.days)
        res["columns"][col] = {"all years": summary(s), "from 2022": summary(s[s.start >= "2022-01-01"]),
                               "whole span": {k: round(v, 4) for k, v in stretch(d[col].fillna(0.0)).items()}}
    x.out.write_text(json.dumps(res, indent=1) + "\n")
    d.to_csv(x.out.with_suffix(".daily.csv.gz"), float_format="%.8g")
    print(json.dumps(res, indent=1))
