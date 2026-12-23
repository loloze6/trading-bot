"""scales/share/large_moves.py: does a forecast know its future? The panel is CUT at 9 hours (year ends, month ends, any day) and every forecast before the cut must be the same
as with all the days; then the forecast's rank against the real move, worked out here.  CACHE=DIR VENV_PYTHON check_large.py -> large.json
Why this can't leak: own Binance hours to 2021-12-31; a check of another's code, nothing is chosen."""
import json, sys, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd
import panic as P
sys.path[:0] = [str(P.Path(__file__).resolve().parents[1] / "scales/share")]; import large_moves as lm
CUTS = ["2018-12-31 22:00", "2018-12-31 23:00", "2019-01-01 00:00", "2019-12-31 23:00", "2020-02-29 23:00", "2020-03-01 00:00", "2020-03-12 10:00", "2020-07-10 05:00", "2021-05-19 12:00"]
def hours(): C = P.load(first_days=90); C = C[["BTC", "ETH", "LTC", "XRP", "ADA", "ZEC", "DOGE", "FIL"]]; return C[C.index.minute == 45].set_axis(C.index[C.index.minute == 45].floor("h"), axis=0)
def job(a):
    cut, h = a; C = hours(); F = lm.forecasts({"close": C}, h)
    if cut is None:
        y = C.shift(-h) / C - 1; r = {}
        for n, S in F.items(): s, z = S["2018":].stack(), y["2018":].abs().stack(); i = s.index.intersection(z.index); r[n] = round(float(s[i].rank().corr(z[i].rank())), 3)
        s = F["all"]["2018":]; w = pd.Series({t: s.loc[t].corr(y.abs().loc[t], method="spearman") for t in s.index[::97] if s.loc[t].notna().sum() >= 5}); r["all, coins against each other at the same hour"] = round(float(w.mean()), 3)
        big = lm.largest(F["all"])["2018":]; r["way of the move after a large forecast, bps"] = round(1e4 * float(y["2018":].where(big).stack().mean()), 1); return a, r
    G = lm.forecasts({"close": C[:cut]}, h); bad = [n for n in F if not np.allclose(F[n][:cut], G[n], equal_nan=True, rtol=1e-9)]; q = lm.largest(F["all"])[:cut].equals(lm.largest(G["all"])); return a, {"changed": bad, "largest the same": bool(q), "forecasts compared": int(G["all"].notna().sum().sum())}
if __name__ == "__main__":
    J = [(None, h) for h in (1, 4, 24)] + [(c, h) for c in CUTS for h in (1, 24)]
    with ProcessPoolExecutor(3) as ex: R = list(ex.map(job, J))
    out = {f"{'all days' if c is None else 'cut after ' + c}, {h}h": r for (c, h), r in R}; P.Path(__file__).with_name("large.json").write_text(json.dumps(out, indent=1) + "\n")
    for k, v in out.items(): print(k, v)
