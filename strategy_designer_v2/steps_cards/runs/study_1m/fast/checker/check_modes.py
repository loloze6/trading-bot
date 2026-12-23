"""fast.py's late-data and final modes, on MADE-UP prices (no real price after 2021 is read): do they start, stop and refuse as the header says? Then its 15min panel
on real prices to 2021, and the money traded only to keep positions equal, which it does not charge.  VENV_PYTHON check_modes.py   -> modes.json"""
import json, shutil, sys, tempfile, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import my_judge as M
sys.path.insert(0, str(M.Path(__file__).resolve().parents[1])); import fast
out = {}; real, here = fast.cs.LOCAL, fast.HERE
# 1. 15min: what the panel really gives
h, q = fast.panel("1h", coins=["BTC"])["close"].BTC["2021-06"], fast.panel("15min", coins=["BTC"])["close"].BTC["2021-06"]
out["15min panel, BTC 2021-06"] = {"bars": len(q), "with a price": int(q.notna().sum()), "at the hours": int(h.notna().sum()), "the bar 00:00-00:15 holds the close of 01:00": bool(np.isclose(q["2021-06-10 00:00"], h["2021-06-10 00:00"]))}
px = fast.panel("15min"); C = px["close"]; s = -np.sign(C.ffill().pct_change(fill_method=None).where(C.notna()))
j = fast.judge(s, px, "x", save=False, verbose=False); out["15min panel, last move reverses: Sharpe as decided, one bar late"] = [j[k]["sharpe"] for k in ("as decided", "1 bar late")]
# 2. drift
for b in ("1h", "4h", "1d"):
    C = M.closes(b); r = C.ffill().pct_change(fill_method=None).where(C.ffill().notna()); n = C.ffill().notna().sum(axis=1); per = pd.Timedelta("1D") / pd.Timedelta(b); w = 1 / n; pr = r.mean(axis=1)
    out[f"{b}: cost of keeping equal sizes, % a year of the account"] = {"all long": round(36500 * per * 9.5e-4 * float((r.sub(pr, axis=0).abs().sum(axis=1) * w).mean()), 1), "all short": round(36500 * per * 9.5e-4 * float((r.add(pr, axis=0).abs().sum(axis=1) * w).mean()), 1)}
# 3. late and final, made-up prices
tmp = M.Path(tempfile.mkdtemp()); (tmp / "joined").mkdir(); (tmp / "h").mkdir(); shutil.copy(here / "bot_daily.csv.gz", tmp / "h"); rng = np.random.default_rng(3); names = ["BTC", "ETH", "TAO"]
T = pd.date_range("2019-01-01", "2026-12-20 20:00", freq="4h"); K = {}
for i, c in enumerate(names):
    t = T[T >= ["2019-01-01", "2021-11-01", "2024-03-10"][i]]; t = t[rng.random(len(t)) > .05]; p = 100 * np.exp(np.cumsum(rng.normal(0, .01, len(t)))); K[c] = pd.Series(p, t)
    pd.DataFrame({"timestamp": t.strftime("%Y-%m-%d %H:%M:%S"), **{k: p for k in ("open", "high", "low", "close")}, "volume": 1.}).to_csv(tmp / f"joined/kraken_{c}USD_4h.csv", index=False)
fast.cs.LOCAL = tmp; fast.HERE = tmp / "h"; M.funding = lambda c: {}; fast.cs.funding = lambda i, c: pd.DataFrame(np.nan, index=i, columns=c)
def one(label, a, z, **kw):
    px = fast.panel("4h", coins=names, **kw); C = px["close"]; s = pd.DataFrame(np.random.default_rng(5).choice([-1., 0, 1], C.shape), C.index, C.columns); j = fast.judge(s, px, label, save=False, verbose=False)
    mine = pd.DataFrame({c: K[c][K[c].index[0] + pd.Timedelta(days=90):z + " 23:59"] for c in names}); mine = mine.reindex(pd.date_range(mine.index[0], mine.index[-1], freq="4h")); d = M.judge(s.reindex(mine.index), mine, "4h")[0][a:]
    h, _, g, c, f, t, n = fast.run(s, px); f_ = (g - c - f).sum(axis=1).div(n).fillna(0).resample("D").sum()
    out[label] = {"last bar given": str(C.index[-1]), "days judged": [str(f_.index[0].date()), str(f_.index[-1].date())], "asked": [a, z], "largest daily gap": float((d - f_).abs().max()), "sharpe": [j["as decided"]["sharpe"], round(float(d.mean() / d.std() * 365 ** .5), 2)], "read": px["read"]}
one("to 2021", "2019", "2021-12-31"); one("late", "2022-01-01", "2024-12-31", late=True); one("final", "2022-01-01", "2026-08-31", final="A"); one("late final", "2025-01-01", "2026-08-31", late=True, final="B")
try: fast.panel("4h", final="A", coins=names); out["second final read refused"] = False
except AssertionError: out["second final read refused"] = True
shutil.rmtree(tmp); (M.Path(__file__).parent / "modes.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=1))
