"""coin_choice, the ranking (card: ../../coin_choice.md, topic 69's steps A and B): from the measured inputs of the
venue's perpetuals (measure.py) to the hard filters, each coin's cost in Sharpe units and the greedy ranking.
Moved from branch f4-coin-ranking's runs/f4_coin_ranking/analyze.py (2026-12-07); the same formulas, with two fixes:
- units are not a cut (fix 1): the ranking shows each coin's unit in USD; units per normal position are read from the
  sizing of a list (backtest.py), never from fixed factors;
- each coin's data source is chosen by one rule (fix 2, `source_rule`) and named.
Pure functions (tested in test_coin_choice.py): book_stats, trade_cost, sharpe_cost, greedy, source_rule.
"""
import gzip, json, math
from datetime import date
from pathlib import Path
import numpy as np
import pandas as pd

S = 1.3                       # expected Sharpe per coin before costs (topic 69, assumption 1: v8 2.07 / 1.61)
WARM_DAYS = 962               # v8's longest warm-up (topic 69, filter 3)
NEED_DAYS = WARM_DAYS + 365   # filter 2: the warm-up plus a year
SOURCES = ("futures", "kraken_spot", "binance")          # the venue's futures first (fix 2)
NAMES = {"futures": "Kraken Futures", "kraken_spot": "Kraken spot", "binance": "Binance spot"}
# Risk types (topic 69, filter 4), flagged for the operator; EXCLUDED: the operator's decision (2026-12-07).
RISK = {**{c: "privacy" for c in "XMR ZEC DASH ZEN".split()}, **{c: "exchange token" for c in "BNB CRO".split()},
        **{c: "exchange token (DEX)" for c in "HYPE ASTER".split()}, "LUNA2": "algorithmic stablecoin ecosystem",
        **{c: "stablecoin (venue category)" for c in "USDT USDC".split()}}
EXCLUDED = set("ZEC DASH XMR ZEN USDT USDC BNB LUNA2".split())
CAT = {"Payments / store of value": "BTC LTC XRP XLM BCH", "Smart-contract platforms": "ETH ADA ATOM ALGO TRX DOT SOL AVAX NEAR SUI",
       "Privacy": "ZEC XMR DASH", "Decentralised finance": "CRV UNI AAVE INJ LDO ONDO", "Data / infrastructure": "LINK FIL GRT",
       "AI": "FET TAO", "Meme": "DOGE SHIB PEPE", "Applications": "BAT MANA"}
CATEGORY = {c: k for k, v in CAT.items() for c in v.split()}


def book_stats(bids, asks, size):
    """One order-book snapshot: the spread (share of mid) and the slippage of buying and of selling `size` USD beyond
    half the spread (share of mid); None for a side the stored levels cannot fill."""
    if not bids or not asks:
        return None
    b, a = bids[0][0], asks[0][0]
    if b <= 0 or a <= b:
        return None
    mid = (a + b) / 2
    out = {"spread": (a - b) / mid}
    for k, side, sign in (("buy", asks, 1), ("sell", bids, -1)):
        need, got = float(size), 0.0
        for p, q in side:
            take = min(need, p * q)
            got += take / p
            need -= take
            if need <= 1e-9:
                break
        out[k] = None if need > 1e-9 else sign * (size / got / mid - 1) - (a - b) / mid / 2
    return out


def trade_cost(spread, slippage, fee):
    """The cost of one trade, as a share of the price: half the spread, the slippage at the order size, the fee."""
    return 0.5 * spread + slippage + fee


def sharpe_cost(turnover, one_trade, funding_cost, sigma):
    """Topic 69, step A: the yearly cost in Sharpe units = turnover x one trade's cost / volatility + funding paid /
    volatility (funding counted only as a cost)."""
    return turnover * one_trade / sigma + max(funding_cost, 0.0) / sigma


def greedy(net, R):
    """Topic 69, step B: start with the highest net; add, each step, the coin that raises score = sum(net) /
    sqrt(sum of the correlation matrix over the set) most (or lowers it least). Returns (order, scores)."""
    net = np.asarray(net, float)
    chosen = [int(np.argmax(net))]
    sum_net, sum_rho, scores = net[chosen[0]], 1.0, [float(net[chosen[0]])]
    left = set(range(len(net))) - set(chosen)
    while left:
        best, bs = None, -1e18
        for c in sorted(left):
            sc = (sum_net + net[c]) / math.sqrt(sum_rho + 1 + 2 * R[c, chosen].sum())
            if sc > bs:
                best, bs = c, sc
        sum_rho += 1 + 2 * R[best, chosen].sum()
        sum_net += net[best]
        chosen.append(best)
        left.discard(best)
        scores.append(float(bs))
    return chosen, scores


def source_rule(histories, need_days=NEED_DAYS):
    """Fix 2: the source of a coin's prices, one rule for filter 2 and for its backtest files. `histories`: {source:
    {"first_day", "days"}} for the coin itself on the venue's futures, the venue's spot market and Binance's spot
    market. The venue's futures when its history covers the need (warm-up + a year); else the source with the longest
    history (most days; on a tie, the order of SOURCES). Returns (source or None, covers)."""
    have = {s: h for s, h in histories.items() if h and h.get("days")}
    if not have:
        return None, False
    if have.get("futures", {}).get("days", 0) >= need_days:
        return "futures", True
    best = max(have, key=lambda s: (have[s]["days"], -SOURCES.index(s)))
    return best, have[best]["days"] >= need_days


def rank(inputs, turnover=None, net_long=None, size=250):
    """The ranking from a folder of measured inputs (measure.py's files). Returns (table of every listed coin with the
    filters and costs, ranked candidates in order with score, counts)."""
    inputs = Path(inputs)
    uni = pd.DataFrame(json.loads((inputs / "universe.json").read_text())["instruments"]).set_index("symbol")
    hs = json.loads((inputs / "hourly_summary.json").read_text())["coins"]
    src = json.loads((inputs / "sources.json").read_text())["coins"]
    v8 = json.loads((inputs / "v8_measures.json").read_text())
    fees = json.loads((inputs / "fees.json").read_text())
    T = turnover if turnover is not None else v8["T_mean"]
    NETLONG = net_long if net_long is not None else v8["net_long_share"]
    last = date.fromisoformat(json.loads((inputs / "measured.json").read_text())["last_day"]) if (inputs / "measured.json").exists() \
        else date.fromisoformat(json.loads((inputs / "analysis.json").read_text())["last_day"])
    fut = pd.read_csv(inputs / "daily_futures.csv.gz", parse_dates=["day"])
    oth = pd.read_csv(inputs / "daily_other.csv.gz", parse_dates=["day"])
    chosen = {sym: source_rule({k: d.get(k) for k in SOURCES}) for sym, d in src.items()}
    closes = {}
    for sym, (s, covers) in chosen.items():
        if not covers:
            continue
        g = fut[fut.symbol == sym] if s == "futures" else oth[(oth.symbol == sym) & (oth.source == s)]
        x = g.set_index("day").close
        closes[sym] = x[x.index <= pd.Timestamp(last)]
    px = pd.DataFrame(closes).sort_index()
    px = px.reindex(pd.date_range(px.index.min(), pd.Timestamp(last)))
    ret = px.pct_change(fill_method=None)                      # a return across a missing day is a hole, not a return
    r365, r730 = ret.iloc[-365:], ret.iloc[-730:]
    sigma, n365, corr = r365.std() * math.sqrt(365), r365.count(), r730.corr(min_periods=180)
    snaps = {}
    with gzip.open(inputs / "books.jsonl.gz", "rt") as f:
        for line in f:
            r = json.loads(line)
            snaps.setdefault(r["symbol"], []).append(r)
    fd = pd.read_csv(inputs / "funding.csv.gz", parse_dates=["timestamp"])
    fd["timestamp"] = fd.timestamp.dt.tz_localize(None) if fd.timestamp.dt.tz is None else fd.timestamp.dt.tz_convert(None)
    end = fd.timestamp.max()
    rows = []
    for sym, u in uni.iterrows():
        s, covers = chosen.get(sym, (None, False))
        d = src.get(sym, {})
        row = {"symbol": sym, "coin": u.coin, "tradeable": bool(u.tradeable), "f2_source": NAMES.get(s, "none"),
               "f2_first_day": (d.get(s) or {}).get("first_day"), "f2_days": (d.get(s) or {}).get("days"), "f2_pass": covers}
        h = hs.get(sym, {})
        row.update({"f3_first_hour": h.get("first_hour"), "f3_covers_962": bool(h.get("covers_from_start")),
                    "f3_warmup_d": h.get("warmup_days_since_last_hole")})
        row["risk"], row["excluded_by_operator"] = RISK.get(u.coin, ""), u.coin in EXCLUDED
        row["category"] = CATEGORY.get(u.coin) or f"venue: {u.category_venue}"
        row["fee"] = fees[u.fee_schedule]["tiers"][0]["takerFee"] / 100 if u.fee_schedule in fees else None
        ok = [x for x in snaps.get(sym, []) if "bids" in x]
        row["snapshots"] = len(ok)
        for sz in (25, 250):
            st = [b for b in (book_stats(x["bids"], x["asks"], sz) for x in ok) if b]
            if sz == 25:
                sp = [b["spread"] for b in st]
                row["spread"] = float(np.median(sp)) if sp else None
            sl = [max(0.0, (b["buy"] + b["sell"]) / 2) for b in st if b["buy"] is not None and b["sell"] is not None]
            row[f"slip{sz}"] = float(np.median(sl)) if sl and len(sl) * 2 > len(st) else None
        g = fd[(fd.symbol == sym) & (fd.timestamp > end - pd.Timedelta(days=365))]
        row["funding_year"] = float(g.relative_rate.mean() * 8760) if len(g) else None
        row["sigma"] = float(sigma[sym]) if sym in sigma.index and n365[sym] >= 2 else None
        row["step"], row["price"], row["unit_usd"] = u.step, u.price, u.step * u.price
        rows.append(row)
    df = pd.DataFrame(rows).set_index("symbol")
    df["funding_cost"] = (df.funding_year * NETLONG).clip(lower=0)
    df["one_trade"] = trade_cost(df.spread, df[f"slip{size}"], df.fee)
    df["cost"] = [sharpe_cost(T, a, f, s) if pd.notna(a) and pd.notna(s) and pd.notna(f) else np.nan
                  for a, f, s in zip(df.one_trade, df.funding_cost, df.sigma)]
    df["net"] = S - df.cost
    df["inputs_ok"] = df.f2_pass & df[["spread", f"slip{size}", "sigma", "funding_year", "fee"]].notna().all(axis=1)
    return df, corr, {"S": S, "T": T, "net_long_share": NETLONG, "last_day": str(last), "size_usd": size}


def ranked(df, corr, full_history_only=True):
    """The candidates (inputs measured, not excluded by the operator; with `full_history_only`, the venue's own history
    covers the warm-up: filter 3) in the greedy order, with the score at each rank."""
    keep = df.inputs_ok & ~df.excluded_by_operator & (df.f3_covers_962 if full_history_only else True)
    cand = df[keep].index.tolist()
    c = corr.reindex(index=cand, columns=cand)
    fill = float(np.nanmedian(c.to_numpy()[np.triu_indices(len(cand), 1)]))
    R = c.fillna(fill).to_numpy()
    np.fill_diagonal(R, 1.0)
    order, scores = greedy(df.loc[cand, "net"].to_numpy(), R)
    rk = df.loc[[cand[i] for i in order]].copy()
    rk.insert(0, "rank", range(1, len(rk) + 1))
    rk["score"] = scores
    return rk, {"candidates": len(cand), "missing_correlation_pairs_filled_with_median": int(c.isna().sum().sum()),
                "peak_rank": int(np.argmax(scores)) + 1, "peak_score": round(max(scores), 4)}
