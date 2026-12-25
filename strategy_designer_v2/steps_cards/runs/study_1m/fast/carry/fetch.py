"""Dig 20, part 3's raw figures: Kraken Futures' own hourly funding of BTC and ETH, and the US Treasury's bill rates.   VENV_PYTHON carry/fetch.py   -> /root/carry (outside git)
Kraken's rates page gives about one year; live_preparation/funding/data/kraken holds an older copy (from 2025-11-26). Its chart service starts in 2026-02 (asked for 2022: empty) and gives the same figures, hour for hour. So 2022 to 2025-11 have NO rate of Kraken's own. No key.
Why this can't leak: finished rates, each stamped by its own hour; above.py cuts at 2026-08-31."""
import json, subprocess, time
from pathlib import Path
import pandas as pd
D = Path("/root/carry"); D.mkdir(exist_ok=True); OLD = Path(__file__).resolve().parents[6] / "live_preparation/funding/data/kraken"
def get(u):
    for i in range(5):
        r = subprocess.run(["curl", "--http1.1", "-sfL", "-m", "60", "-A", "research-client", u], capture_output=True)
        if r.returncode == 0: return r.stdout
        time.sleep(2 ** i)
    raise RuntimeError(u)
if __name__ == "__main__":
    for c, s in (("BTC", "PF_XBTUSD"), ("ETH", "PF_ETHUSD")):
        v = pd.DataFrame(json.loads(get(f"https://futures.kraken.com/derivatives/api/v4/historicalfundingrates?symbol={s}"))["rates"]); v = pd.Series(v.relativeFundingRate.astype(float).to_numpy(), pd.to_datetime(v.timestamp).dt.tz_localize(None)); o = pd.read_csv(OLD / f"{c}.csv.gz"); o = pd.Series(o.rate.to_numpy(), pd.to_datetime(o.time_utc).dt.tz_localize(None))
        j = pd.concat([o, v], axis=1).dropna(); x = pd.concat([o, v]).groupby(level=0).last(); x.to_pickle(D / f"kraken_{c}.pkl"); print(c, x.index[0], x.index[-1], "| hours", len(x), "missing", len(pd.date_range(x.index[0], x.index[-1], freq="h").difference(x.index)), "| both copies:", len(j), "hours, largest gap", float((j[0] - j[1]).abs().max()))
    for y in range(2019, 2027): (D / f"tb_{y}.csv").write_bytes(get(f"https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/{y}/all?type=daily_treasury_bill_rates&field_tdr_date_value={y}&page&_format=csv"))
