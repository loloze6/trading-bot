"""facts: the reasoning layer's first step (card: ../card.md). Code only, no model call.

  VENV reasoning/facts/helper/facts.py --campaign C [--portfolio P]

When the portfolio loses money, what exactly happened? Observed on the explore half only (2016-01-01 to 2021-12-31,
common/data_use.md), on the portfolio as it is really traded and sized (the sizing's frame, read with
`observations` below): every losing day in its episode (a drawdown, from the last high to the
recovery), normal days beside, and the 5 deepest episodes shown apart. Writes facts/C_run/days.csv, facts.json, facts.md.

Why this cannot leak: a description of finished records after the fact; no day after 2021-12-31 and no final coin is
read; the labels (market types) are those known at the previous close.
"""
import argparse, json, sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STEP = HERE.parent
REASONING = STEP.parent
STEPS = REASONING.parent
ROOT = STEPS.parents[1]
for _p in (STEPS / "common", REASONING / "comparison" / "helper"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

LIVE = ROOT / "trading-bot" / "portfolios" / "v8_24coins" / "portfolio.json"
EXPLORE_START, EXPLORE_END = pd.Timestamp("2016-01-01"), pd.Timestamp("2021-12-31")   # common/data_use.md, section 2
THIRDS = ("early third", "middle third", "late third", "after the low")


def pts(x):
    return round(100 * float(x), 2)


# ---------- the episodes ----------

def episodes(day):
    """Drawdown episodes of a daily return series (sorted by day): each day below the last high belongs to the episode
    that began at that high; the episode's low is its deepest point. Returns (per day: high, depth so far, place;
    per episode: high, low, depth, length in days from the high to the low, days, losing days, points)."""
    day = day.sort_index()
    eq = (1 + day).cumprod()
    top = np.maximum(eq.cummax(), 1.0)          # the equity starts at 1 the day before the first day (its first high)
    under = 1 - eq / top
    at_high = under <= 1e-12
    first = day.index[0] - pd.Timedelta("1D")
    high = pd.Series(np.where(at_high, day.index, pd.NaT), index=day.index).ffill().fillna(first)
    per_day = pd.DataFrame({"high": pd.to_datetime(high), "under": under, "ret": day})
    rows = []
    for h, g in per_day[~at_high].groupby("high"):
        low = g.under.idxmax()
        length = max((low - h).days, 1)
        rows.append({"high": h, "low": low, "depth": float(g.under.max()), "length": length, "days": len(g),
                     "losing_days": int((g.ret < 0).sum()), "points_to_the_low": pts(g.ret[g.index <= low].sum())})
    ep = pd.DataFrame(rows).set_index("high") if rows else pd.DataFrame(
        columns=["low", "depth", "length", "days", "losing_days", "points_to_the_low"])
    place = []
    for d, r in per_day.iterrows():
        if r.under <= 1e-12:
            place.append(None)
            continue
        e = ep.loc[r.high]
        k = (d - r.high).days
        place.append(THIRDS[3] if d > e.low else THIRDS[min(2, int(3 * (k - 1) / e.length)) if e.length else 0])
    per_day["place"] = place
    return per_day, ep


# ---------- what the coins did ----------

def coin_returns(coins, start, end):
    """Each coin's close-to-close return by day (its own data file), on the explore half."""
    import portfolio_book as pb
    c = pb.closes(coins)
    r = pd.DataFrame({k: v.astype(float).pct_change(fill_method=None) for k, v in c.items()}).sort_index()
    return r[(r.index >= start) & (r.index <= end)]


def market_days(cret, present):
    """Per day, over the coins the portfolio has a record of that day: their mean return, the share falling, the spread
    of their returns, and how big their moves were against each coin's usual size (its median absolute return on the
    explore half)."""
    usual = cret.abs().median()
    out = []
    for d, coins in present.items():
        x = cret.loc[d, [c for c in coins if c in cret.columns]].dropna() if d in cret.index else pd.Series(dtype=float)
        if x.empty:
            out.append({"day": d, "coins": 0})
            continue
        out.append({"day": d, "coins": int(x.size), "market_return": float(x.mean()), "share_falling": float((x < 0).mean()),
                    "spread": float(x.std()) if x.size > 1 else 0.0, "move_vs_usual": float((x.abs() / usual[x.index]).mean())})
    return pd.DataFrame(out).set_index("day")


# ---------- the facts ----------

def facts(obs, per_day, ep, mkt, market_state, kinds):
    """The summaries (card, section 4): pure, on the labelled observations of the explore half."""
    import portfolio_book as pb
    o = obs.copy()
    o["short"] = o.strategy.map(pb.short)
    o["kind"] = o.short.map(lambda s: " + ".join(kinds.get(s, ["none named"])))
    o["side"] = o.box.str.rsplit(", ", n=1).str[1]
    day = per_day.ret
    losing = set(day.index[day < 0])
    o["losing"] = o.day.isin(losing)
    o["market_state"] = market_state.reindex(pd.DatetimeIndex(o.day)).fillna("unknown").to_numpy()
    o["place"] = per_day.place.reindex(pd.DatetimeIndex(o.day)).to_numpy()
    o["high"] = per_day.high.reindex(pd.DatetimeIndex(o.day)).to_numpy()
    cd = o.drop_duplicates(["day", "coin"])
    reg = o.drop_duplicates(["day", "coin"])[["day", "coin", "regime"]].set_index(["day", "coin"]).regime
    years = cd.assign(y=cd.day.dt.year).groupby("y").coin.nunique()
    out = {"coverage": {
        "days": int(day.size), "losing_days": len(losing), "normal_days": int(day.size - len(losing)),
        "from": str(day.index.min().date()), "to": str(day.index.max().date()),
        "coins": sorted(o.coin.unique()), "coins_by_year": {int(k): int(v) for k, v in years.items()},
        "coin_days": int(len(cd)), "coin_days_without_market_type": int((cd.regime == "unknown").sum()),
        "share_without_market_type": round(float((cd.regime == "unknown").mean()), 3)}}
    deep = ep.sort_values("depth", ascending=False)
    out["episodes"] = {"with_a_losing_day": int((ep.losing_days > 0).sum()),
                       "deepest": [{"high": str(h.date()), "low": str(r.low.date()), "depth": round(r.depth, 4),
                                    "length_days": int(r.length), "days": int(r.days), "losing_days": int(r.losing_days),
                                    "points_to_the_low": r.points_to_the_low} for h, r in deep.head(10).iterrows()]}

    def split(col, frame=o):
        g = frame.groupby([col, "losing"]).value.sum().unstack(fill_value=0.0)
        n = frame.drop_duplicates(["day", "coin", col]).groupby([col, "losing"]).size().unstack(fill_value=0)
        lost = frame[frame.losing].groupby(["high", col]).value.sum()
        ne = (lost < 0).groupby(level=col).sum()                     # episodes where it lost on the losing days
        tot = float(frame[frame.losing].value.sum())
        rows = []
        for k in g.index:
            lv = float(g.loc[k].get(True, 0.0))
            rows.append({col: k, "points_losing_days": pts(lv), "points_normal_days": pts(g.loc[k].get(False, 0.0)),
                         "share_of_the_losing_days_loss": round(lv / tot, 3) if tot else None,
                         "coin_days_losing": int(n.loc[k].get(True, 0)) if k in n.index else 0,
                         "coin_days_normal": int(n.loc[k].get(False, 0)) if k in n.index else 0,
                         "episodes_with_a_loss_there": int(ne.get(k, 0))})
        return sorted(rows, key=lambda r: r["points_losing_days"])

    out["where_market_type"] = split("regime")
    out["where_market_state"] = split("market_state")
    out["who"] = split("short")
    for r in out["who"]:
        s = o[(o.short == r["short"]) & o.losing & (o.side != "flat")]
        r["kind"] = o.loc[o.short == r["short"], "kind"].iloc[0]
        r["side_on_losing_days"] = {k: round(float(v), 3) for k, v in s.side.value_counts(normalize=True).items()}
    out["who_by_kind"] = split("kind")
    md = mkt.reindex(day.index)
    out["what_the_market_did"] = {lab: {k: round(float(md.loc[sel, k].mean()), 4) for k in
                                        ("market_return", "share_falling", "spread", "move_vs_usual")}
                                  for lab, sel in (("losing days", day < 0), ("normal days", day >= 0))}
    lo = o[o.losing & o.high.notna()].copy()
    lo["regime_at_high"] = [reg.get((h, c), "unknown") if pd.notna(h) else "unknown" for h, c in zip(lo.high, lo.coin)]
    lo1 = lo.drop_duplicates(["day", "coin"])
    known = lo1[(lo1.regime != "unknown") & (lo1.regime_at_high != "unknown")]
    out["what_the_market_did"]["losing coin-days whose market type changed since the episode's high"] = (
        round(float((known.regime != known.regime_at_high).mean()), 3) if len(known) else None)
    out["when_within_an_episode"] = [{"place": p, "points_losing_days": pts(o[o.losing & (o.place == p)].value.sum()),
                                      "losing_days": int(sum(1 for d in losing if per_day.place.get(d) == p))}
                                     for p in THIRDS]
    worst = []
    for h, r in deep.head(5).iterrows():
        sel = o[(o.high == h)]
        worst.append({"high": str(h.date()), "low": str(r.low.date()), "depth": round(r.depth, 4), "coins": sorted(sel.coin.unique()),
                      "where_market_type": {k: pts(v) for k, v in sel.groupby("regime").value.sum().sort_values().items()},
                      "who": {k: pts(v) for k, v in sel.groupby("short").value.sum().sort_values().head(5).items()},
                      "market": {k: round(float(mkt.loc[[d for d in sel.day.unique() if d in mkt.index], k].mean()), 4)
                                 for k in ("market_return", "share_falling", "spread", "move_vs_usual")}})
    out["the_5_deepest_episodes"] = worst
    return out


def markdown(f):
    L = [f"# Facts, explore half ({f['coverage']['from']} to {f['coverage']['to']})", ""]
    c = f["coverage"]
    L += [f"Days {c['days']}, losing {c['losing_days']}, normal {c['normal_days']}. Coins {len(c['coins'])} "
          f"({', '.join(c['coins'])}); by year {c['coins_by_year']}. Coin-days {c['coin_days']}, without a market type "
          f"{c['coin_days_without_market_type']} ({100 * c['share_without_market_type']:.0f} %).", ""]
    L += ["## The deepest episodes", "", "| High | Low | Depth | Days to the low | Losing days (to the recovery) | Points, high to low |", "|---|---|---|---|---|---|"]
    L += [f"| {e['high']} | {e['low']} | {100 * e['depth']:.1f} % | {e['length_days']} | {e['losing_days']} | {e['points_to_the_low']:+.2f} |"
          for e in f["episodes"]["deepest"]]
    for key, title, col in (("where_market_type", "Where: the coin's market type", "regime"),
                            ("where_market_state", "Where: the whole market's state", "market_state"),
                            ("who", "Who: each held strategy", "short"), ("who_by_kind", "Who: by kind of idea", "kind")):
        L += ["", f"## {title}", "", "| | Points, losing days | Share of the loss | Points, normal days | Coin-days losing / normal | Episodes with a loss there |",
              "|---|---|---|---|---|---|"]
        L += [f"| {r[col]} | {r['points_losing_days']:+.2f} | {r['share_of_the_losing_days_loss']} | {r['points_normal_days']:+.2f} | "
              f"{r['coin_days_losing']} / {r['coin_days_normal']} | {r['episodes_with_a_loss_there']} |" for r in f[key]]
    m = f["what_the_market_did"]
    L += ["", "## What the market did", "", "| | Coins' mean return | Share falling | Spread | Move against usual |", "|---|---|---|---|---|"]
    L += [f"| {k} | {v['market_return']:+.4f} | {v['share_falling']:.3f} | {v['spread']:.4f} | {v['move_vs_usual']:.2f} |"
          for k, v in m.items() if isinstance(v, dict)]
    L += ["", f"Losing coin-days whose market type changed since the episode's high: "
              f"{m['losing coin-days whose market type changed since the episode' + chr(39) + 's high']}"]
    L += ["", "## When within an episode", "", "| Place | Points, losing days | Losing days |", "|---|---|---|"]
    L += [f"| {r['place']} | {r['points_losing_days']:+.2f} | {r['losing_days']} |" for r in f["when_within_an_episode"]]
    L += ["", "## The 5 deepest episodes", ""]
    for e in f["the_5_deepest_episodes"]:
        L += [f"- {e['high']} to {e['low']} ({100 * e['depth']:.1f} %), coins {', '.join(e['coins'])}: where {e['where_market_type']}; "
              f"who {e['who']}; market {e['market']}"]
    return "\n".join(L) + "\n"


# The sizing's frame, one row per coin-day and book (moved verbatim from reasoning/room/helper/room.py on 2026-12-18, the
# clean-up: today's chain reads it here; room/ is an earlier design).
def observations(portfolio):
    """The portfolio in the frame that sets its size (since 2026-12-14, `runs/NEED_STEP_RERUN_RUN.md`: "the portfolio's
    falls" are the falls of the series whose worst fall sets the size; the judge measured that the portfolio's own 24
    coins and the sizing's frame can disagree). The sizing's own code (`sizing.md`, combine/helper/sizing.py): the books'
    returns on the common records' coins (`Book.common_records`), weighted (`sizing.combined`, here kept book by book),
    at the coin factors and the correlation factor `sizing.factors` measures, the coins averaged day by day
    (`sizing.at_coin_factors`); the 5 deepest falls of that daily series (`compare.falls_of`). One row per coin-day and
    book: its term of the day's return in that frame (the terms of a day sum to the series), labelled with its fall
    ("fall 1" .. "fall 5", "outside") and its box: the coin's regime at the previous close (`compare.coin_regime_prev`)
    and the side of the book's previous-close position."""
    import numpy as np
    import pandas as pd
    import compare
    import portfolio_book as pb
    import sizing as sz
    B = pb.Book(538.0, portfolio)
    R, P, w = B.common_records()
    f = sz.factors(R, P, w, [c + "USD" for c in B.coins])
    cf, corr = f["coin_factor"], f["correlation_factor"]
    ret = sz.combined(R, w)
    ret = ret[ret.index.get_level_values("coin").isin(list(cf))]
    _, day = sz.at_coin_factors(ret, cf)
    series = day * corr
    falls = compare.falls_of(series)
    listed = [{"fall": f"fall {k}", **x} for k, x in enumerate(pb.falls(series.sort_index(), compare.FALLS), 1)]
    ix = ret.index
    coins = ix.get_level_values("coin")
    n_day = pd.Series(1, index=ix).groupby(level="day").transform("size").to_numpy()
    scale = pd.Series(cf).reindex(coins).to_numpy() * corr / n_day
    terms = (R.loc[ix] * w).mul(scale, axis=0)
    pos = P.loc[ix]
    long = terms.stack(future_stack=True).rename("value").reset_index()
    long.columns = ["day", "coin", "strategy", "value"]
    side = pos.stack(future_stack=True).to_numpy()
    long["side"] = np.where(side > 0, "long", np.where(side < 0, "short", "flat"))
    long = long[long.value.notna()].reset_index(drop=True)
    long["coin"] = long.coin.str[:-3]
    reg = compare.coin_regime_prev(long[["day", "coin"]].drop_duplicates())
    long = long.merge(reg[["day", "coin", "regime"]], on=["day", "coin"], how="left")
    long["regime"] = long.regime.fillna("unknown")
    long["box"] = long.regime + ", " + long.side
    long["fall"] = long.day.map(lambda d: falls.get(d, "outside"))
    check = long.groupby("day").value.sum().reindex(series.index).fillna(0.0)
    assert float((check - series).abs().max()) < 1e-9, "the terms do not sum to the sizing's series"
    return long[["day", "coin", "strategy", "value", "fall", "box", "regime"]], listed


def run(portfolio, out_dir):
    import compare
    import coins as coin_rules
    import portfolio_book as pb
    obs, _ = observations(portfolio)
    obs = obs[(obs.day >= EXPLORE_START) & (obs.day <= EXPLORE_END)].reset_index(drop=True)
    final = set(coin_rules.FINAL)
    assert not final & set(obs.coin), f"a final coin was read: {final & set(obs.coin)}"
    day = obs.groupby("day").value.sum().sort_index()
    per_day, ep = episodes(day)
    present = obs.drop_duplicates(["day", "coin"]).groupby("day").coin.apply(list)
    coins = sorted(obs.coin.unique())
    mkt = market_days(coin_returns(coins, EXPLORE_START, EXPLORE_END), present)
    state = compare.market_regime_prev(coins)["regime"]
    B = pb.Book(538.0, portfolio)
    kinds = compare.sources_of(B.rows, [k for k, v in B.weights.items() if v > 0], pb.short)
    f = facts(obs, per_day, ep, mkt, state, kinds)
    f["portfolio"] = str(portfolio)
    out_dir.mkdir(parents=True, exist_ok=True)
    days = per_day.assign(points=100 * per_day.ret, losing=per_day.ret < 0,
                          market_state=state.reindex(per_day.index).fillna("unknown")).join(mkt)
    days.drop(columns=["ret"]).to_csv(out_dir / "days.csv", float_format="%.6g")
    (out_dir / "facts.json").write_text(json.dumps(f, indent=1, default=str) + "\n")
    (out_dir / "facts.md").write_text(markdown(f))
    return f


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--campaign", required=True)
    ap.add_argument("--portfolio", default=str(LIVE))
    a = ap.parse_args(argv)
    f = run(a.portfolio, STEP / f"{a.campaign}_run")
    c = f["coverage"]
    print(f"facts {a.campaign}: {c['days']} days, {c['losing_days']} losing, {len(c['coins'])} coins, "
          f"{100 * c['share_without_market_type']:.0f} % of coin-days without a market type")
    return f


if __name__ == "__main__":
    import pinned                       # the pinned environment (common/pinned_environment.md)
    pinned.ensure()
    main()
