"""Direction 23: what a long paid in funding over the last 90 days, by place and coin (a cost of holding; no strategy, no price read).   VENV_PYTHON venues/funding.py      -> venues/funding.csv
Written before the result (2026-12-24). Public histories, no key. Sum of every settled rate from 2026-09-25 to 2026-12-23 inclusive, in % of the position; a year = x 365 / 90. A coin with under 85 of the 90 days on file: left out, counted.
Rates are per settlement (Kraken, Hyperliquid, dYdX, Deribit: each hour; the others each 1 to 8 hours): summed as settled. Kraken: relativeFundingRate. Deribit: interest_1h."""
import json, sys, time
from concurrent.futures import ThreadPoolExecutor
from record import *
A, Z = 1790294400000, 1798070400000      # 2026-09-25 00:00, 2026-12-24 00:00 UTC
def tries(*a):
    for i in range(6):
        try: return ask(*a)
        except Exception as e: err = e; time.sleep(2 + 3 * i)
    raise err
def rates(p, n):
    """[(ms, rate)]"""
    if p == "Kraken Futures":
        import datetime as d; return [(d.datetime.fromisoformat(r["timestamp"].replace("Z", "+00:00")).timestamp() * 1000, r["relativeFundingRate"]) for r in tries(f"https://futures.kraken.com/derivatives/api/v3/historical-funding-rates?symbol={n}")["rates"] if r.get("relativeFundingRate") is not None]
    out = []
    if p.startswith("OKX"):
        z = Z
        while True:
            d = tries(f"https://eea.okx.com/api/v5/public/funding-rate-history?instId={n}&limit=100&after={z}")["data"]; out += [(int(r["fundingTime"]), float(r["realizedRate"] or r["fundingRate"])) for r in d]; time.sleep(.25)
            if len(d) < 100 or int(d[-1]["fundingTime"]) < A: return out
            z = int(d[-1]["fundingTime"])
    if p == "Hyperliquid":
        a = A
        while True:
            d = tries("https://api.hyperliquid.xyz/info", {"type": "fundingHistory", "coin": n, "startTime": a, "endTime": Z}); out += [(r["time"], float(r["fundingRate"])) for r in d]; time.sleep(1.2)
            if len(d) < 500: return out
            a = d[-1]["time"] + 1
    if p == "Bitget":
        for k in range(1, 40):
            d = tries(f"https://api.bitget.com/api/v2/mix/market/history-fund-rate?symbol={n}&productType=USDT-FUTURES&pageSize=100&pageNo={k}")["data"]; out += [(int(r["fundingTime"]), float(r["fundingRate"])) for r in d]; time.sleep(.1)
            if len(d) < 100 or int(d[-1]["fundingTime"]) < A: return out
    if p == "Gate": return [(r["t"] * 1000, float(r["r"])) for r in tries(f"https://api.gateio.ws/api/v4/futures/usdt/funding_rate?contract={n}&limit=1000&from={A // 1000}&to={Z // 1000}")]
    if p == "KuCoin":
        for a in range(A, Z, 10 * 86400000): out += [(r["timepoint"], float(r["fundingRate"])) for r in tries(f"https://api-futures.kucoin.com/api/v1/contract/funding-rates?symbol={n}&from={a}&to={min(a + 10 * 86400000 - 1, Z)}")["data"] or []]
        return out
    if p == "dYdX":
        import datetime as d; z = Z
        while True:
            x = tries(f"https://indexer.dydx.trade/v4/historicalFunding/{n}?limit=1000&effectiveBeforeOrAt={time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime(z // 1000))}")["historicalFunding"]; t = [int(d.datetime.fromisoformat(r["effectiveAt"].replace("Z", "+00:00")).timestamp() * 1000) for r in x]; out += [(a, float(r["rate"])) for a, r in zip(t, x)]; time.sleep(.3)
            if len(x) < 2 or t[-1] < A or t[-1] >= z: return out      # the last: a page that does not go back is the end
            z = t[-1] - 1000
    if p == "Deribit":
        for a in range(A, Z, 28 * 86400000): out += [(r["timestamp"], r["interest_1h"]) for r in tries(f"https://www.deribit.com/api/v2/public/get_funding_rate_history?instrument_name={n}&start_timestamp={a}&end_timestamp={min(a + 28 * 86400000, Z)}")["result"]]
        return out
if __name__ == "__main__":
    import pandas as pd
    M = json.loads((HERE / "contracts.json").read_text())
    D = Path("/root/delay_cache/funding"); D.mkdir(exist_ok=True)
    def place(p):
        if (D / f"{p}.csv").exists(): return pd.read_csv(D / f"{p}.csv").to_dict("records")
        R = []
        for c, (n, _) in M[p].items():
            try: r = {int(t) // 60000: v for t, v in rates(p, n) if A < t <= Z + 60000}; days = len({(t * 60000 - 1) // 86400000 for t in r}); R.append({"place": p, "coin": c, "settlements": len(r), "days": days, "a long paid, % in 90 days": round(100 * sum(r.values()), 4)})
            except Exception as e: R.append({"place": p, "coin": c, "error": str(e)[:80]})
        print(p, len(R), [r for r in R if "error" in r][:2], flush=True); pd.DataFrame(R).to_csv(D / f"{p}.csv", index=False); return R
    with ThreadPoolExecutor(9) as ex: T = pd.DataFrame([r for x in ex.map(place, M) for r in x])
    T.to_csv(HERE / "funding.csv", index=False); print(T.groupby("place")[["settlements", "days"]].median()); print(T.pivot(index="coin", columns="place", values="a long paid, % in 90 days").round(2).to_string())
