"""The netted book of the 106 small effects (recent/together.py, `all` and `all24`), its positions carried on to 2026-08-31: same code, members, weights and scale (days to 2021), only the last day moved, as cells/build.py does.
  VENV_PYTHON -W ignore price/effects.py    -> ~/price_cache/effects.pkl      PROOF: the published Sharpe of 2022-24 at 9.5 bps, -1.90 and 0.84, within 0.02, else it stops.
Why this can't leak: recent.py's and together.py's notes; positions are known at the hour's close; nothing after 2026-08-31 is on disk here."""
import json, shutil, sys; from concurrent.futures import ProcessPoolExecutor; from pathlib import Path
FAST = Path(__file__).resolve().parents[1]; sys.path[:0] = [str(FAST / "cells"), str(FAST)]
import build as b; r = b.r; import numpy as np, pandas as pd; D = Path.home() / "price_cache"; TT = D / "recent_tables"; TT.mkdir(exist_ok=True); shutil.copy(FAST / "recent/tables/variants.json", TT)
import importlib.util as iu; q_ = iu.spec_from_file_location("small_book", FAST / "recent/together.py"); g = iu.module_from_spec(q_); sys.modules["small_book"] = g; q_.loader.exec_module(g)      # its own name: scales/ has a together.py too, which recent.py needs
g.T = TT      # nothing is written in recent/
def job(k):
    f = D / f"job_{k}.pkl"
    if not f.exists(): o, n, _ = g.job(k); pd.to_pickle((o.get("all"), n.get("all", [])), f); print(k, r.jobs()[k][1], len(n.get("all", [])), flush=True)
    return pd.read_pickle(f)
def holds(j, W): return j[0] is not r.f_twins and (j[0] is not r.f_beliefs or any(n.startswith(f"belief {j[1][0]} {j[1][1]} ") for n in W))      # as cells/build.py: jobs with no member are not run (checked: all members are found)
if __name__ == "__main__":
    S = g.members(); W = json.loads((FAST / "recent/tables/members.json").read_text()); assert S["all"] == {n for k, v in W.items() if k.startswith("all") for n in v}; F, N = {}, {}
    with ProcessPoolExecutor(3) as ex:
        for o, n in ex.map(job, [k for k, j in enumerate(r.jobs()) if holds(j, S["all"])]):
            if n: f = g.fam(n[0]); F[f] = F.get(f, 0) + o; N.setdefault(f, []).extend(n)
    assert sorted(x for v in N.values() for x in v) == sorted(S["all"]); px = r.binance("1h"); like = px["close"]; x = sum(F[f] / len(N[f]) for f in F) / len(F); q = float(np.quantile(np.abs(x[r.OLD:"2021-12-31"].where(like.notna()).stack().to_numpy()), .99)); a = (x / q).clip(-1, 1); P = {"all": a, "all24": a.rolling(24, min_periods=1).mean()}
    for n, w in (("all", -1.9), ("all24", .84)):
        _, _, G, c, f, _, m = r.fast.run(P[n], px); s = r.fast.sh((G - c - f).sum(axis=1).div(m).fillna(0).resample("D").sum()["2022":"2024"]); print(n, "sharpe 2022-24", s, "published", w); assert abs(s - w) < .02
    pd.to_pickle({k: v["2021-12-01":].astype("f4") for k, v in P.items()}, D / "effects.pkl"); print("done")
