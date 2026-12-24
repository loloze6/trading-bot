"""Digs 13 and 14: the days, windows and coins, drawn and committed before any price is compared.   VENV_PYTHON follow/plan.py -> follow/plan.json
- DAYS: 36, 12 a year (2024, 2025, 2026 to 08-31), seed 1314. AGITATED = the fifth of the year's days with the largest average range (high over low) of the seven coins, Kraken Futures' daily prices, no direction read: 5 days a year drawn there, 7 in the others ("calm"). In averages agitated days weigh one fifth, as in a year.
- COINS: BTC, ETH, GRT, CRV first; then LDO, INJ, ATOM.
- WINDOWS at random, for the clocks and for dig 14, one a day and a coin, the same hour of the day for all coins: BTC 6 minutes, ETH 10, the others 60 (BTC and ETH have 1 to 2.6 million order events an hour: a longer one cannot be fetched). They start at the drawn minute.
- MOVES, for dig 13, are drawn from the whole of these days, on Binance's trades alone (moves.py), by the same seed."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent)); import fast
COINS = ["BTC", "ETH", "GRT", "CRV", "LDO", "INJ", "ATOM"]; LONG = {"BTC": 6, "ETH": 10}
if __name__ == "__main__":
    d = {c: pd.read_csv(fast.cs.LOCAL / f"joined/kraken_{c}USD_1d.csv", usecols=["timestamp", "high", "low"]) for c in COINS}; r = pd.DataFrame({c: np.log(x.high / x.low).set_axis(pd.to_datetime(x.timestamp.str[:10])) for c, x in d.items()})["2024":"2026-08-31"].mean(axis=1).dropna(); g = np.random.default_rng(1314); D = []
    for y in ("2024", "2025", "2026"):
        m = r[y]; hot, cold = m[m >= m.quantile(.8)].index, m[m < m.quantile(.8)].index
        for k, days, n in (("agitated", hot, 5), ("calm", cold, 7)): D += [{"day": str(x)[:10], "kind": k, "start": f"{int(g.integers(23)):02d}:{int(g.integers(60)):02d}"} for x in g.choice(np.array(days), n, replace=False)]
    D.sort(key=lambda q: q["day"]); (HERE / "plan.json").write_text("[\n" + ",\n".join(json.dumps(q) for q in D) + "\n]\n"); print(len(D)); print("\n".join(json.dumps(q) for q in D))
