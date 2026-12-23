"""The machine's shapes, fourth round: coin against coin, and traded slowly (direction 4, part B). Written and committed BEFORE any result (2026-12-24).
  VENV_PYTHON -W ignore patterns/shapes4.py
WHY: E (share/shape_gain.py) ranks what follows on every coin (rank correlation 0.04 to 0.05), but a trade of one coin carries the whole market's noise, and going in and out eats 19 bps of 22 to 30.
THE RULE: each hour, E in the coin's own swing, minus the coins' average, over their spread that hour (5 coins at least); only where it is beyond 1, cut at 2, halved; the position is the average of the
last K hours' of these, minus the coins' average position (as much long as short).
- rel6   K = 6 hours, the time E speaks of       - rel24  K = 24 hours: a quarter of the trades, if E still says something after 6 hours
2 variants: 170 + 2 = 172. THE BAR: t 3.6 after costs, one bar late, 3 of 4 years, on Binance's prices AND Kraken's.
EXPECTED: rel6 real before costs, fails after; rel24 nearer to pay, t 1 to 2. If both fail, shapes alone are closed at this cost; what is left of them is direction 2's to use.
Why this can't leak: E's own note; the averages are of the same hour's coins and of hours already closed."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE / "share")]
import numpy as np, pandas as pd, checks, shape_gain; from beliefs import fast
def position(E, C, K):
    r = np.log(C).diff(); z = E / r.rolling(100, min_periods=80).std(); z = z.where(z.count(axis=1) >= 5); z = z.sub(z.mean(axis=1), axis=0).div(z.std(axis=1), axis=0)
    q = (z.clip(-2, 2) / 2).where(z.abs() > 1, 0).fillna(0).rolling(K, min_periods=1).mean().where(C.notna()); return q.sub(q.mean(axis=1), axis=0).where(q.count(axis=1) >= 5, 0)
if __name__ == "__main__":
    O = []
    for s in ("binance", "kraken"):
        px = checks.get(s, "1h"); E = shape_gain.expected(s).astype(float); C = px["close"]; n = len(C) * 2 // 3
        for K in (6, 24):
            p = position(E, C, K); assert np.allclose(position(E[:n], C[:n], K).fillna(0).values, p[:n].fillna(0).values), "later bars change an earlier position"
            j = fast.judge(p, px, f"rel{K}", save=False, verbose=False); o = {"name": f"rel{K}", "prices": s, **checks.short(j, p, px), "judge": j}; O.append(o); a = j["as decided"]
            print(o["name"], s, *(f"| {k} {o[k]}" for k in ("sharpe", "t", "late", "double cost", "timing t", "passes")), "| before costs", a["sharpe before costs"], "| a dollar traded", a["earned per dollar traded, bps (cost 9.5)"], "| maker", a["at the maker cost, ONLY IF FILLED"], "|", list(o["years"].values()), "| beside", a.get("beside the bot"))
    (HERE / "tables/shapes4.json").write_text(json.dumps(O) + "\n")
