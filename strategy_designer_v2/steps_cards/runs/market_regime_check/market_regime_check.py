"""Market regime check (runs/MARKET_REGIME_CHECK_RUN.md): does one state of the whole market hold the portfolio's
drawdown? The market regime is the standard regime rule (common/regime.py, coin_regime) applied to the equal-weight
index of the live portfolio's coins; read at the previous close; matched with the live portfolio's daily return
after measured costs (runs/stage5_mock/expected_range.daily.csv.gz).

    VENV_PYTHON market_regime_check.py --out result.json

Why this cannot leak: it reads past records and closes after the fact; the market regime at a close uses closes up to
it (the regime's own rule); nothing here is read by a strategy.
"""
import argparse, json, sys
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve()
STEPS = HERE.parents[2]
REPO = HERE.parents[4]
sys.path.insert(0, str(STEPS / "common"))
import regime  # noqa: E402

DATA = REPO / "trading-bot" / "local_data"
PORTFOLIO = REPO / "trading-bot" / "portfolios" / "v8_24coins" / "portfolio.json"
DAILY = STEPS / "runs" / "stage5_mock" / "expected_range.daily.csv.gz"


def closes(coin):
    d = pd.read_csv(DATA / f"kraken_{coin}_1d.csv", usecols=["timestamp", "close"])
    d["day"] = pd.to_datetime(d.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize()
    return d.drop_duplicates("day").set_index("day").close.sort_index().astype(float)


def market():
    coins = json.loads(PORTFOLIO.read_text())["coins"]
    rets = pd.concat({c: closes(c).pct_change(fill_method=None) for c in coins}, axis=1).sort_index()
    m = rets.mean(axis=1, skipna=True).dropna()
    idx = (1 + m).cumprod()
    return idx, m, coins, rets.notna().sum(axis=1)


def falls(r, n=5):
    """The n deepest peak-to-trough episodes of a daily return series: (peak day, trough day, depth)."""
    eq = (1 + r).cumprod()
    peak = eq.cummax()
    dd = 1 - eq / peak
    out, used = [], pd.Series(False, index=r.index)
    while len(out) < n:
        cand = dd[~used]
        if cand.empty or cand.max() <= 0:
            break
        trough = cand.idxmax()
        p = eq.loc[:trough].idxmax()
        out.append((p, trough, float(dd.loc[trough])))
        # the episode: from its peak to the recovery of that peak (or the end)
        after = eq.loc[trough:]
        rec = after[after >= eq.loc[p]]
        end = rec.index[0] if len(rec) else r.index[-1]
        used.loc[p:end] = True
    return out


def table(df, key):
    g = df.groupby(key)
    t = pd.DataFrame({"days": g.size(), "share_of_days": g.size() / len(df),
                      "portfolio_sum": g.port.sum(), "portfolio_bps_day": g.port.mean() * 1e4,
                      "market_bps_day": g.mkt.mean() * 1e4})
    return t.round(4)


def main(out):
    idx, mret, coins, ncoins = market()
    st = regime.coin_regime(idx)                     # the market's states at each close
    prev = st.shift(1)                               # read at the previous close
    d = pd.read_csv(DAILY, parse_dates=["day"]).set_index("day")
    df = pd.DataFrame({"port": d["after measured costs"], "mkt": mret.reindex(d.index)})
    df = df.join(prev.rename(columns=lambda c: c)).dropna(subset=["port"])
    df[["trend", "agitation", "regime"]] = df[["trend", "agitation", "regime"]].fillna(regime.UNKNOWN)
    res = {"coins": len(coins), "first_day": str(df.index[0].date()), "last_day": str(df.index[-1].date()),
           "days": len(df), "by_regime": table(df, "regime").to_dict(orient="index"),
           "by_trend": table(df, "trend").to_dict(orient="index"),
           "by_agitation": table(df, "agitation").to_dict(orient="index")}
    ep = []
    for p, t, depth in falls(df.port):
        days = df.loc[p:t].iloc[1:]
        ep.append({"peak": str(p.date()), "trough": str(t.date()), "depth": round(depth, 4), "days": len(days),
                   "market_move": round(float((1 + days.mkt).prod() - 1), 4),
                   "regime_share": days.regime.value_counts(normalize=True).round(3).to_dict(),
                   "trend_share": days.trend.value_counts(normalize=True).round(3).to_dict()})
    res["deepest_falls"] = ep
    allfall = pd.concat([df.loc[e["peak"]:e["trough"]].iloc[1:] for e in ep])
    res["deepest_falls_together"] = {"days": len(allfall),
                                     "regime_share": allfall.regime.value_counts(normalize=True).round(3).to_dict(),
                                     "trend_share": allfall.trend.value_counts(normalize=True).round(3).to_dict()}
    yr = df.groupby([df.index.year, "trend"]).size().unstack(fill_value=0)
    res["trend_by_year"] = (yr.div(yr.sum(axis=1), axis=0).round(3)).to_dict(orient="index")
    res["result_by_year"] = df.groupby(df.index.year).agg(port=("port", "sum"), mkt=("mkt", "sum")).round(4).to_dict(orient="index")
    Path(out).write_text(json.dumps(res, indent=1, default=str) + "\n")
    return res


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--out", type=Path, required=True)
    r = main(a.parse_args().out)
    print(json.dumps(r, indent=1, default=str)[:6000])
