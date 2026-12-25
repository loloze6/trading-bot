"""Lasting, first program: each book's day and what is known of it at each date.   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore lasting/prep.py x   -> /root/lasting/prep.pkl. Rules in RUN.md.
Drawn books: twins_step5/later/made (the premium session's); recorded: the whole records of pull/. Costs as reading.py: the coin's own of the year, before 2022 as 2022, 12 bps when none.
Why this can't leak: every column at a date reads days up to it; the past 10 days of a coin end at the close the position was held from."""
import sys; sys.argv = ["whole.py", "x"]
from pathlib import Path; H = Path(__file__).resolve().parent; sys.path.insert(0, str(H.parent / "pull")); import whole as w
import json, numpy as np, pandas as pd; from concurrent.futures import ProcessPoolExecutor
L = Path("/root/lasting/twins_step5/later"); bt, jr, bx = w.bt, w.jr, w.bx; C6 = jr.C6
S = pd.read_csv(L / "sample.csv"); DR = pd.read_csv(L / "draw.csv"); NN = {f"{q.run}__{q.id}": f"{q.n:03d}" for q in DR.itertuples()}
COST = pd.read_csv("/root/lasting/spread/by_coin.csv", index_col=0)[[str(y) for y in range(2022, 2027)]].map(lambda v: float(str(v).split(" ")[0]) / 1e4 if str(v) != "nan" else np.nan); COST.columns = range(2022, 2027); LK = COST.stack().to_dict()
DATES = [f"{y}-12-31" for y in range(2019, 2026)]; CL = {}
def close(c):
    if c not in CL: d = pd.read_csv(w.cn.DATA / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"]); d.index = pd.to_datetime(d.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize(); CL[c] = d.close[~d.index.duplicated()].sort_index().asfreq("D")
    return CL[c]
def frame(k):
    if k in NN and S.set_index("key").half.get(k, "drawn") == "drawn": b = pd.read_csv(L / f"made/{NN[k]}.days.csv.gz", parse_dates=["day"])
    else:
        b = bt.book_days(w.up.record_dir(jr.ROWS[k]), w.cn.common_record_coins()).set_index(["day", "coin"])[["ret", "prev_pos", "turn"]]; m = w.missing(k); b = b if m is None else pd.concat([b, m]); b = b[~b.index.duplicated()].reset_index()
    b["coin"] = b.coin.str.removesuffix("USD"); assert b.day.max() <= pd.Timestamp("2026-08-31"); return b.sort_values(["coin", "day"], ignore_index=True)
def paying(b, regime, upto):
    """step 6's five measures (engine's costs) on the days of the idea's regime, up to a date"""
    x = b[(b.day <= upto) & b.ret.notna()]; x = x[jr.in_named(x.reg.to_numpy(), regime)]
    if len(x) < 30: return None
    i = x.day.map(w.WI); r = x.groupby([i, "day"]).ret.mean(); h = x.dropna(subset=["h"]).groupby([i.reindex(x.dropna(subset=["h"]).index), "day"]).h.mean(); wi = r.index.get_level_values(0); loo = min(C6.sharpe(r[wi != q]) for q in wi.unique()) if wi.nunique() > 1 else C6.sharpe(r); p = x.prev_pos.abs().to_numpy() > 1e-9; new = p & ~np.r_[False, (p[:-1] & (x.coin.to_numpy()[1:] == x.coin.to_numpy()[:-1]))]
    v = [C6.sharpe(r) > 0, C6.sharpe(r) - C6.sharpe(h) > 0, loo > 0, C6.calmar_parts(r)[2] > .75, new.sum() / len(x) >= .01]; return bool(all(v)), [round(float(q), 3) for q in (C6.sharpe(r), C6.sharpe(r) - C6.sharpe(h), loo, C6.calmar_parts(r)[2], new.sum() / len(x))]
def one(k):
    b = frame(k); y = b.day.dt.year.clip(2022, 2026); ec = b.coin.map({c: bt.engine_cost(c) for c in b.coin.unique()}); b["g"] = b.ret + b.turn * ec; b["n"] = b.g - b.turn * np.array([LK.get((c, q), .0012) for c, q in zip(b.coin, y)]); s = b.groupby("day")[["g", "n"]].mean()
    m10 = pd.concat({c: np.sign(close(c) / close(c).shift(10) - 1).shift(1) for c in b.coin.unique()}); b["m10"] = m10.reindex(pd.MultiIndex.from_arrays([b.coin, b.day])).to_numpy(); held = b.prev_pos.abs() > 1e-9; O = {}
    for D in DATES:
        u = b.day <= D; h = b[u & held]; sd = s.n[:D]; up_ = sd[sd > 0]
        O[D] = {"days": int(sd.count()), "sharpe": float(sd.mean() / sd.std() * 365 ** .5) if sd.std() > 0 else np.nan, "swing": float(sd.std()), "trades": float((b.turn[u] > 1e-9).mean()), "coins": float(h.groupby("day").size().mean()) if len(h) else np.nan, "best10": float(up_.nlargest(10).sum() / up_.sum()) if len(up_) else np.nan, "follows": float((np.sign(h.prev_pos) * h.m10).mean()) if len(h) else np.nan, "long": float(h.prev_pos.clip(lower=0).sum() / h.prev_pos.abs().sum()) if len(h) else np.nan, "cost": float((sd * 0 + s.g[:D] - sd).mean())}
    e = None
    if k in NN and (L / f"made/{NN[k]}.json").exists():
        j = json.loads((L / f"made/{NN[k]}.json").read_text()); r = j["all years"]["step6"].get("informative", {}).get("regime"); r = None if r is None or r.startswith("none") else r; b["h"] = np.nan; b["reg"] = None
        for c, g in b.groupby("coin"): q = close(c).pct_change(fill_method=None); b.loc[g.index, "h"] = q.reindex(g.day).to_numpy(); b.loc[g.index, "reg"] = np.array(bx.daily_regimes(c + "USD", g.day - pd.Timedelta("1D")) if r else [None] * len(g), dtype=object)
        e = {"early": j["early"]["status"], "step6 all years": j["all years"]["step6"]["status"], "its measures": [round(float(z["value"]), 3) for z in j["all years"]["step6"].get("measures", [])], "mine all years": paying(b, r, "2026-08-31"), "mine 2021": paying(b, r, "2021-12-31"), "trade days 2021": int((b.day[held & (b.day <= "2021-12-31")]).nunique())}
    return k, s, O, e
if __name__ == "__main__":
    ks = list(dict.fromkeys(list(S.key) + list(NN))); print(len(ks), "books")
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(one, ks, chunksize=2))
    pd.to_pickle({"net": pd.DataFrame({k: s.n for k, s, _, _ in R}), "gross": pd.DataFrame({k: s.g for k, s, _, _ in R}), "at": {k: o for k, _, o, _ in R}, "drawn": {k: e for k, _, _, e in R if e}}, "/root/lasting/prep.pkl")
    X = pd.DataFrame({k: s.n for k, s, _, _ in R}); sh = lambda x: x.mean() / x.std() * 365 ** .5; q = S.set_index("key"); a = sh(X["2022":])[q.index] - q["later net"]; p = sh(X[:"2021"])[q.index] - q["past Sharpe"]; print("against sample.csv, largest gap: later", float(a.abs().max()), "past", float(p.abs().max()), "books off by over 0.02:", int((a.abs() > .02).sum()), int((p.abs() > .02).sum()))
    E = {k: e for k, _, _, e in R if e}; same = [(e["mine all years"] is not None and e["mine all years"][0]) == (e["step6 all years"] == "profitable enough") for e in E.values()]; print("paying, all years, same as step 6:", sum(same), "of", len(same)); print([(e["step6 all years"], e["its measures"], e["mine all years"]) for e, z in zip(E.values(), same) if not z][:6])
