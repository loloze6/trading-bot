"""Direction 21, part 3: how much history the coins of list (a) had when their quarter began (perpetual, or spot of the same coin before it).   CACHE=DIR VENV_PYTHON moving_young.py -> moving_young.json
A strategy that looks at the year's agitation needs about 475 days (90 + 365 + 20); a coin without them is left out of it, so its share of 25 works less.
Why this can't leak: first days of files only; no price is used."""
import json, os; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
import pandas as pd, fetch_all_15m as A
from moving_lists import base
L = json.loads(Path(__file__).with_name("moving_lists.json").read_text())["a"]; P = sorted({p for v in L.values() for p in v}); D = Path(os.environ["CACHE"]) / "perp1d"
def first(p):
    a = pd.read_pickle(D / f"{p}.pkl").index[0]; k = [x for x in A.ls(f"data/spot/monthly/klines/{base(p)}USDT/1d/", "Key") if x.endswith(".zip")]; b = pd.Timestamp(k[0][-11:-4] + "-01") if k else a; return min(a, b)
with ThreadPoolExecutor(12) as ex: F = dict(zip(P, ex.map(first, P)))
ours = set("BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE PEPE".split()); out = {}
for q, v in L.items(): s = pd.Period(q, "Q").start_time; y = [p for p in v if (s - F[p]).days < 475]; out[q] = {"under 475 days": len(y), "which": y, "of the 25 research coins": sum(base(p) in ours for p in v)}; print(q, out[q])
Path(__file__).with_suffix(".json").write_text(json.dumps(out, indent=0) + "\n")
