"""Regime or strategy (picture, 2026-12-01): for every portfolio coin and every day, the regime label known at the
day's close (the rule in force, common/regime.py) beside five candidate readings of "was the coin really in that
regime": the diagnostic's coin-day table. Nothing here feeds a decision.

WHY THIS CANNOT LEAK, AND WHY IT MUST NEVER FEED A DECISION. Every column whose name starts with `hindsight_` uses
closes AFTER the day (a centred window, or the move over the following days). They are read after the fact, to say
whether a label was right; no step, strategy, regime detector or portfolio rule may read them. The columns that start
with `known_` use only closes up to the day's close (the rule in force, its faster and slower variants, the market's
label). Prices are cut at the last day of the research windows (04_backtest/windows/research_2016.json): no
hindsight reading reaches past it; the final coins are not read.

Columns (one row per coin and day D; D is the close at which a position is decided, its return is earned on D+1):
  known_trend, known_agitation      the regime in force at D's close (regime.coin_regime, standard method)
  known_trend_fast, known_trend_slow   the same rule, 100-day mean held 10 days / 200-day mean held 40 days
  known_market_trend, known_btc_trend  the rule in force on the equal-weight basket of the 25 coins / on BTC
  days_since_change, days_to_change    trading days since the last change of known_trend / until the next one
  days_to_falling                   days until known_trend next becomes "falling" (NaN: not before the data ends)
  hindsight_trend_centred           the rule's trend read on a centred window: the close against its centred 200-day
                                    mean (D-100..D+99), rising/falling when the 21 closes D-10..D+10 are all above /
                                    all under it, choppy otherwise
  hindsight_agitation_centred       the centred 90-day swing against the median of the centred year's swings
                                    (agitated above, calm at or under)
  hindsight_move_20d                the log move from D+1's close to D+21's close (the 20 days after the held day:
                                    the held day itself is left out, so a losing day cannot vote for its own label)
  hindsight_trend_move              rising / falling when that move is above / below one expected swing (the 90-day
                                    daily swing at D times the square root of 20), choppy otherwise
  hindsight_trend_confirmed         the rule in force's own later verdict on day D: its label 19 days later, which is
                                    read on the 20 closes D..D+19 (the rule's confirmation window moved to start at D)
  hindsight_fwd_5, _20, _60         the coin's simple return from D's close over the next 5, 20, 60 days (candidate 5)
"""
import json, sys
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
sys.path.insert(0, str(STEPS / "common"))
import regime as R  # noqa: E402
from coins import portfolio_group  # noqa: E402  (the 25 portfolio coins; FINAL never read)

HOLD = R.TREND_DAYS["hold"]          # 20: the rule's own confirmation length, the k of candidate 2


def research_end():
    w = json.loads((STEPS / "04_backtest" / "windows" / "research_2016.json").read_text())
    return max(pd.Timestamp(x["test"]["end"]) for x in w)


def closes(coin, end):
    c = R.bar_closes(coin, "1d")
    c.index = pd.DatetimeIndex(c.index).normalize()
    c = c[~c.index.duplicated()].sort_index()
    return c[c.index <= end].asfreq("D").ffill()


def trend_variant(close, mean, hold):
    """The rule in force's trend element with other lengths (diagnostic variants; regime.py's own functions)."""
    age = R.trend_age(close, 1, {"mean": mean, "hold": hold})
    return R.state(age, hold, "rising", "falling", "choppy")


def runs_distance(lab):
    """Days since the last change and until the next change of a label series; days until it next becomes falling."""
    v = lab.to_numpy(); n = len(v); idx = np.arange(n)
    change = np.r_[False, v[1:] != v[:-1]]
    last = pd.Series(np.where(change, idx, np.nan)).ffill().to_numpy()
    nxt = pd.Series(np.where(change, idx, np.nan)).bfill().to_numpy()
    fall_start = np.r_[False, (v[1:] == "falling") & (v[:-1] != "falling")]
    nf = pd.Series(np.where(fall_start, idx, np.nan)).bfill().to_numpy()
    return idx - last, nxt - idx, nf - idx


def hindsight_trend_centred(close):
    m = close.rolling(200, center=True).mean()
    above = (close > m).astype(float).where(m.notna())
    share = above.rolling(21, center=True).mean()
    out = pd.Series("choppy", index=close.index, dtype=object)
    out[share == 1] = "rising"; out[share == 0] = "falling"
    return out.where(share.notna())


def hindsight_agitation_centred(close):
    ret = close.diff() / close
    sw = ret.rolling(90, center=True).std()
    med = sw.rolling(365, center=True).median()
    out = pd.Series(np.where(sw > med, "agitated", "calm"), index=close.index, dtype=object)
    return out.where(sw.notna() & med.notna())


def table(coins=None):
    end = research_end()
    coins = coins or [f"{c}USD" for c in portfolio_group()]
    cl = {c: closes(c, end) for c in coins}
    basket = pd.concat({c: s.pct_change(fill_method=None) for c, s in cl.items()}, axis=1).mean(axis=1, skipna=True)
    basket = (1 + basket.fillna(0)).cumprod()
    mk = R.coin_regime(basket).trend
    btc = R.coin_regime(cl["BTCUSD"]).trend if "BTCUSD" in cl else None
    rows = []
    for c, close in cl.items():
        st = R.coin_regime(close)
        d = pd.DataFrame(index=close.index)
        d["coin"] = c
        d["known_trend"], d["known_agitation"] = st.trend.to_numpy(), st.agitation.to_numpy()
        d["known_trend_fast"] = trend_variant(close, 100, 10)
        d["known_trend_slow"] = trend_variant(close, 200, 40)
        d["known_market_trend"] = mk.reindex(close.index).to_numpy()
        d["known_btc_trend"] = btc.reindex(close.index).to_numpy() if btc is not None else None
        since, to, tofall = runs_distance(st.trend)
        d["days_since_change"], d["days_to_change"], d["days_to_falling"] = since, to, tofall
        d["hindsight_trend_centred"] = hindsight_trend_centred(close)
        d["hindsight_trend_confirmed"] = st.trend.shift(-(HOLD - 1)).where(st.trend.shift(-(HOLD - 1)) != R.UNKNOWN).to_numpy()
        d["hindsight_agitation_centred"] = hindsight_agitation_centred(close)
        lc = np.log(close)
        move = lc.shift(-21) - lc.shift(-1)
        swing = (close.diff() / close).rolling(90).std() * np.sqrt(20)
        d["hindsight_move_20d"] = move
        tm = pd.Series("choppy", index=close.index, dtype=object)
        tm[move > swing] = "rising"; tm[move < -swing] = "falling"
        d["hindsight_trend_move"] = tm.where(move.notna() & swing.notna())
        for h in (5, 20, 60):
            d[f"hindsight_fwd_{h}"] = close.shift(-h) / close - 1
        rows.append(d)
    t = pd.concat(rows).rename_axis("day").reset_index()
    # the days the price file did not have (filled forward for the rolling windows) carry no reading
    have = pd.concat({c: R.bar_closes(c, "1d") for c in coins}, names=["coin", "day"]).reset_index()[["coin", "day"]]
    have["day"] = pd.to_datetime(have.day).dt.normalize()
    t = t.merge(have.drop_duplicates(), on=["coin", "day"], how="inner")
    return t


if __name__ == "__main__":
    out = HERE / "out"; out.mkdir(exist_ok=True)
    t = table()
    t.to_csv(out / "coin_day_truth.csv.gz", index=False)
    print(len(t), "coin-days;", t.coin.nunique(), "coins")
