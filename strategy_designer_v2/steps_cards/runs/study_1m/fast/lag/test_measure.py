"""measure.py on made-up prices whose answer is known.  VENV_PYTHON test_measure.py
LATE: the mark is Binance's price of 3 minutes before: after a move of the last minute, all of it must be left after one minute and gone after 4. EQUAL: the mark is Binance's price: nothing may be left,
though the last trade is old (a trade in 1 minute of 20) and each candle opens at the old trade, as Kraken's do."""
import os, tempfile, numpy as np; from pathlib import Path; T = tempfile.mkdtemp(); os.environ["STUDY_CACHE"] = T; import measure as M, pandas as pd
r = np.random.default_rng(0); t = M.A + np.arange(M.N)
for f in ("lag_perp", "lag_mark", "lag_trade"): (Path(T) / "min" / f).mkdir(parents=True)
for c, late in (("BTC", 3), ("ETH", 0)):
    b = np.exp(np.cumsum(r.normal(0, 5e-4, M.N))) * 100; m = np.concatenate([np.full(late, b[0]), b[:M.N - late]]); v = (r.random(M.N) < .05) * 1.0; k = pd.Series(np.where(v > 0, m, np.nan)).ffill().bfill().to_numpy(); o = np.concatenate([[k[0]], k[:-1]]); z = lambda f, o, p, v: np.savez(Path(T) / "min" / f / f"{c}.npz", t=t, o=o, h=p, l=p, c=p, v=v)
    z("lag_perp", b, b, v); z("lag_mark", m, m, v); z("lag_trade", o, k, v)
    _, D, y = M.one(c); D["year"] = 2022; x = M.cell(D[(D.kind == "move") & (D.h == 1) & (D["size"] == 0)]); print(c, {k: x[k] for k in ("events", "behind", "first", "left 1", "left 2", "left 5", "left 60", "had 5", "had 60")}, y[2024])
    mv = 13
    if late: assert abs(x["behind"] - mv) < 3 and abs(x["first"][0]) < 1 and x["left 1"][0] < 1 and x["left 2"][0] > 10 and x["left 5"][0] > 10
    else: assert all(abs(x[k][0]) < max(1.5, 3 * x[k][1]) for k in ("first", "left 1", "left 5", "left 60", "had 5", "had 60")), x
print("ok")
