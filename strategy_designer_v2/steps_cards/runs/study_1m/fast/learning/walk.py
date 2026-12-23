"""Direction 2, learning: a model trained on the past only, on all coins together, says for each hour and coin how LARGE the next move will be and which WAY.
  VENV_PYTHON walk.py run linear|trees HORIZON real|random      -> LEARN_CACHE/said_<...>.pkl (what was said), results/<...>.json (the measures)
  VENV_PYTHON walk.py table                                     -> results/table.md
RULES, written 2026-12-24 before any result
- Prices: Binance spot, hours, 2017-08 to 2021-12 (Kraken spot's hours are thin); the 25 research coins that existed (a coin teaches after 30 days, is traded after 90).
- Walk: a new model every 3 months, first on 2018-04-01, trained on ALL the hours before, those whose outcome ends less than one horizon before the first day tested left out.
  Horizons 1, 4, 8, 24 hours. Rows for teaching: every hour, every (horizon/4) hours above 4. What it said over the 15 quarters, joined, is the result.
- Two questions, two models. SIZE: |move| / usual move over that length. WAY: move / size said (cut at +-4). EXPECTED GAIN = usual move x size said x way said.
- Models, settings fixed: linear = ridge, penalty 0.001 x rows, signals set to mean 0 and spread 1 on the training rows, missing = mean.
  trees = LightGBM, 200 trees, step 0.03, 15 leaves, at least 1,000 rows a leaf, half the signals and 70 % of the rows a tree, seed 1.
- ONE trading rule, no number to tune: out of the market, enter when the expected gain passes 19 bps (in and out at 9.5); in it, leave when the expected gain changes sign; the other way only if past 19.
- 8 variants (2 models x 4 horizons), so **t at least 2.9**, still earning after costs one bar late, Sharpe above 0 in 3 of the 4 years 2018 to 2021 (2018 from April), judged by fast.py
  on Binance's closes AND on Kraken's own (`fast.panel`): both must pass. Nothing after 2021-12-31 is read.
- Random check: the hourly moves keep their size and get a sign drawn at random (one an hour, the same for all coins); models taught and judged on these prices must find the size, not the way,
  and lose about their costs. Not a variant.
EXPECTED: size well said (correlation 0.3 to 0.5, mostly already in the recent swing); way hardly (0.01 to 0.04, mostly a reversal at 1 to 4 hours); after costs, at best the 24-hour one near 0.
Why this can't leak: signals from the hour t and before (signals.py); outcomes from t+1; models see only outcomes over before the test quarter starts; scales are taken on the training rows."""
import json, os, sys, time
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(HERE), str(HERE.parent)]
import signals as S
RES = HERE / "results"; Q = pd.date_range("2018-04-01", "2022-01-01", freq="QS"); COST = 9.5e-4
class Ridge:
    def fit(s, X, y):
        s.m, s.d = np.nanmean(X, 0), np.nanstd(X, 0) + 1e-6; Z = s.z(X); s.b0 = float(y.mean()); A = Z.T @ Z; s.b = np.linalg.solve(A.astype("float64") + 1e-3 * len(y) * np.eye(A.shape[0]), (Z.T @ (y - s.b0)).astype("float64")); return s
    def z(s, X): return np.nan_to_num((X - s.m) / s.d, nan=0.0).astype("float32")
    def predict(s, X): return (s.z(X) @ s.b + s.b0).astype("float32")
def model(kind):
    if kind == "linear": return Ridge()
    import lightgbm as lgb
    return lgb.LGBMRegressor(n_estimators=200, learning_rate=.03, num_leaves=15, min_child_samples=1000, colsample_bytree=.5, subsample=.7, subsample_freq=1, random_state=int(os.environ.get("SEED", "1")), n_jobs=int(os.environ.get("JOBS", "1")), verbose=-1, deterministic=True, force_col_wise=True)
def random_prices(C):
    r = np.log(C).diff(); e = np.random.default_rng(7).choice([-1.0, 1.0], len(C)); return np.exp(r.mul(e, axis=0).fillna(0).cumsum()).where(C.notna())
def walk(kind, h, X, base, P, teach=None, quarters=Q, last=None):
    """P: the closes whose moves are to be said. Returns size and way said, frames hour x coin (from the first quarter tested)."""
    # teach: which hours and coins may teach; last: only the last hours before the gap teach (both for the checks; the candidate uses all)
    names = list(X); C = base["close"]; T, n = C.shape; scale = (base["s"] * h ** .5).to_numpy("float32"); L = np.log(P); y = (L.shift(-h) - L).to_numpy("float32") / scale
    ok = np.isfinite(scale) & (base["age"].to_numpy() >= 720) & C.notna().to_numpy(); can = ok & np.isfinite(y) & ((np.arange(T) % max(1, h // 4)) == 0)[:, None]
    if teach is not None: can &= teach.to_numpy()
    A = np.stack([X[k].to_numpy() for k in names], -1); size, way = (np.full((T, n), np.nan, "float32") for _ in "ab"); ix = C.index
    for a, b in zip(quarters[:-1], quarters[1:]):
        tr = can & (ix < a - pd.Timedelta(hours=2 * h))[:, None]; tr &= (ix >= a - pd.Timedelta(hours=last))[:, None] if last else True; te = ok & ((ix >= a) & (ix < b))[:, None]
        if not te.any(): continue
        Xt, yt = A[tr], y[tr]; m = model(kind).fit(Xt, np.minimum(np.abs(yt), 5)); q = np.maximum(m.predict(Xt), .1); w = model(kind).fit(Xt, np.clip(yt / q, -4, 4)); size[te] = np.maximum(m.predict(A[te]), .1); way[te] = w.predict(A[te])
    f = lambda z: pd.DataFrame(z, ix, C.columns); return f(size), f(way), w, names
def rule(gain, cost=2 * COST):
    g = gain.to_numpy(); out = np.zeros_like(g); now = np.zeros(g.shape[1], "float32")
    for i in range(len(g)):
        x = np.nan_to_num(g[i]); now = np.where((now * x) > 0, now, 0); now = np.where((now == 0) & (np.abs(x) > cost), np.sign(x), now); out[i] = now
    return pd.DataFrame(out, gain.index, gain.columns)
def measures(size, way, base, P, h):
    """How well said, on the coins' hours after their first 90 days."""
    sc = base["s"] * h ** .5; L = np.log(P); use = (base["age"] >= 2160) & size.notna(); r = (L.shift(-h) - L).where(use); late = (L.shift(-h - 1) - L.shift(-1)).where(use); amp = size * sc; g = amp * way
    v = pd.DataFrame({"r": r.stack(future_stack=True), "late": late.stack(future_stack=True), "amp": amp.stack(future_stack=True), "g": g.stack(future_stack=True), "s": sc.stack(future_stack=True), "d": way.stack(future_stack=True), "sw24": (np.log(base["close"]).diff().abs().rolling(24).mean()).stack(future_stack=True)}).dropna(); a = v.r.abs()
    rk = lambda x, y: round(float(x.rank().corr(y.rank())), 3); top = lambda x: round(100 * float((a[x >= x.quantile(.8)] >= a.quantile(.8)).mean()), 1); sg = np.sign(v.g); z = v.r / v.amp; big = v.g.abs() >= v.g.abs().quantile(.9); lar = a >= a.quantile(.8)
    wk = (v.d * z).groupby(v.index.get_level_values(0).to_period("W")).sum(); wl = (v.d * v.late / v.amp).groupby(v.index.get_level_values(0).to_period("W")).sum(); t = lambda x: round(float(x.mean() / x.std() * len(x) ** .5), 1); bps = lambda x: round(1e4 * float(x.mean()), 1)
    return {"rows": len(v), "average move, bps": bps(a), "size: rank correlation": rk(v.amp, a), "size: the same with the 30-day swing alone": rk(v.s, a), "size: the same with the last 24 hours' swing": rk(v.sw24, a), "largest fifth caught, of 100 (chance 20)": top(v.amp), "the same with the last 24 hours' swing": top(v.sw24),
            "way: correlation": round(float(v.d.corr(z.clip(-4, 4))), 4), "way: t over weeks": t(wk), "way, one hour late: t over weeks": t(wl), "right, of 100": round(100 * float((sg * v.r > 0).mean()), 2), "right on the largest fifth of moves": round(100 * float((sg * v.r > 0)[lar].mean()), 2),
            "right on the tenth it expects most of": round(100 * float((sg * v.r > 0)[big].mean()), 2), "gain expected on that tenth, bps": bps(v.g.abs()[big]), "gained on that tenth before costs, bps": bps((sg * v.r)[big]), "the same one hour late": bps((sg * v.late)[big])}
def main(kind, h, what):
    import fast
    t0 = time.time(); X, base = S.build(fast.COINS); P = base["close"] if what == "real" else random_prices(base["close"]); size, way, last, names = walk(kind, h, X, base, P); tag = f"{kind}_{h}h_{what}"
    pd.to_pickle({"size": size, "way": way}, S.CACHE / f"said_{tag}.pkl"); gain = (size * way * base["s"] * h ** .5).where(base["age"] >= 2160); pos = rule(gain); out = {"name": tag, "said": measures(size, way, base, P, h)}
    Cj = P.where(base["age"] >= 2160)["2018-04-01":]; pb = fast.panel_from(Cj, "1h"); out["binance"] = fast.judge(pos, pb, tag, save=False, verbose=False)
    if what == "real": pk = fast.panel("1h"); pk["close"] = pk["close"]["2018-04-01":]; out["kraken"] = fast.judge(pos, pk, tag, save=False, verbose=False)
    imp = pd.Series(last.b if kind == "linear" else last.booster_.feature_importance("gain"), names); imp = (imp / imp.abs().sum()).round(3); out["signals that weigh most in the last model of the way"] = {k: float(imp[k]) for k in imp.abs().sort_values(ascending=False).index[:10]}
    out["seconds"] = round(time.time() - t0); RES.mkdir(exist_ok=True); (RES / f"{tag}.json").write_text(json.dumps(out, indent=1) + "\n"); print(tag, out["seconds"], "s", flush=True)
def table():
    A, B = [], []
    for what in ("real", "random"):
        for kind in ("linear", "trees"):
            for h in (1, 4, 8, 24):
                f = RES / f"{kind}_{h}h_{what}.json"
                if not f.exists(): continue
                o = json.loads(f.read_text()); s = o["said"]; A.append([what, kind, h, *list(s.values())[1:]])
                for v in ("binance", "kraken"):
                    if v not in o: continue
                    j = o[v]
                    if "as decided" not in j: B.append([what, kind, h, v, "no trade"] + [""] * 12); continue
                    a, l = j["as decided"], j["1 bar late"]; B.append([what, kind, h, v, a["trades a day"], a["right, of 100"], a["right on the 20 % largest"], a["gain a trade before costs, bps of its size"], a["after costs"], a["earned per dollar traded, bps (cost 9.5)"], a["money at work %"], a["sharpe before costs"], a["sharpe"], a["t"], l["sharpe"], l["after costs"], a["at the maker cost, ONLY IF FILLED"]["sharpe"], " ".join(str(x) for x in a["sharpe by year"].values()), str(a.get("beside the bot", {}).get("bot")) + " -> " + str(a.get("beside the bot", {}).get("with a quarter of the risk in it"))])
    md = lambda head, rows: "| " + " | ".join(head) + " |\n|" + "---|" * len(head) + "\n" + "\n".join("| " + " | ".join(map(str, r)) + " |" for r in rows) + "\n"
    k = list(s)[1:]; t = "## What is said, and how well (hours after a coin's first 90 days, 2018-04 to 2021-12)\n" + md(["prices", "model", "hours", *k], A) + "\n## Traded with the one rule, judged by fast.py\n" + md(["prices", "model", "hours", "judged on", "trades a day", "right %", "right, largest 20 %", "bps a trade before", "after costs", "bps a dollar traded", "money at work %", "Sharpe before costs", "Sharpe", "t", "Sharpe 1 h late", "bps a trade 1 h late", "Sharpe maker, ONLY IF FILLED", "by year", "bot -> with a quarter"], B)
    (RES / "table.md").write_text(t); print(t)
if __name__ == "__main__": table() if sys.argv[1] == "table" else main(sys.argv[2], int(sys.argv[3]), sys.argv[4])
