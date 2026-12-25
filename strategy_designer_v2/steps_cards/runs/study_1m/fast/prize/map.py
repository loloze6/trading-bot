"""The map: prize, lines, signals. Rules in RUN.md, written before.   VENV_PYTHON -W ignore prize/map.py   -> tables/map.json, lines.csv, signals.csv"""
import json, numpy as np, pandas as pd; from pathlib import Path
H = Path(__file__).resolve().parent; T = H / "tables"; C = pd.read_pickle("/root/prize/close.pkl"); CO = list(C.columns); born = C.apply(lambda s: s.first_valid_index()); C = C.ffill(limit=6)["2020-01-01":]; OK = pd.DataFrame({c: C.index >= born[c] + pd.Timedelta("90D") for c in CO}, C.index) & C.notna(); rg = np.random.default_rng(7)
B = pd.read_csv("/root/lasting/spread/by_coin.csv", index_col=0)[[str(y) for y in range(2022, 2027)]].map(lambda v: float(str(v).split(" ")[0]) if str(v) != "nan" else np.nan); B = B.fillna(B.max()); B.columns = range(2022, 2027)
SP = {"1 hour": 1, "4 hours": 4, "a day": 24, "a week": 168}; YR = {"good: 2020, 21, 23, 24": (2020, 2021, 2023, 2024), "hard: 2022, 25, 26": (2022, 2025, 2026), **{str(y): (y,) for y in range(2020, 2027)}}; KIND = ("own way", "coin against coin")
def grid(h):
    ix = C.index[C.index.hour % h == 0] if h < 24 else C.index[C.index.hour == 0] if h == 24 else C.index[(C.index.hour == 0) & (C.index.weekday == 0)]; P = C.loc[ix]; r = (P.shift(-1) / P - 1).where(OK.loc[ix]).iloc[:-1]; ix = r.index; c = pd.DataFrame({k: B.loc[k].reindex(np.clip(ix.year, 2022, 2026)).to_numpy() for k in CO}, ix) / 1e4; return r, c.where(r.notna())
rel = lambda x: x.sub(x.mean(axis=1), axis=0)
def fill(e, live):
    """an error borrowed from a time when the coin was not there is taken from another coin of that time (left at 0, such a forecast would be right every time)"""
    none = live & (e == 0); have = np.where(e != 0, 1., 0.); have[have.sum(1) == 0] = 1; cum = np.cumsum(have, 1) / have.sum(1)[:, None]; i, j = np.nonzero(none); u = rg.random(len(i)); e = e.copy(); pick = (cum[i] < u[:, None]).sum(1).clip(0, e.shape[1] - 1); e[i, j] = e[i, pick] * rg.choice([-1, 1], len(i)); return np.where(live, e, 0)
def bench(r, c, h, cheap=False):
    """prize and the two lines, by year group"""
    out = {}; per = 24 / h; n = r.notna().sum(axis=1)
    for kind in KIND:
        m = r if kind == "own way" else rel(r); s = m.rolling(max(int(30 * 24 / h), 8), min_periods=max(int(10 * 24 / h), 6)).std().shift(1); z = (m / s).clip(-8, 8)
        for y, ys in YR.items():
            k = r.index.year.isin(ys); M, Z, K = m[k], z[k].fillna(0).to_numpy(), c[k].fillna(0).to_numpy(); mm = M.fillna(0).to_numpy(); live = (M.notna() & z[k].notna()).to_numpy(); 
            if cheap: # the 8 coins cheapest for their moves in these years
                q = (c[k].mean() / m[k].abs().mean()).where(live.sum(0) > .5 * len(live)).nsmallest(8).index; live = live & np.isin(CO, q)[None, :]
            N = np.maximum(live.sum(1), 1); good = live.sum(1) >= 5; W = lambda x: ((np.where(live, x, 0)).sum(1) / N)[good]
            sg = np.sign(mm); pr = W(np.abs(mm)) ; turn = np.abs(np.diff(np.where(live, sg, 0), axis=0, prepend=0)); prize = (pr - W(turn * K)).mean() * per * 1e4
            RHO = np.array([0, .005, .01, .02, .03, .05, .08, .12, .18, .27, .4, .6]); G, S, A = np.zeros(len(RHO)), np.zeros(len(RHO)), np.zeros(len(RHO)); J = 20; zz = np.where(live, Z, 0); zz = zz / zz[live].std()
            for j in range(J):
                e = np.roll(zz, rg.integers(len(zz) // 5, max(4 * len(zz) // 5, len(zz) // 5 + 1)), axis=0); e = fill(e, live); e = e / e[live].std()
                for i, p in enumerate(RHO):
                    for sgn in (1, -1): f = p * zz + (1 - p * p) ** .5 * sgn * e; f = f / np.abs(f[live]).mean(); g = W(f * mm) - W(np.abs(np.diff(np.where(live, f, 0), axis=0, prepend=0)) * K); G[i] += g.mean() / (2 * J); S[i] += g.std() / (2 * J); A[i] += (np.sign(f[live]) == np.sign(mm[live])).mean() / (2 * J)
            SR = G / S * (365 * per) ** .5; at = lambda v, x: float(np.interp(v, x, RHO)) if x.max() >= v else None; p0, p1 = at(0, G), at(1, SR); sh = lambda p: None if p is None else round(100 * float(np.interp(p, RHO, A)), 1); xx = np.where(live, mm, np.nan)[good]; vr = np.nanvar(np.nanmean(xx, 1)) / np.nanmean(np.nanvar(xx, 0)); nb = 1 / vr
            out[(kind, y)] = {"middle move, bps": round(float(np.abs(mm[live]).mean()) * 1e4, 1), "cost of a dollar traded, bps": round(float(K[live].mean()) * 1e4, 1), "PRIZE after cost, bps a day": round(prize, 0), "prize before cost": round(pr.mean() * per * 1e4, 0), "link to PAY": None if p0 is None else round(p0, 3), "share right to pay": sh(p0), "link for SHARPE 1": None if p1 is None else round(p1, 3), "share right for Sharpe 1": sh(p1), "separate bets at a time": round(float(nb), 1) if kind == "own way" else None, "periods": int(good.sum())}
    return out
def signals():
    z = np.load("/root/prize/price/tables/effects_positions.npz"); E = pd.DataFrame(np.cumsum(z["change"].T.astype(int), axis=0) / 1000, pd.date_range(str(z["first"]), periods=int(z["hours"]), freq="h"), [c.removeprefix("1000") for c in z["coins"]]); E.index += pd.Timedelta("1h")      # price/effects_check.py: row t = the hour that starts at t, known at its close
    L = pd.read_csv("/root/prize/final_changes.csv.gz", parse_dates=["known_at"]).pivot(index="known_at", columns="coin", values="way").resample("h").last().ffill().fillna(0); o = pd.read_csv("/root/prize/learning/share/signals/learning_trees_4h.csv.gz", parse_dates=["known_at"]).pivot(index="known_at", columns="coin", values="way").resample("h").last().ffill().fillna(0); L = pd.concat([o[:"2021-12-31 23:00"], L[L.index >= "2022-01-01"]]); b = pd.read_pickle("/root/prize/bot.pkl")["pos"]; b.index = pd.to_datetime(b.index)
    return {"the bot": b, "learning model": L, "106 effects": E}
def place(sig):
    R = []
    for nm, P in sig.items():
        for sp, h in SP.items():
            if nm == "the bot" and h < 24: continue
            r, c = grid(h); p = P.reindex(r.index) if nm == "the bot" else P.reindex(r.index, method="ffill", tolerance=pd.Timedelta("2h")); p = p.reindex(columns=CO).where(r.notna()); p = p[(p.index >= P.index[0]) & p.notna().any(axis=1)]; r, c = r.loc[p.index], c.loc[p.index]; p = p.fillna(0).where(r.notna())
            for kind in KIND:
                q, m = (p, r) if kind == "own way" else (rel(p), rel(r)); tr = (q.fillna(0) - q.fillna(0).shift(1).fillna(0)).abs()
                for y, ys in YR.items():
                    k = q.index.year.isin(ys)
                    if k.sum() < 25: continue
                    a, mv, t_, k_ = q[k], m[k], tr[k], c[k]; v = a.notna().to_numpy(); x, u = a.to_numpy()[v], mv.to_numpy()[v]; 
                    if x.std() == 0: continue
                    lk = float(np.corrcoef(x, u)[0, 1]); cost = float(np.nanmean((t_ * k_).to_numpy()[v])); need = cost / (x.std() * u.std()); g = (a * mv).mean(axis=1); mo = g.groupby(g.index.to_period("M")).agg(["sum", "count"]); 
                    cv = pd.DataFrame((np.where(v, a - x.mean(), 0) * np.where(v, mv - u.mean(), 0)).sum(1), a.index)[0]; cm = cv.groupby(cv.index.to_period("M")).sum(); er = float(((cm - cm.mean()) ** 2).sum() ** .5 / len(x) / (x.std() * u.std())); R.append({"signal": nm, "speed": sp, "kind": kind, "years": y, "link": round(lk, 4), "error": round(er, 4), "link it needed to pay": round(need, 4), "link over need": round(lk / need, 2), "held": round(float(np.abs(x).mean()), 4), "traded a period over held": round(float(np.nanmean(t_.to_numpy()[v]) / np.abs(x).mean()), 2), "gain before cost a dollar traded, bps": round(1e4 * float((x * u).mean()) / float(np.nanmean(t_.to_numpy()[v])), 1), "cost a dollar traded, bps": round(1e4 * cost / float(np.nanmean(t_.to_numpy()[v])), 1), "correlated part alone": round(1e4 * lk * x.std() * u.std() / float(np.nanmean(t_.to_numpy()[v])), 1)})
    return pd.DataFrame(R)
def main():
    X = []
    for sp, h in SP.items():
        r, c = grid(h)
        for who, ch in (("25 coins", False), ("the 8 cheapest for their moves", True)):
            for (kind, y), v in bench(r, c, h, ch).items(): X.append({"coins": who, "speed": sp, "kind": kind, "years": y, **v})
    X = pd.DataFrame(X); X.to_csv(T / "lines.csv", index=False); print(X[X.years.str.contains("good|hard")].to_string()); S = place(signals()); S.to_csv(T / "signals.csv", index=False); print(S[S.years.str.contains("good|hard")].to_string())
if __name__ == "__main__": main()
