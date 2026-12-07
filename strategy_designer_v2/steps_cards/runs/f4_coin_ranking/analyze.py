"""F4 coin ranking: from the measured inputs to the filters' columns, the cost of each coin and the greedy ranking
(topic 69, steps A and B). Reads the files written by sample_books.py, fetch_data.py, fetch_fallback.py, measure_v8.py.
Writes inputs.csv (every listed coin, all columns), ranking_slip250.csv (the main ranking), ranking_slip25.csv (the same
with the 25 USD order's slippage), analysis.json (counts, peaks, cuts) and tables.md (the two tables, for the report).

  VENV_PYTHON analyze.py
"""
import csv, gzip, json, math, urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
S = 1.3                                                   # expected Sharpe per coin before costs (topic 69)
NORMAL = 0.238                                            # normal position = account / coins x 0.238 (topic 66, live factors)
ACCOUNTS = [250, 500, 1000, 2000]
SIZES = [25, 250]                                         # reference order sizes, USD
NEED = 962 + 365
YEST = datetime.now(timezone.utc).date() - timedelta(days=1)
FIRST_NEEDED = YEST - timedelta(days=NEED - 1)

PORTFOLIO25 = "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE PEPE".split()
FINAL7 = "XLM SOL DASH UNI LINK FET SHIB".split()
CAT = {"Payments / store of value": "BTC LTC XRP XLM BCH", "Smart-contract platforms": "ETH ADA ATOM ALGO TRX DOT SOL AVAX NEAR SUI",
       "Privacy": "ZEC XMR DASH", "Decentralised finance": "CRV UNI AAVE INJ LDO ONDO", "Data / infrastructure": "LINK FIL GRT",
       "AI": "FET TAO", "Meme": "DOGE SHIB PEPE", "Applications": "BAT MANA"}
CATEGORY = {c: k for k, v in CAT.items() for c in v.split()}                       # common/coins.md
# Risk types (topic 69, filter 4). The list is ours (the operator decides); sources: the venue's own category field
# ("Privacy", "Stablecoin", "DEX") and common/coins.md (Privacy: ZEC, XMR, DASH), completed by name.
RISK = {**{c: "privacy" for c in "XMR ZEC DASH ZEN".split()},
        **{c: "exchange token" for c in "BNB CRO".split()},
        **{c: "exchange token (DEX)" for c in "HYPE ASTER".split()},
        **{c: "algorithmic stablecoin ecosystem" for c in ["LUNA2"]},
        **{c: "stablecoin (venue category)" for c in "USDT USDC".split()}}   # PAXG, XAUT: tokenised gold, un-flagged by the operator 2026-12-07
# The operator's decision, 2026-12-07: these coins are excluded from the ranking.
EXCLUDED = set("ZEC DASH XMR ZEN USDT USDC BNB LUNA2".split())


def hold(url):
    return json.loads(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "research-client"}), timeout=30).read())


def book_stats(bids, asks, size):
    """Per snapshot: spread (share of mid) and slippage (share of mid) of buying and selling `size` USD, beyond half the spread."""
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
            got += take / p; need -= take
            if need <= 1e-9:
                break
        if need > 1e-9:
            out[k] = None                                                    # the stored levels do not hold the order
        else:
            avg = size / got
            out[k] = sign * (avg / mid - 1) - (a - b) / mid / 2
    return out


def corwin_schultz(g):
    """Corwin-Schultz (2012) spread from consecutive hourly high/low pairs: mean over the pairs of the estimate, negatives at 0."""
    g = g.sort_values("time")
    h, l, t = g.high.to_numpy(float), g.low.to_numpy(float), g.time.to_numpy()
    ok = (np.diff(t) == 3600) & (h[:-1] > 0) & (l[:-1] > 0) & (h[1:] > 0) & (l[1:] > 0)
    h0, h1, l0, l1 = h[:-1][ok], h[1:][ok], l[:-1][ok], l[1:][ok]
    if len(h0) < 100:
        return None, int(len(h0))
    beta = np.log(h0 / l0) ** 2 + np.log(h1 / l1) ** 2
    gamma = np.log(np.maximum(h0, h1) / np.minimum(l0, l1)) ** 2
    k = 3 - 2 * math.sqrt(2)
    alpha = (np.sqrt(2 * beta) - np.sqrt(beta)) / k - np.sqrt(gamma / k)
    sp = 2 * (np.exp(alpha) - 1) / (1 + np.exp(alpha))
    return float(np.clip(sp, 0, None).mean()), int(len(sp))


def main():
    uni = pd.DataFrame(json.loads((HERE / "universe.json").read_text())["instruments"]).set_index("symbol")
    hs = json.loads((HERE / "hourly_summary.json").read_text())["coins"]
    src = json.loads((HERE / "sources.json").read_text())["coins"]
    v8 = json.loads((HERE / "v8_measures.json").read_text())
    fees = {f["uid"]: f for f in hold("https://futures.kraken.com/derivatives/api/v3/feeschedules")["feeSchedules"]}
    (HERE / "fees.json").write_text(json.dumps(fees, indent=1) + "\n")
    T, NETLONG = v8["T_mean"], v8["net_long_share"]

    # ---- daily closes: futures first, then Kraken spot, then Binance (filter 2)
    fut = pd.read_csv(HERE / "daily_futures.csv.gz", parse_dates=["day"])
    oth = pd.read_csv(HERE / "daily_other.csv.gz", parse_dates=["day"])
    closes, chosen = {}, {}
    for sym, d in src.items():
        for name, key in (("Kraken Futures", "futures"), ("Kraken spot", "kraken_spot"), ("Binance", "binance")):
            if d.get(key, {}).get("covered"):
                chosen[sym] = (name, d[key]["first_day"]); break
        else:
            best = max(((d[k]["days"], n, d[k]["first_day"]) for n, k in (("Kraken Futures", "futures"), ("Kraken spot", "kraken_spot"), ("Binance", "binance")) if k in d), default=(0, "none", None))
            chosen[sym] = (None, best)
    for sym, (name, _) in chosen.items():
        if name == "Kraken Futures":
            g = fut[fut.symbol == sym]
        elif name:
            g = oth[(oth.symbol == sym) & (oth.source == {"Kraken spot": "kraken_spot", "Binance": "binance"}[name])]
        else:
            continue
        s = g.set_index("day").close
        closes[sym] = s[s.index <= pd.Timestamp(YEST)]
    px = pd.DataFrame(closes).sort_index()
    px = px.reindex(pd.date_range(px.index.min(), pd.Timestamp(YEST)))
    ret = px.pct_change(fill_method=None)                                     # a return across a missing day is a hole, not a return

    # ---- sigma (365 d) and correlations (730 d)
    r365, r730 = ret.iloc[-365:], ret.iloc[-730:]
    sigma = r365.std() * math.sqrt(365)
    n365 = r365.count()
    corr = r730.corr(min_periods=180)
    # ---- order books
    snaps = {}
    with gzip.open(HERE / "books_rerun.jsonl.gz", "rt") as f:
        for line in f:
            r = json.loads(line)
            snaps.setdefault(r["symbol"], []).append(r)
    # ---- funding, last 365 days
    fd = pd.read_csv(HERE / "funding.csv.gz", parse_dates=["timestamp"])
    fd["timestamp"] = fd.timestamp.dt.tz_localize(None) if fd.timestamp.dt.tz is None else fd.timestamp.dt.tz_convert(None)
    end = fd.timestamp.max()

    hl = pd.read_csv(HERE / "hourly_hl.csv.gz")
    cs = {sym: corwin_schultz(g) for sym, g in hl.groupby("symbol")}
    rows = []
    for sym, u in uni.iterrows():
        row = {"symbol": sym, "coin": u.coin, "listed": True, "tradeable": bool(u.tradeable)}
        nm, info = chosen.get(sym, (None, (0, "none", None)))
        row["f2_source"] = nm
        if nm:
            row["f2_first_day"] = info
        else:
            row["f2_best_days"], row["f2_best_source"], row["f2_best_first"] = info
        row["f2_pass"] = bool(nm)
        h = hs.get(sym, {})
        row["f3_first_hour"] = h.get("first_hour"); row["f3_covers_962"] = h.get("covers_from_start"); row["f3_holes"] = h.get("holes")
        row["f3_longest_hole_h"] = h.get("longest_hole_hours"); row["f3_warmup_d"] = h.get("warmup_days_since_last_hole")
        row["f3_warmup_d_over1dhole"] = h.get("warmup_days_since_last_hole_over_1_day")
        row["risk"] = RISK.get(u.coin, "")
        row["category"] = CATEGORY.get(u.coin) or f"venue: {u.category_venue}"
        row["v8_group"] = "portfolio25" if u.coin in PORTFOLIO25 else "final7" if u.coin in FINAL7 else ""
        # fee
        fee = fees[u.fee_schedule]["tiers"][0]["takerFee"] / 100 if u.fee_schedule in fees else None
        row["fee"] = fee
        # book
        sn = snaps.get(sym, [])
        ok = [s for s in sn if "bids" in s]
        row["snapshots"] = len(ok)
        if ok:
            t = sorted(datetime.fromisoformat(s["t"]) for s in ok)
            row["span_h"] = round((t[-1] - t[0]).total_seconds() / 3600, 2)
        for size in SIZES:
            st = [book_stats(s["bids"], s["asks"], size) for s in ok]
            st = [x for x in st if x]
            if size == SIZES[0]:
                sp = [x["spread"] for x in st]
                row["spread"] = float(np.median(sp)) if sp else None
                row["spread_p25"] = float(np.percentile(sp, 25)) if sp else None
                row["spread_p75"] = float(np.percentile(sp, 75)) if sp else None
                row["spread_valid_snapshots"] = len(sp)
            sl = [max(0.0, (x["buy"] + x["sell"]) / 2) for x in st if x["buy"] is not None and x["sell"] is not None]   # float noise below 0 is 0
            row[f"slip{size}"] = float(np.median(sl)) if len(sl) * 2 > len(st) and sl else None
            row[f"slip{size}_unfilled"] = len(st) - len(sl)
        row["spread_snapshot"] = row["spread"]
        c = cs.get(sym, (None, 0))
        row["spread_cs"], row["cs_pairs"] = c
        row["spread"] = row["spread_snapshot"]            # the ranking uses the median of the order-book snapshots; the CS estimate is not used
        row["spread_source"] = "book median"
        a_, b_ = row["spread_cs"], row["spread_snapshot"]
        row["spread_disagree_x2"] = bool(a_ and b_ and (max(a_, b_) / max(min(a_, b_), 1e-9) > 2))
        # funding
        g = fd[(fd.symbol == sym) & (fd.timestamp > end - pd.Timedelta(days=365))]
        row["funding_hours"] = len(g)
        row["funding_year"] = float(g.relative_rate.mean() * 8760) if len(g) else None       # signed, positive = longs pay
        row["funding_days_covered"] = round(len(g) / 24, 1)
        # sigma
        row["sigma"] = float(sigma[sym]) if sym in sigma.index and n365[sym] >= 2 else None
        row["sigma_days"] = int(n365[sym]) if sym in n365.index else 0
        # units
        row["step"] = u.step; row["price"] = u.price; row["unit_usd"] = u.step * u.price
        rows.append(row)
    df = pd.DataFrame(rows).set_index("symbol")

    # ---- step A
    df["funding_signed_use"] = df.funding_year * NETLONG                 # for reading only
    df["funding_use"] = df.funding_signed_use.clip(lower=0)          # funding counted only as a cost, never as income
    # variants: (key, spread column, slippage column). The first two follow the brief (Corwin-Schultz spread; 250 USD
    # slippage, then 25 USD); the third is added by us: the order-book spread (the check) instead of the estimate.
    VARIANTS = [("slip250", "spread", "slip250"), ("slip25", "spread", "slip25")]
    for key, sp, sl in VARIANTS:
        df[f"trade_cost{key}"] = 0.5 * df[sp] + df[sl] + df.fee
        df[f"cost{key}_trade_part"] = T * df[f"trade_cost{key}"] / df.sigma
        df[f"cost{key}_funding_part"] = df.funding_use / df.sigma
        df[f"cost{key}"] = df[f"cost{key}_trade_part"] + df[f"cost{key}_funding_part"]
        df[f"net{key}"] = S - df[f"cost{key}"]
    df["ranked_input_ok"] = df.f2_pass & df[["slip250", "slip25", "spread", "sigma", "funding_year", "fee"]].notna().all(axis=1)
    df.to_csv(HERE / "inputs.csv")

    df["excluded_by_operator"] = df.coin.isin(EXCLUDED)
    cand = df[df.ranked_input_ok & ~df.excluded_by_operator].index.tolist()
    ok_c = corr.reindex(index=cand, columns=cand)
    missing_pairs = int(ok_c.isna().sum().sum())
    fill = float(np.nanmedian(ok_c.to_numpy()[np.triu_indices(len(cand), 1)]))
    R = ok_c.fillna(fill).to_numpy(); np.fill_diagonal(R, 1.0)

    def greedy(net):
        net = np.asarray(net, float); n = len(net)
        chosen_ = [int(np.argmax(net))]; scores = []
        sum_net, sum_rho = net[chosen_[0]], 1.0
        scores.append(sum_net / math.sqrt(sum_rho))
        left = set(range(n)) - set(chosen_)
        while left:
            best, bs = None, -1e18
            for c in left:
                rho = sum_rho + 1 + 2 * R[c, chosen_].sum()
                sc = (sum_net + net[c]) / math.sqrt(rho)
                if sc > bs: best, bs = c, sc
            sum_rho += 1 + 2 * R[best, chosen_].sum(); sum_net += net[best]; chosen_.append(best); left.discard(best); scores.append(bs)
        return chosen_, scores

    out = {"measured_utc": datetime.now(timezone.utc).isoformat(), "S": S, "T": T, "net_long_share": NETLONG, "universe": int(len(df)),
           "last_day": YEST.isoformat(), "first_needed_day": FIRST_NEEDED.isoformat(), "missing_correlation_pairs_filled_with_median": missing_pairs}
    tables = {}
    for size, sp_name, _ in VARIANTS:
        order, scores = greedy(df.loc[cand, f"net{size}"].to_numpy())
        rk = df.loc[[cand[i] for i in order]].copy()
        rk.insert(0, "rank", range(1, len(rk) + 1)); rk["score"] = scores
        # rho to the set already taken: mean correlation with the coins above
        for A in ACCOUNTS:
            rk[f"units_{A}"] = A / rk["rank"] * NORMAL / rk.unit_usd
        peak = int(np.argmax(scores)) + 1
        below = {A: (int(rk[rk[f"units_{A}"] < 3]["rank"].min()) if (rk[f"units_{A}"] < 3).any() else None) for A in ACCOUNTS}
        # the largest k such that the k-th coin still has >= 3 units, and the count of coins below 3 among the first `peak`
        below_in_peak = {A: int((rk.head(peak)[f"units_{A}"] < 3).sum()) for A in ACCOUNTS}
        out[size] = {"spread_used": sp_name, "candidates": len(cand), "peak_rank": peak, "peak_score": round(scores[peak - 1], 4), "score_at_end": round(scores[-1], 4),
                              "first_rank_units_below_3": below, "coins_below_3_units_within_peak": below_in_peak,
                              "first30": [(r.coin, round(r[f"net{size}"], 3)) for _, r in rk.head(30).iterrows()]}
        rk.to_csv(HERE / f"ranking_{size}.csv")
        tables[size] = (rk, peak, below)
    # ---- counts per filter
    out["filters"] = {"1_listed_tradeable": int(df.tradeable.sum()),
                      "2_data_covers_1327d": int(df.f2_pass.sum()),
                      "2_by_source": df[df.f2_pass].f2_source.value_counts().to_dict(),
                      "2_fail": int((~df.f2_pass).sum()),
                      "2_pass_but_missing_input": int((df.f2_pass & ~df.ranked_input_ok).sum()),
                      "excluded_by_operator": int((df.ranked_input_ok & df.excluded_by_operator).sum()), "ranked": len(cand),
                      "3_covers_962_from_start": int(df[df.f2_pass].f3_covers_962.sum()), "3_no_hole_at_all_among_ranked": int((df.loc[cand].f3_holes == 0).sum()),
                      "3_with_hole_among_ranked": int((df.loc[cand].f3_holes > 0).sum()),
                      "4_risk_flagged_among_ranked": int((df.loc[cand].risk != "").sum()),
                      "4_risk_flagged_all": int((df.risk != "").sum())}
    out["input_quality"] = {"snapshots_min_max": [int(df.snapshots.min()), int(df.snapshots.max())], "span_h_min": float(df.span_h.min()) if "span_h" in df else None,
                            "cs_vs_book_over_2x_among_ranked": int(df.loc[cand].spread_disagree_x2.sum()), "snapshot_rounds_min_max": [int(df.loc[cand].snapshots.min()), int(df.loc[cand].snapshots.max())], "coins_without_book": int((df.snapshots == 0).sum()),
                            "cs_median_over_book_median": float(df.loc[cand].spread_cs.median() / df.loc[cand].spread_snapshot.median()), "slip250_unfilled_coins": int((df.slip250.isna() & (df.snapshots > 0)).sum()), "fee_values": sorted(set(df.fee.dropna().round(6))),
                            "spread_median_of_medians": float(df.loc[cand].spread.median()), "sigma_median": float(df.loc[cand].sigma.median())}
    (HERE / "analysis.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
    print(json.dumps(out, indent=1, default=str))
    # ---- tables.md
    with open(HERE / "tables.md", "w") as f:
        titles = {"slip250": "MAIN: order-book spread (median of 12), 250 USD order's slippage, funding as a cost only", "slip25": "Same with the 25 USD order's slippage"}
        for size, _, _ in VARIANTS:
            rk, peak, below = tables[size]
            f.write(f"\n### {titles[size]} ({len(rk)} coins; score peaks at rank {peak})\n\n")
            f.write("| rank | coin | category | spread book bp | CS bp (not used) | net | trade cost | funding cost (signed value) | cost | score | u250 | u500 | u1000 | u2000 | source | warm-up d | risk | v8 |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|\n")
            for _, r in rk.iterrows():
                mark = " **peak**" if r["rank"] == peak else ""
                us = " | ".join((f"{r[f'units_{A}']:.1f}" + ("*" if r[f"units_{A}"] < 3 else "")) for A in ACCOUNTS)
                f.write(f"| {r['rank']}{mark} | {r.coin} | {r.category} | {r.spread_snapshot*1e4:.1f} | {r.spread_cs*1e4:.1f} | {r[f'net{size}']:.2f} | {r[f'cost{size}_trade_part']:.2f} | {r[f'cost{size}_funding_part']:.2f} ({r.funding_signed_use / r.sigma:+.2f}) | {r[f'cost{size}']:.2f} | {r.score:.2f} | {us} | {r.f2_source} | {r.f3_warmup_d:.0f} | {r.risk if isinstance(r.risk, str) else ''} | {r.v8_group if isinstance(r.v8_group, str) else ''} |\n")


if __name__ == "__main__":
    main()
