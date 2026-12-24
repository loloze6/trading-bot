"""What a 250 USD order costs on Kraken Futures for the five live coins the study never measured (SOL, UNI, LINK, XLM, SHIB): 14 moments a coin and year, my own order book (spread_check.py).
  CACHE=DIR VENV_PYTHON two_costs.py    -> CACHE/two_costs.csv, two_costs.json     (moments drawn before any answer, seed 7; 2022 from 1 April)
Why this can't leak: a cost at a past moment, to 2026-08-31; no gain is computed."""
import json, random; from concurrent.futures import ThreadPoolExecutor; from pathlib import Path
import numpy as np, pandas as pd
from spread_check import C, one
if __name__ == "__main__":
    rnd = random.Random(7); J = []
    for y in range(2022, 2027):
        D = [str(d.date()) for d in pd.date_range("2022-04-01" if y == 2022 else f"{y}-01-01", "2026-08-31" if y == 2026 else f"{y}-12-31")]
        for c in ("SOL", "UNI", "LINK", "XLM", "SHIB"): J += [(c, int(pd.Timestamp(rnd.choice(D)).timestamp() + 3600 * rnd.randrange(24) + 20) * 1000) for _ in range(14)]
    rnd.shuffle(J)
    with ThreadPoolExecutor(6) as ex: R = list(ex.map(one, J))
    d = pd.DataFrame([(c, pd.Timestamp(t, unit="ms").year, r["250"] if r else np.nan, r["2500"] if r else np.nan) for c, t, r in R], columns=["coin", "year", "250", "2500"]); g = d.groupby(["coin", "year"])["250"]; o = pd.DataFrame({"mean": g.mean(), "error": g.std() / g.count() ** .5, "middle": g.median(), "read": g.count()}).round(2); o.to_csv(C / "two_costs.csv"); print(o.to_string()); Path(__file__).with_suffix(".json").write_text(json.dumps({f"{a} {b}": v for (a, b), v in o.to_dict("index").items()}, indent=1) + "\n")
