"""B16 (runs/B16_RUN.md): the stronger coins of the last weeks against the weaker ones, on the portfolio coins' daily
files. No model call, no engine. Prints the tables and writes between_coins.csv (one row per lookback and year).

WHY THIS CANNOT LEAK: a decision day's ranking reads closes up to that day only; the week's return starts at that
close. Only the research windows' days are read; the coins come from portfolio_group() (no final coin)."""
import csv, json, sys
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "common"))
import coins  # noqa: E402

HOLD, LOOKBACKS, MAIN, MIN_COINS = 7, (7, 28, 84), 28, 6
COST = json.loads((STEPS.parents[1] / "trading-bot/config/cost_model.json").read_text())["kraken"]["futures"]


def cost_rate(coin):
    s = COST["slippage_bps"]
    return (COST["fee_bps"] + s.get(f"{coin}USD", s["default"])) / 1e4


def closes():
    wins = json.loads(coins.WINDOWS.read_text())
    start, end = wins[0]["test"]["start"][:10], wins[-1]["test"]["end"][:10]
    cols = {}
    for c in coins.portfolio_group():
        d = pd.read_csv(coins.DATA / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"])
        d["timestamp"] = pd.to_datetime(d["timestamp"].astype(str).str[:10])
        s = d.set_index("timestamp")["close"].astype(float)
        first = pd.Timestamp(s.index[0]) + pd.Timedelta(days=coins.LISTING_DAYS)       # a coin counts from its 91st day
        cols[c] = s[s.index >= first]
    px = pd.DataFrame(cols).sort_index()
    px = px.reindex(pd.date_range(px.index[0], px.index[-1])).ffill(limit=1)   # a hole of one day is ignored
    return px, pd.Timestamp(start), pd.Timestamp(end)


def weeks(px, start, end, look):
    rows, prev = [], {}
    days = pd.date_range(start, end - pd.Timedelta(days=HOLD), freq=f"{HOLD}D")
    for t in days:
        if t not in px.index or t - pd.Timedelta(days=look) not in px.index:
            continue
        now, then, nxt = px.loc[t], px.loc[t - pd.Timedelta(days=look)], px.loc[t + pd.Timedelta(days=HOLD)]
        ok = now.notna() & then.notna() & nxt.notna()       # nxt: a coin with no close a week later has no return to count
        ok &= px.loc[t - pd.Timedelta(days=look):t].notna().all()         # its history covers the lookback
        names = list(ok[ok].index)
        if len(names) < MIN_COINS:
            prev = {}
            continue
        past = (now[names] / then[names] - 1).sort_values()
        fwd = nxt[names] / now[names] - 1
        k = len(names) // 3
        low, top = list(past.index[:k]), list(past.index[-k:])
        w = {**{c: 0.5 / k for c in top}, **{c: -0.5 / k for c in low}}
        cost = sum(abs(w.get(c, 0) - prev.get(c, 0)) * cost_rate(c) for c in set(w) | set(prev))
        prev = w
        gross = (fwd[top].mean() - fwd[low].mean()) / 2
        rows.append({"day": t, "year": t.year, "coins": len(names), "gross": gross, "net": gross - cost, "cost": cost,
                     "long_leg": fwd[top].mean() - fwd.mean(), "short_leg": fwd.mean() - fwd[low].mean(),
                     "holding": fwd.mean()})
    return pd.DataFrame(rows)


def line(d):
    n, m, s = len(d), d["net"].mean(), d["net"].std(ddof=1)
    per_year = 365.25 / HOLD
    return {"weeks": n, "coins_median": int(d["coins"].median()), "weekly_net_pct": 100 * m,
            "t": m / s * np.sqrt(n) if s > 0 else float("nan"), "sharpe": m / s * np.sqrt(per_year) if s > 0 else float("nan"),
            "return_pct": 100 * ((1 + d["net"]).prod() - 1), "gross_return_pct": 100 * ((1 + d["gross"]).prod() - 1),
            "long_leg_weekly_pct": 100 * d["long_leg"].mean(), "short_leg_weekly_pct": 100 * d["short_leg"].mean(),
            "holding_return_pct": 100 * ((1 + d["holding"]).prod() - 1)}


def main():
    px, start, end = closes()
    out = []
    for look in LOOKBACKS:
        d = weeks(px, start, end, look)
        print(f"\n== ranked on the last {look} days{' (the main measure)' if look == MAIN else ''}; held {HOLD} days; after costs")
        print(f"{'year':>6} {'weeks':>5} {'coins':>5} {'weekly %':>8} {'t':>6} {'Sharpe':>6} {'return %':>9} {'before costs %':>14} {'long leg %/wk':>13} {'short leg %/wk':>14} {'holding %':>10}")
        for name, sel in [(str(y), d[d.year == y]) for y in sorted(d.year.unique())] + [("all", d)]:
            if len(sel) < 2:
                continue
            r = line(sel)
            out.append({"lookback_days": look, "year": name, **{k: round(v, 3) if isinstance(v, float) else v for k, v in r.items()}})
            print(f"{name:>6} {r['weeks']:5d} {r['coins_median']:5d} {r['weekly_net_pct']:8.2f} {r['t']:6.2f} {r['sharpe']:6.2f} {r['return_pct']:9.1f} {r['gross_return_pct']:14.1f} {r['long_leg_weekly_pct']:13.2f} {r['short_leg_weekly_pct']:14.2f} {r['holding_return_pct']:10.1f}")
    with open(HERE / "between_coins.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)


if __name__ == "__main__":
    main()
