"""Compares fast.py with my_judge.py on made-up signals, days to 2021.  VENV_PYTHON check_judge.py BAR   -> judge_BAR.json"""
import json, sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import my_judge as M
sys.path.insert(0, str(M.Path(__file__).resolve().parents[1])); import fast
bar = sys.argv[1]; C = M.closes(bar); px = fast.panel(bar); P = px["close"].dropna(how="all", axis=1); rng = np.random.default_rng(1)
same = {"same coins": sorted(P) == sorted(C), "same bars": bool(P.index.equals(C.index)), "largest price gap": float((P[C.columns] / C - 1).abs().max().max()), "holes %": round(100 * float(C.isna().where(C.bfill().notna() & C.ffill().notna()).sum().sum() / (C.bfill().notna() & C.ffill().notna()).sum().sum()), 2)}; print(same)
F = lambda x: pd.DataFrame(x, C.index, C.columns); r = C.ffill().pct_change(fill_method=None); H = C.mask(F(rng.random(C.shape)) < .15)
sparse = F(np.where(rng.random(C.shape) < .03, rng.choice([-1., 1.], C.shape), 0.)).rolling(3, min_periods=1).max()
S = {"random": (F(rng.choice([-1., 0, 1], C.shape)), C), "random sizes, some past 1": (F(rng.normal(0, .7, C.shape)), C), "always long": (F(1.), C), "always short": (F(-1.), C), "always right": (np.sign(C.shift(-1) / C - 1), C), "last bar reverses": (-np.sign(r), C),
     "rare trades of 3 bars, then out": (sparse, C), "15 % of the prices removed": (F(rng.choice([-1., 0, 1], C.shape)), H), "one late coin (AAVE)": (F(1.).where(C.columns == "AAVE", 0.) if False else F(np.where(C.columns == "AAVE", 1., 0.) * np.ones(C.shape)), C)}
sh = lambda d: float(d.mean() / d.std() * 365 ** .5); out = {"prices": same}
for n, (s, c) in S.items():
    x = {**px, "close": c} if c is C else fast.panel_from(c, bar)
    j = fast.judge(s, x, n, save=False, verbose=False); out[n] = {}
    for k, key in ((0, "as decided"), (1, "1 bar late")):
        h, _, g, co, f, t, live = fast.run(s, x, k); d = (g - co - f).sum(axis=1).div(live).fillna(0).resample("D").sum(); m, T = M.judge(s, c, bar, k); jj = j[key]; mm = m[m.index[-1] - pd.Timedelta(days=jj["days"] - 1):]
        o = {"largest daily gap": float((d - m).abs().max()), "sharpe": [jj["sharpe"], round(sh(mm), 2)], "trades": [round(jj["trades a day"] * jj["days"]), T["trades"]], "right": [jj["right, of 100"], round(T["right"], 1)], "gain before costs": [jj["gain a trade before costs, bps of its size"], round(T["gain"], 1)], "gain after costs": [jj["after costs"], round(T["net"], 1)]}
        if k: o["sharpe, filled only at a price that exists"] = round(sh(M.judge(s, c, bar, k, wait_for_a_price=True)[0][mm.index]), 2)
        else: o["sharpe, no funding before a rate exists"] = round(sh(M.judge(s, c, bar, k, default=0.)[0][mm.index]), 2)
        out[n][key] = o; print(n, "|", key, o, flush=True)
(M.Path(__file__).parent / f"judge_{bar}.json").write_text(json.dumps(out, indent=1) + "\n")
