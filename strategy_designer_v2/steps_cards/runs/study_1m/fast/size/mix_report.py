"""BESIDE the final mix (size/mix_final.json, run once, KEEP THE MIX: false), DECIDING NOTHING: what the study session asked to see. No new reading: the same daily series.   VENV_PYTHON size/mix_report.py   -> size/mix_report.json
- learning at 12 and 15 bps a side: its days less (cost - 9.5 bps) x the dollars it trades on an AVERAGE day (final.json: 1.89 x the account), the same every day; checked against direction 2's exact Sharpes at those costs (0.69, 0.16).
- Two windows: all the days of the final run, and the days learning has a mark price (from 2022-03-22; before, its part is idle and the bot has only its share).
- The bot's file has no row on 13 of these days (the first days of its test windows): it gains 0 there, and the mix keeps learning's part, as in the final run.
- A day at a 20 % worst fall: size chosen knowing the days, money needed not counted. The error of the difference of Sharpe: blocks of 20 days drawn again, 2,000 times."""
import json
from pathlib import Path
import numpy as np, pandas as pd, sys
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import mix, fast
T = mix.F / "learning/tables"; bot = mix.rd(mix.F / "bot_daily.csv.gz", stop="2026-08-31"); L = mix.rd(T / "trees_4h_mark_daily_final.csv.gz", stop="2026-08-31"); J = json.loads((T / "final.json").read_text())["candidate | Kraken Futures, mark"]; turn = J["dollars traded a day, of the account"]; R = {}
R["check: learning alone, sharpe here | direction 2"] = {str(c): [fast.sh(L - (c - 9.5) * 1e-4 * turn), J[f"{c} bps"]] for c in (9.5, 12, 15)}
def tell(d): return {"sharpe": fast.sh(d), "a day %": round(100 * float(np.expm1(np.log1p(d).mean())), 4), "worst fall %": round(100 * mix.fall(d), 1), "a day at a 20 % fall %": round(100 * float(np.expm1(np.log1p(d * mix.at20(d)).mean())), 3), "by year, sharpe": {int(y): fast.sh(v) for y, v in d.groupby(d.index.year)}, "by year, % won": {int(y): round(100 * float((1 + v).prod() - 1), 1) for y, v in d.groupby(d.index.year)}}
D = {}
for c in (9.5, 12, 15): D[c] = mix.apply({"bot": bot["2022":], "learning": L - (c - 9.5) * 1e-4 * turn}, "2022-01-01", "2026-08-31")[1]
f = pd.read_csv(HERE / "mix_final.csv", index_col=0, parse_dates=True); assert np.allclose(f["the mix"].dropna(), D[9.5]["the mix"], atol=1e-6), "not the final run's days"
for n, a in {"all days of the final run": "2022", "from 2022-03-22, learning has a price": "2022-03-22"}.items():
    m0 = D[9.5]["the mix"][a:]; b = D[9.5]["the bot alone"].reindex(m0.index).fillna(0); R[f"{n}: the bot alone"] = tell(b)
    for c in D: m = D[c]["the mix"][a:]; R[f"{n}: the mix, learning at {c} bps"] = {**tell(m), "sharpe over the bot": round(fast.sh(m) - fast.sh(b), 2)}
m = D[9.5]["the mix"]; b = D[9.5]["the bot alone"].reindex(m.index).fillna(0); X = np.column_stack([m, b]); rng = np.random.default_rng(0); n = len(X); k = [(X[(rng.integers(0, n, n // 20 + 1)[:, None] + np.arange(20)).ravel()[:n] % n]) for _ in range(2000)]; s = np.array([(z.mean(0) / z.std(0) * 365 ** .5) @ [1, -1] for z in k]); R["difference of sharpe, 5 to 95 of 100 draws; draws at 0.2 or more, of 100; at 0 or less"] = [round(float(np.quantile(s, .05)), 2), round(float(np.quantile(s, .95)), 2), round(100 * float((s >= .2).mean())), round(100 * float((s <= 0).mean()))]
R["link of learning with the bot, by day"] = round(float(pd.concat([L, bot], axis=1).dropna().corr().iloc[0, 1]), 2)
for a, v in R.items(): print(a, v)
(HERE / "mix_report.json").write_text(json.dumps(R, indent=1, default=float) + "\n")
