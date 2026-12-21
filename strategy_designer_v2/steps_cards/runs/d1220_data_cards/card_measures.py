"""The measures behind three data cards (session D, 2026-12-20; record: runs/D1220_DATA_CARDS_RUN.md): the funding
paid between longs and shorts, the price of leverage (the dollar lending rate), the price of money (US 2-year and
10-year yields). Each check's rule is written here before it was run; the outputs are card_measures.json.

  VENV_PYTHON -I strategy_designer_v2/steps_cards/runs/d1220_data_cards/card_measures.py CACHE_DIR

THE RULES (fixed before measuring):
Funding (trading-bot/local_data/krakenfutures_<COIN>USD_funding_1h.csv, the 24 live coins; the five final coins XLM,
SOL, UNI, LINK, SHIB: dates and counts only, never a value):
  F1 coverage: per coin, the first row, the first row of Kraken's own part (rows from 2025-12-10 09:00, hourly), the
     last row; in Kraken's part, the hours missing between its first and last row; in the stand-in part (Binance's
     settlements), a gap = more than 8 hours between two rows (a missed settlement).
  F2 outliers (19 non-final coins, Kraken's part): an hour whose rate is more than 20 times the coin's median absolute
     hourly rate; counted, with the largest.
  F3 revisions (19 non-final coins): each stored Kraken hour against a new call of Kraken's history
     (historicalfundingrates, relativeFundingRate): revised when the two differ by more than 1e-15.
Lending (trading-bot/local_data/bitfinex_fUSD_p30_1d.csv; market-wide):
  L1 coverage: first and last day, days missing between them, days at exactly 0.
  L2 revisions: each stored day against a new call of Bitfinex's daily candles (trade:1D:fUSD:p30, the close):
     revised when they differ by more than 1e-12.
  L3 outliers: a day more than 5 times the median of its calendar year, counted per year.
Yields (trading-bot/local_data/fred_DGS2_1d.csv, fred_DGS10_1d.csv; market-wide):
  Y1 coverage: first and last day, rows, US business days (Monday to Friday) missing between them.
  Y2 a second source: the US Treasury's own daily par yield curve (home.treasury.gov, the "2 Yr" and "10 Yr"
     columns, one csv a year 2016-2026): agree when the two differ by at most 0.005 percentage point; the source is
     good when at least 99 % of the common days agree. Days in one source only are counted.
  Y3 revisions: each stored day against a new call of FRED's csv: revised when they differ by more than 1e-9.
Why this cannot leak: it compares histories after the fact; no decision reads it.
"""
import io, json, sys, time, urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
LOCAL = HERE.parents[3] / "trading-bot/local_data"
LIVE = ["AAVE", "ADA", "ALGO", "ATOM", "AVAX", "BCH", "BTC", "CRV", "DOGE", "DOT", "ETH", "FIL", "GRT", "INJ", "LDO",
        "LTC", "NEAR", "TRX", "XRP", "XLM", "SOL", "UNI", "LINK", "SHIB"]
FINAL = {"XLM", "SOL", "UNI", "LINK", "SHIB"}
KRAKEN_FIRST = pd.Timestamp("2025-12-10 09:00")


def get(url, cache, name, raw=False, ua="Mozilla/5.0"):
    f = cache / name
    if not f.exists():
        h = {"User-Agent": ua} if ua else {}
        f.write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=90).read())
        time.sleep(0.5)
    b = f.read_bytes()
    return b if raw else json.loads(b)


def funding(cache):
    out = {"coins": {}}
    for c in LIVE:
        d = pd.read_csv(LOCAL / f"krakenfutures_{c}USD_funding_1h.csv", usecols=["timestamp", "funding_rate"])
        t = pd.to_datetime(d["timestamp"])
        own, stand = d[t >= KRAKEN_FIRST], d[t < KRAKEN_FIRST]
        to, ts = pd.to_datetime(own["timestamp"]), pd.to_datetime(stand["timestamp"])
        exp = int((to.max() - to.min()) / pd.Timedelta(hours=1)) + 1 if len(own) else 0
        gaps = int((ts.diff() > pd.Timedelta(hours=8)).sum()) if len(stand) else 0
        r = {"first": str(t.min()), "first_kraken_own": str(to.min()) if len(own) else None, "last": str(t.max()),
             "kraken_hours": len(own), "kraken_hours_missing": exp - len(own), "standin_rows": len(stand),
             "standin_gaps_over_8h": gaps}
        if c not in FINAL and len(own):
            v = own["funding_rate"].astype(float).values
            med = float(np.median(np.abs(v)))
            big = np.abs(v) > 20 * med
            r.update({"median_abs_rate_per_hour": med, "outlier_hours": int(big.sum()),
                      "largest_abs_rate_per_hour": float(np.abs(v).max())})
            k = "XBT" if c == "BTC" else c
            rates = get(f"https://futures.kraken.com/derivatives/api/v4/historicalfundingrates?symbol=PF_{k}USD", cache, f"kf_{c}.json")["rates"]
            new = pd.Series({pd.Timestamp(x["timestamp"]).tz_localize(None): float(x["relativeFundingRate"]) for x in rates})
            old = pd.Series(own["funding_rate"].astype(float).values, index=to.values)
            common = old.index.intersection(new.index)
            r.update({"revision_hours_compared": len(common),
                      "revision_hours_changed": int((np.abs(old[common] - new[common]) > 1e-15).sum())})
        out["coins"][c] = r
    nf = [v for k, v in out["coins"].items() if k not in FINAL]
    out["revision_total"] = [sum(v["revision_hours_compared"] for v in nf), sum(v["revision_hours_changed"] for v in nf)]
    out["outlier_total"] = sum(v["outlier_hours"] for v in nf)
    return out


def lending(cache):
    d = pd.read_csv(LOCAL / "bitfinex_fUSD_p30_1d.csv")
    day = pd.to_datetime(d["date"])
    s = pd.Series(d["bitfinex_usd_lending"].astype(float).values, index=day)
    full = pd.date_range(day.min(), day.max(), freq="D")
    rows = []
    start = int(pd.Timestamp("2016-07-01").timestamp() * 1000)
    for i in range(20):
        r = get(f"https://api-pub.bitfinex.com/v2/candles/trade:1D:fUSD:p30/hist?sort=1&limit=10000&start={start}", cache, f"bfx_lend_{i}.json")
        if not r:
            break
        rows += r
        start = r[-1][0] + 1
        if len(r) < 10000:
            break
    new = pd.Series({pd.to_datetime(x[0], unit="ms").normalize(): float(x[2]) for x in rows})
    common = s.index.intersection(new.index)
    yr = s.groupby(s.index.year)
    out = {"first": str(day.min().date()), "last": str(day.max().date()), "days": len(s),
           "missing_days": len(full) - len(s), "missing_list": [str(x.date()) for x in full.difference(day)],
           "zero_days": int((s == 0).sum()),
           "revision_days_compared": len(common), "revision_days_changed": int((np.abs(s[common] - new[common]) > 1e-12).sum()),
           "changed_examples": [(str(k.date()), float(s[k]), float(new[k])) for k in common if abs(s[k] - new[k]) > 1e-12][:5],
           "median_by_year": {int(y): float(g.median()) for y, g in yr},
           "outliers_by_year": {int(y): int((g > 5 * g.median()).sum()) for y, g in yr}}
    return out


def yields(cache):
    out = {}
    tre = []
    for y in range(2016, 2027):
        u = (f"https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/{y}/all"
             f"?type=daily_treasury_yield_curve&field_tdr_date_value={y}&page&_format=csv")
        tre.append(pd.read_csv(io.BytesIO(get(u, cache, f"treasury_{y}.csv", raw=True))))
    t = pd.concat(tre)
    t["day"] = pd.to_datetime(t["Date"])
    t = t.set_index("day")
    for col, fred_id, tcol in (("us_2y_yield", "DGS2", "2 Yr"), ("us_10y_yield", "DGS10", "10 Yr")):
        d = pd.read_csv(LOCAL / f"fred_{fred_id}_1d.csv")
        s = pd.Series(d[col].astype(float).values, index=pd.to_datetime(d["date"]))
        bdays = pd.bdate_range(s.index.min(), s.index.max())
        tr = t[tcol].astype(float).dropna()
        common = s.index.intersection(tr.index)
        diff = np.abs(s[common] - tr[common])
        nb = get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={fred_id}", cache, f"fred_{fred_id}.csv", raw=True, ua=None)
        f = pd.read_csv(io.BytesIO(nb))
        f.columns = ["day", "v"]
        f = f[f["v"] != "."]
        new = pd.Series(pd.to_numeric(f["v"]).values, index=pd.to_datetime(f["day"]))
        cr = s.index.intersection(new.index)
        out[fred_id] = {"first": str(s.index.min().date()), "last": str(s.index.max().date()), "rows": len(s),
                        "business_days_missing": len(bdays.difference(s.index)),
                        "treasury_common_days": len(common), "treasury_agree_within_0.005": int((diff <= 0.005).sum()),
                        "treasury_largest_gap": float(diff.max()),
                        "days_in_file_not_treasury": len(s.index.difference(tr.index)),
                        "treasury_days_not_in_file_within_range": len(tr[(tr.index >= s.index.min()) & (tr.index <= s.index.max())].index.difference(s.index)),
                        "revision_days_compared": len(cr), "revision_days_changed": int((np.abs(s[cr] - new[cr]) > 1e-9).sum())}
    return out


def main(cache):
    cache.mkdir(parents=True, exist_ok=True)
    res = {"measured_utc": pd.Timestamp.now("UTC").isoformat(), "funding": funding(cache), "lending": lending(cache), "yields": yields(cache)}
    (HERE / "card_measures.json").write_text(json.dumps(res, indent=1, default=str))
    f = res["funding"]
    print(pd.DataFrame(f["coins"]).T.to_string())
    print("funding revision", f["revision_total"], "outliers", f["outlier_total"])
    print(json.dumps({k: v for k, v in res["lending"].items() if k != "missing_list"}, indent=1, default=str))
    print(json.dumps(res["yields"], indent=1))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
