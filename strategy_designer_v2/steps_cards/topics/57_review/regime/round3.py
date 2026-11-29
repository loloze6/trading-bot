"""The regime's picture, third round (runs/REGIME_PICTURE_RUN.md): the combined regime under the proposed rule, and
the bot's own component against the trend rule. Reads daily closes only; NO RETURN OF ANY STRATEGY OR OF HOLDING IS
READ. WHY THIS CANNOT LEAK: each state uses closes up to its own day."""
import sys
import numpy as np, pandas as pd
from picture import HERE, STEPS, START, SHORT, closes, confirmed, spells, coins


def regime(c):
    m200 = c.rolling(200).mean()
    trend = confirmed(c > m200, 20, m200.notna()).replace({"unknown": "choppy"})
    ret = c.diff() / c
    rank = ret.rolling(90).std().rolling(366).apply(lambda w: (w <= w[-1]).mean(), raw=True)
    swing = confirmed(rank > 0.5, 20, rank.notna()).replace({"rising": "agitated", "falling": "calm"})
    both = (trend + " " + swing).where(trend.notna() & swing.notna() & (swing != "unknown"), "unknown")
    return trend, both.where(m200.notna())


def bot_check():
    sys.path.insert(0, str(STEPS.parents[1] / "trading-bot"))
    from strategies.strategy_components import MovingAverageAgeComponent
    for coin in ("BTC", "ETH", "ADA"):
        c = closes(coin)
        want = regime(c)[0].dropna()
        comp = MovingAverageAgeComponent(name="x", parameters={"period": 200, "max_bars": 20})
        need = comp.get_required_periods(); diff = n = 0
        for t in range(need, len(c) + 1):
            comp.update(pd.DataFrame({"close": c.iloc[max(0, t - need):t].values}))
            v = comp._raw_value
            got = "rising" if v >= 20 else "falling" if v <= -20 else "choppy"
            n += 1; diff += got != want.loc[c.index[t - 1]]
        print(f"bot component against the trend rule, {coin}: {n} days compared, {diff} differ")


def main():
    rows, sp, n_days, ten = [], [], 0, []
    for c in coins.portfolio_group():
        st = regime(closes(c))[1]; st = st[st.index >= START].dropna()
        x = spells(st); sp.append(x); n_days += len(st)
        if len(st) >= 3600:
            ten.append(x[x.days >= SHORT].groupby("state").size())
    x = pd.concat(sp)
    for state, y in x.groupby("state").days:
        t = [int(s.get(state, 0)) for s in ten]
        rows.append({"regime": state, "days_share": round(y.sum() / n_days, 3), "median_days": int(y.median()),
                     "mean_days": round(y.mean(), 1), "under_10_days_share": round((y < SHORT).mean(), 3),
                     "periods_10d_ten_year_coin_median": int(np.median(t)), "periods_10d_ten_year_coin_min": min(t),
                     "periods_10d_all_coins": int((y >= SHORT).sum())})
    df = pd.DataFrame(rows); df.to_csv(HERE / "round3.csv", index=False)
    print(df.to_string(index=False)); print("ten-year coins:", len(ten))
    bot_check()


if __name__ == "__main__":
    main()
