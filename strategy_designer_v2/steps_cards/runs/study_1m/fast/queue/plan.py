"""Direction 28: the sample, drawn and committed before any cost.   VENV_PYTHON queue/plan.py -> queue/plan.json
- Coins: those whose public history of orders stays at 220,000 events an hour or less in each of the 3 years sampled (rates.json): 12 of our 25. The busy coins are NOT in: nothing here speaks for them.
- Hours: 60 clock hours, 20 a year (2024, 2025, 2026 to 08-31), seed 28. AGITATED days = the fifth of the year's days with the largest average range (high over low) of those coins, Kraken Futures' daily prices, no direction read; 8 hours a year drawn there, 12 in the other days ("calm");
  a day is drawn once; the hour of the day at random. In each hour 3 coins, each coin 15 times in all, listed 30 days or more. 180 coin-hours.
- Orders: decided every 5 minutes in the first half of the hour (00 to 25: 6 moments, their rule is every 5 minutes; half an hour, because an hour's orders are ONE reading for the error: more hours are worth more than more moments), one purchase and one sale: 2,160 orders."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import fast
HERE = Path(__file__).resolve().parent
if __name__ == "__main__":
    R = json.loads((HERE / "rates.json").read_text()); coins = [c for c, v in R.items() if max(v.values()) <= 220 and c != "TAO"]; assert len(coins) == 12, coins
    d = {c: pd.read_csv(fast.cs.LOCAL / f"joined/kraken_{c}USD_1d.csv", usecols=["timestamp", "high", "low"]) for c in coins}; rng = pd.DataFrame({c: np.log(x.high / x.low).set_axis(pd.to_datetime(x.timestamp.str[:10])) for c, x in d.items()})["2023-11-01":"2026-08-31"]; first = {c: max(rng[c].first_valid_index(), pd.Timestamp("2024-04-12") if c == "ONDO" else pd.Timestamp("2023-01-01")) for c in coins}
    g = np.random.default_rng(28); H = []
    for y in ("2024", "2025", "2026"):
        m = rng.loc[y].mean(axis=1).dropna(); hot = m[m >= m.quantile(.8)].index; cold = m[m < m.quantile(.8)].index
        for k, days, n in (("agitated", hot, 8), ("calm", cold, 12)): H += [(pd.Timestamp(x) + pd.Timedelta(hours=int(g.integers(24))), k) for x in g.choice(np.array(days), n, replace=False)]
    H.sort(); left = {c: 15 for c in coins}; J = []
    for t, k in H:      # the coins used least so far first, ties at random
        ok = [c for c in coins if t >= first[c] + pd.Timedelta("30D")]; ok = sorted(ok, key=lambda c: (-left[c], g.random()))[:3]
        for c in ok: left[c] -= 1; J.append({"hour": str(t), "coin": c, "day": k})
    g.shuffle(J); (HERE / "plan.json").write_text("[\n" + ",\n".join(json.dumps(j) for j in J) + "\n]\n"); print(len(J), "coin-hours,", len(H), "hours | times a coin", {c: 15 - v for c, v in left.items()}, "| pages expected about", round(sum(R[j["coin"]][j["hour"][:4]] for j in J) * 1.6))
