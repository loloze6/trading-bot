"""Dig 20, part 3's raw figures: Kraken Futures' own hourly funding of BTC and ETH, and the US Treasury's bill rates.   VENV_PYTHON carry/fetch.py   -> /root/carry (outside git)
Kraken's own: its public export since 2022-03-22 (support.kraken.com/articles/export-historical-funding-rates; found by checker B, I had missed it), only BTC's and ETH's files opened, then its rates page (one year). To 2022-09-29 the rows are 4 hours apart. No key.
Why this can't leak: finished rates, each stamped by its own hour; above.py cuts at 2026-08-31."""
import json, subprocess, time
from pathlib import Path
import pandas as pd
D = Path("/root/carry"); D.mkdir(exist_ok=True); EXPORT = "https://assets-cms.kraken.com/files/51n36hrp/facade/4b70936c1227e4ae5514cba8bf41a5561cf13bd7.zip"
def get(u):
    for i in range(5):
        r = subprocess.run(["curl", "--http1.1", "-sfL", "-m", "60", "-A", "research-client", u], capture_output=True)
        if r.returncode == 0: return r.stdout
        time.sleep(2 ** i)
    raise RuntimeError(u)
if __name__ == "__main__":
    import io, zipfile; Z = zipfile.ZipFile(io.BytesIO(get(EXPORT)))
    for c, s in (("BTC", "PF_XBTUSD"), ("ETH", "PF_ETHUSD")):
        v = pd.DataFrame(json.loads(get(f"https://futures.kraken.com/derivatives/api/v4/historicalfundingrates?symbol={s}"))["rates"]); v = pd.Series(v.relativeFundingRate.astype(float).to_numpy(), pd.to_datetime(v.timestamp).dt.tz_localize(None)); o = pd.read_csv(Z.open(f"exports/{s}.csv")); o = pd.Series(o.relative_rate.to_numpy(float), pd.to_datetime(o.timestamp)); o = o[~o.index.duplicated()].sort_index()
        j = pd.concat([o, v], axis=1).dropna(); x = pd.concat([o, v]).groupby(level=0).last(); x.to_pickle(D / f"kraken_{c}.pkl"); g = x.index.to_series().diff().dt.total_seconds() / 3600; print(c, x.index[0], x.index[-1], "| rows", len(x), "| hours between rows", g.value_counts().head(3).to_dict(), "last of 4 hours", g[g == 4].index[-1], "| both sources:", len(j), "hours, largest gap", float((j.iloc[:, 0] - j.iloc[:, 1]).abs().max()))
    for y in range(2019, 2027): (D / f"tb_{y}.csv").write_bytes(get(f"https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/{y}/all?type=daily_treasury_bill_rates&field_tdr_date_value={y}&page&_format=csv"))
