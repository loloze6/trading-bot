"""The candidate's neighbours, its daily series, panics by their cause, and each coin's habit after a very large move.
  STUDY_CACHE=/root/crowd_data VENV_PYTHON -W ignore runs/study_1m/fast/crowd/more.py near | cause | habit | alone
Written before the results (2026-12-24). Days to 2021.
near   BRIEFS rule 11, no new variant, none can replace the candidate: panic_worst15 with one setting a third shorter or longer: the fall over 2.67 or 5.33 h (4), its depth 2 or 4 swings (3), held 16 or
       32 h (24), usual swing over 20 or 40 days (30); and double cost. Asked: at least 6 of the 8 with t above 1.5, and Sharpe above 0 at double cost. Also writes daily.csv.gz for the checker.
cause  a measure, no choice made on it: the candidate's gain by the start of the panic (joined when under 24 h apart): UTC hours 0 to 8, 8 to 16, 16 to 24; Saturday and Sunday or not; BTC falling 3 of its own
       swings too or not. Expected: more in thin hours (0 to 8, weekend), where fewer people stand against the crowd.
alone  variant 24. A coin that falls ALONE falls for a reason (news on it, read slowly), unlike a panic: the coin's 4-h move less the average coin's is -3 of its usual swings while the average coin moved
       less than 1 of its own -> SELL it, 24 h (hours, Kraken spot, fast.panel).
habit  variants 25 (days: move of 2.5 swings in a day, next day) and 26 (hours: move of 4 swings in an hour, next 24 h). Does THIS coin have a habit? Its score = the average, over its own earlier cases
       whose outcome is over, of (the way of the move x the next return). At least 5 cases. BET the habit: with the move if the score is above 0, against it if below. A measure beside: the rank
       correlation between score and next outcome over all cases, and 1,000 draws in which each case's coin is shuffled among all cases (the habit, if any, is then nobody's). Expected: nothing.
Bar for 24 to 26: t 2.9 (26 variants), one bar late still earns (Sharpe), 3 of the 4 years above 0.
Why this can't leak: closed bars only; a habit counts a case only once its outcome's last bar is closed; the 4 neighbours read what the candidate reads."""
import json, os, sys
from pathlib import Path
import numpy as np, pandas as pd
import crowd as K, minutes as M; fast = K.fast
def quarters(): q = pd.read_pickle(Path(os.environ["STUDY_CACHE"]) / "quarters.pkl")["close"].reindex(columns=fast.COINS).dropna(axis=1, how="all"); return fast.panel_from(q, "15min")
def daily(pos, px, cost=fast.COST): h, r, g, c, f, t, n = fast.run(pos, px, cost=cost); return (g - c - f).sum(axis=1).div(n).fillna(0).resample("D").sum(), h
def alone(px):
    C = px["close"].ffill(limit=24); lr = np.log(C).diff(); m = lr.mean(axis=1); mz = m.rolling(4).sum() / (m.rolling(720, min_periods=480).std() * 2); d = lr.sub(m, axis=0); k = d.rolling(4).sum() / (d.rolling(720, min_periods=480).std() * 2)
    return K.hold((k <= -3).mul(mz.abs() < 1, axis=0) * -1.0, 24)
def habit(px, big, ahead, usual):
    C = px["close"].ffill(limit=2); lr = np.log(C).diff(); s = lr.rolling(usual, min_periods=usual * 2 // 3).std().shift(1); z = lr / s; nx = np.log(C.shift(-ahead) / C); pos = pd.DataFrame(0.0, C.index, C.columns); rows = []
    for c in C:
        i = np.flatnonzero(z[c].abs().to_numpy() >= big); w = np.sign(z[c].to_numpy()[i]); y = w * nx[c].to_numpy()[i]; p = np.full(len(C), np.nan)
        for a, (t, way) in enumerate(zip(i, w)):
            old = y[:a][i[:a] + ahead <= t]; old = old[np.isfinite(old)]
            if len(old) >= 5: sc = old.mean(); p[t] = way * np.sign(sc); rows.append((c, C.index[t], sc, y[a]))
        q = pd.Series(p, C.index); pos[c] = (q.ffill(limit=ahead - 1) if ahead > 1 else q).fillna(0)
    return pos, pd.DataFrame(rows, columns=["coin", "t", "score", "next"]).dropna(), z, nx
def show(name, pos, px):
    j = fast.judge(pos, px, name, save=False, verbose=False); print(K.line(name, j), "| random", M.turned(pos, px)); f = K.HERE / "more.json"; o = json.loads(f.read_text()) if f.exists() else {}; o[name] = j; f.write_text(json.dumps(o, indent=1) + "\n")
if __name__ == "__main__":
    w = sys.argv[1]
    if w == "near":
        px = quarters(); f = K.HERE / "near.json"; O = {}
        for nm, k in {"as is": {}, "fall 2.67h": {"fell": 2.75}, "fall 5.33h": {"fell": 5.25}, "depth 2": {"deep": 2}, "depth 4": {"deep": 4}, "held 16": {"keep": 16}, "held 32": {"keep": 32}, "usual 20 d": {"usual": 480}, "usual 40 d": {"usual": 960}}.items():
            p = M.worst(px, 4, **k); j = fast.judge(p, px, nm, save=False, verbose=False); a, b = j["as decided"], j["1 bar late"]; c15 = daily(p, px, 15e-4)[0]; O[nm] = {"at 15 bps": fast.sh(c15[c15.ne(0).idxmax():]), "t": a["t"], "sharpe": a["sharpe"], "15 min late": b["sharpe"], "double cost": a["at double cost, sharpe"], "years": a["sharpe by year"], "net a trade": a["after costs"], "win/loss": a["average win / average loss, after costs"], "won after costs": a["won after costs, of 100"]}; print(nm, O[nm], flush=True)
            if not k: d = daily(p, px)[0]; d.rename("panic_worst15").to_csv(K.HERE / "daily.csv.gz", float_format="%.8g")
        f.write_text(json.dumps(O, indent=1) + "\n")
    if w == "cause":
        px = quarters(); C = px["close"]; p = M.worst(px, 4); h, r, g, c, f, t, n = fast.run(p, px); x = (g - c - f).sum(axis=1).div(n).fillna(0); now = M.worst(px, 4, hold=False).abs().sum(axis=1) > 0; T = pd.Series(now.index[now]); ev = T.diff() > pd.Timedelta("24h"); st = pd.DatetimeIndex(T[ev | (T.index == 0)])
        e = pd.Series(np.searchsorted(st, x.index - pd.Timedelta("15min"), side="right") - 1, x.index); G = x[e >= 0].groupby(e[e >= 0]).sum() * 1e4; lb = np.log(C.BTC.ffill()).diff(); bz = lb.rolling(16).sum() / (lb.rolling(2880, min_periods=1920).std() * 4); D = pd.DataFrame({"gain": G.to_numpy(), "hours": pd.cut(st.hour, [-1, 7, 15, 23], labels=["0-8", "8-16", "16-24"]), "weekend": st.dayofweek >= 5, "btc too": (bz.reindex(st) <= -3).to_numpy(), "year": st.year})
        for k in ("hours", "weekend", "btc too", "year"): print(D.groupby(k, observed=True).gain.agg(panics="size", mean_bps="mean", error=lambda v: v.std() / len(v) ** .5, won=lambda v: 100 * (v > 0).mean()).round(1).to_string(), "\n")
    if w == "alone": px = fast.panel("1h"); show("alone", alone(px), px)
    if w == "habit":
        for nm, bar, a in (("habit_day", "1d", (2.5, 1, 30)), ("habit_hour", "1h", (4, 24, 720))):
            px = fast.panel(bar); pos, R, z, nx = habit(px, *a); cut = pd.Timestamp("2020-03-12"); q = habit({"close": px["close"][:cut]}, *a)[0]; assert np.allclose(q, pos[:cut]), "leak"
            rc = R.score.corr(R.next, method="spearman"); rng = np.random.default_rng(1); al = [(c, t, v) for c in z for t, v in (np.sign(z[c]) * nx[c]).where(z[c].abs() >= a[0]).dropna().items()]; A = pd.DataFrame(al, columns=["coin", "t", "y"]).sort_values("t"); H = pd.Timedelta(hours=fast.H[bar] * a[1])
            tt, cc, y = A.t.to_numpy(), A.coin.to_numpy(), A.y.to_numpy(); dr = []
            for _ in range(1000):
                u = rng.permutation(cc); s = np.full(len(y), np.nan)
                for c in np.unique(cc):
                    i = np.flatnonzero(u == c); cs = np.concatenate([[0], np.cumsum(y[i])]); m = np.searchsorted(tt[i], tt[i] - H.to_timedelta64(), side="right"); s[i] = np.where(m >= 5, cs[m] / np.maximum(m, 1), np.nan)
                ok = np.isfinite(s); dr.append(pd.Series(s[ok]).corr(pd.Series(y[ok]), method="spearman"))
            print(nm, "cases", len(R), "| the habit predicts the next: rank correlation", round(rc, 3), "| shuffled coins as good, of 100", round(100 * float(np.mean(np.array(dr) >= rc)), 1), "| coins with a habit to go on", int((R.groupby("coin").score.last() > 0).sum()), "of", R.coin.nunique()); show(nm, pos, px)
