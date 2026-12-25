"""The bot's money by year. Rules in WHY.md, written before.   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore prize/why.py   -> tables/why.csv, why.json   (first: prize/bot.py)"""
import sys, json; from pathlib import Path; H = Path(__file__).resolve().parent; sys.argv = ["whole.py", "x"]; sys.path.insert(0, str(H.parent / "pull")); import whole as w, numpy as np, pandas as pd
T = H / "tables"; CO = w.cn.common_record_coins(); B = pd.read_csv("/root/lasting/spread/by_coin.csv", index_col=0)[[str(y) for y in range(2022, 2027)]].map(lambda v: float(str(v).split(" ")[0]) / 1e4 if str(v) != "nan" else np.nan); B = B.fillna(B.max()); B.columns = range(2022, 2027)
def close(c): d = pd.read_csv(w.cn.DATA / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"]); d.index = pd.to_datetime(d.timestamp, format="ISO8601", utc=True).dt.tz_localize(None).dt.normalize(); return d.close[~d.index.duplicated()].sort_index().asfreq("D")[:"2026-08-31"]
C = pd.DataFrame({c: close(c) for c in CO}); M0 = C.pct_change(fill_method=None); M0 = M0.where(C.notna().cumsum() > 1); MK = M0["2016":].mean(axis=1); HARD, GOOD = (2022, 2025, 2026), (2019, 2020, 2021, 2023, 2024)
def split(P):
    """day x coin tables of each part, bps of the coin's equal part"""
    p, t, r = (P[k].reindex(columns=CO)["2018":] for k in ("pos", "turn", "ret")); on = r.notna(); ix = p.index; m = M0.reindex(ix).where(on); y = pd.Series(ix.year.clip(2022, 2026), ix); L = pd.DataFrame({c: B.loc[c].reindex(y).to_numpy() for c in CO}, ix); eng = pd.Series({c: w.bt.engine_cost(c) for c in CO}); gb = r + t * eng; c = t * L; pm = (p * m); ins = (gb - pm).where(m.notna(), 0); gb2 = gb.where(m.notna(), 0)
    dm, dc = MK.rolling(365, min_periods=90).mean().shift(1).reindex(ix), M0.rolling(365, min_periods=90).mean().shift(1).reindex(ix); ym, yc = m.mean(axis=1).groupby(ix.year).transform("mean"), m.groupby(ix.year).transform("mean"); full = lambda s: pd.DataFrame({k: s for k in CO}, ix)
    pos_all = P["pos"].reindex(columns=CO); us = pos_all.reindex(pd.date_range(pos_all.index[0], pos_all.index[-1])).rolling(365, min_periods=60).mean().shift(1).reindex(ix); O = {}
    for n, (u, v) in {"1 known at the time": (full(dm), dc), "2 the year's own average": (full(ym), yc)}.items(): v = v.where(v.notna(), u); u0 = u.fillna(0); v = v.fillna(0); O[n] = {"a": p * (m - v), "b1": p * u0, "b2": p * (v - u0)}
    us = us.fillna(0); O["3 by the usual position"] = {"a": (p - us) * m, "b1": us * full(m.mean(axis=1)), "b2": us * (m - full(m.mean(axis=1)))}; return p, m, on, O, ins, c, gb - c
def main():
    R, out = [], {}
    for bk, f in (("replay", "bot.pkl"), ("v8", "bot_v8.pkl")):
        p, m, on, O, ins, c, net = split(pd.read_pickle(f"/root/prize/{f}")); N = on.sum(axis=1); yr = p.index.year; per = {**{str(y): yr == y for y in range(2018, 2027)}, "good 2019-21, 23, 24": np.isin(yr, GOOD), "HARD 2022, 25, 26": np.isin(yr, HARD), "2025-26": yr >= 2025}
        def line(x, k): s = x.sum(axis=1)[k] / N[k]; g = s.groupby(s.index.to_period("M")).agg(["sum", "count"]); a = s.mean(); return a * 1e4, float(((g["sum"] - g["count"] * a) ** 2).sum() ** .5 / len(s)) * 1e4
        gap = 0.
        for way, q in O.items():
            for sd, mask in (("both", None), ("long", p > 0), ("short", p < 0)):
                z = (lambda x: x if mask is None else x.where(mask, 0)); held = z(p.abs())
                for n, k in per.items():
                    row = {"book": bk, "way": way, "side": sd, "years": n}; h = line(held, k)[0] / 1e4; row["held"] = round(h, 4)
                    for part, x in {"a being right": q["a"], "b1 market's drift": q["b1"], "b2 coin's own drift": q["b2"], **({"i inside the day": ins, "c cost": -c, "GAIN at our cost": net} if mask is None else {"position x move": p * m})}.items(): v, e = line(z(x.fillna(0)), k); row[part] = round(v, 3); row[part + " error"] = round(e, 3); row[part + ", a dollar held"] = round(v / h, 1); row[part + ", a dollar, error"] = round(e / h, 1)
                    if mask is None: gap = max(gap, abs(row["a being right"] + row["b1 market's drift"] + row["b2 coin's own drift"] + row["i inside the day"] + row["c cost"] - row["GAIN at our cost"]))
                    R.append(row)
        lean = p.sum(axis=1) / N; mv = m.mean(axis=1); out[bk] = {"parts add up, largest gap, bps": round(gap, 4), "coin-days without a price": int((on & m.isna() & (p != 0)).sum().sum()), "net held, by year": {int(y): round(float(v), 4) for y, v in lean.groupby(yr).mean().items()}, "net held x the average coin's real move, bps a day (what a full hedge would take away)": {int(y): round(float(v) * 1e4, 2) for y, v in (lean * mv).groupby(yr).mean().items()}, "of it, the year's average position x average move": {int(y): round(float(lean[yr == y].mean() * mv[yr == y].mean()) * 1e4, 2) for y in range(2018, 2027)}, "average coin, bps a day": {int(y): round(float(v) * 1e4, 1) for y, v in mv.groupby(yr).mean().items()}, "its drift known at the time, bps a day": {int(y): round(float(v) * 1e4, 1) for y, v in MK.rolling(365, min_periods=90).mean().shift(1).reindex(p.index).groupby(yr).mean().items()}}
        x = pd.DataFrame({n: (q["a"].fillna(0).sum(axis=1) / N) for n, q in O.items()}); g, h_ = np.isin(yr, GOOD), np.isin(yr, HARD); hd = p.abs().sum(axis=1) / N
        def fall(s):
            a, b = [(s[k].groupby(s[k].index.to_period("M")).sum(), hd[k].groupby(hd[k].index.to_period("M")).sum()) for k in (g, h_)]; rt = lambda u: u[0].sum() / u[1].sum() * 1e4; er = lambda u: float(((u[0] - u[1] * u[0].sum() / u[1].sum()) ** 2).sum() ** .5 / u[1].sum()) * 1e4; return {"good, a dollar held": round(rt(a), 1), "hard": round(rt(b), 1), "fall": round(rt(b) - rt(a), 1), "error": round((er(a) ** 2 + er(b) ** 2) ** .5, 1)}
        out[bk]["(a) a dollar held, good years to hard"] = {n: fall(x[n]) for n in x}
    R = pd.DataFrame(R); R.to_csv(T / "why.csv", index=False)
    d = R[(R.book == "replay") & (R.side == "both")].set_index(["way", "years"]); 
    for n in O: v = [d.loc[(n, y), "a being right"] for y in ("2022", "2025", "2026")]; t = d.loc[(n, "HARD 2022, 25, 26")]; out.setdefault("the mark, replay", {})[n] = {"above 0 each": bool(min(v) > 0), "2022, 2025, 2026": v, "together, errors": round(t["a being right"] / t["a being right error"], 2)}
    (T / "why.json").write_text(json.dumps(out, indent=1) + "\n"); pd.set_option("display.width", 260); show = [c for c in R if "dollar" not in c and c not in ("way", "book", "side")]
    for bk in ("replay", "v8"):
        for way in O:
            for sd in ("both", "long", "short"): print("\n##", bk, "|", way, "|", sd); print(R[(R.book == bk) & (R.way == way) & (R.side == sd)][show].dropna(axis=1, how="all").to_string(index=False))
    print(json.dumps(out, indent=1))
if __name__ == "__main__": main()
