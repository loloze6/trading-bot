"""Two checks of the candidate (falls.py, unchanged; no new variant), asked by the study session before any precise candidate.
  VENV_PYTHON top25.py list|same      -> top25.json
RULES, written and committed before any result (the time is the commit's).
- list (rule 17): the 25 coins MOST TRADED AT THE TIME, dead ones in (scales/at_the_time.py `merged`, `members`), Binance hours, 2018-08-26 to 2021. "All coins" of the rule = the list of the day: the limit of agitation comes from the ratios of
  the coins while on the list. A coin that leaves the list is sold. It is now the MAIN figure (the study session): it STANDS if Sharpe after costs is at least 0.5 and it earns one bar late; it PASSES the direction's bar if t is at least 3.6 there
  (107 variants). Ours and the others apart, 20 bps a side, without the 10 best days, and the falls without agitation beside.
- same: is it the same bet as learning_trees_4h (daily gains, Binance, to 2021)? Correlation by day and by 7 days, what is left of each once the other is taken out (t), and the two together at equal risk beside the better one alone.
  SAME BET if the 7-day correlation is over 0.6 and nothing is left of FALLS (t under 1.5). SEPARATE if the correlation is under 0.3. The same with the candidates of scales and premium.
- Expected: list: Sharpe 1 to 1.6, others at least three quarters of ours. same: correlation 0.3 to 0.5 with the model, something left of FALLS (t about 2).
Why this can't leak: the list uses the 30 days before; the rest as in falls.py; daily files checked to end in 2021."""
import json, sys
import numpy as np, pandas as pd
import minutes, fast, candles, falls
from attack import t_
from breaks import limits, HERE
S = HERE.parent; f_ = HERE / "top25.json"
def keep(k, v): r = json.loads(f_.read_text()) if f_.exists() else {}; r[k] = v; f_.write_text(json.dumps(r, indent=1, default=float) + "\n"); print(k, json.dumps(v, default=float, indent=1), flush=True)
def signal(C, M, when="falls"):
    a = C.pct_change(fill_method=None).abs(); u = a.rolling(720, min_periods=600).mean(); q = a.rolling(24, min_periods=20).mean() / u; m = ((C / C.shift(24) - 1) / (u * 24 ** .5)).clip(-1, 1); agi = q.gt(limits(q.where(M), .8), axis=0)
    x = (-m).clip(lower=0).where(agi if when == "falls" else ~agi & q.notna(), 0).where(M, 0).fillna(0); x = x[x.index.hour % 4 == 3]; x.index = x.index - pd.Timedelta("3h"); k = M[M.index.hour % 4 == 3]; k.index = k.index - pd.Timedelta("3h"); return x.rolling(6, min_periods=1).mean().where(k, 0), k
if __name__ == "__main__":
    if sys.argv[1] == "list":
        sys.path.insert(0, str(S / "scales")); import at_the_time as L
        px = L.merged("1h"); M = L.members(px, "1h"); C, ours = px["close"], px["ours"]; C4 = C.resample("4h").last(); A = L.A; assert C.index[-1] <= pd.Timestamp("2021-12-31 23:00") and not {"ICP", "CVX", "QNT", "MANA"} & set(C)
        for w in ("falls", "falls without agitation"):
            x, k = signal(C, M, w); n = k.sum(axis=1).replace(0, np.nan); one = lambda late=0, cost=fast.COST: fast.run(x, {"close": C4, "bar": "4h", "from": None}, late, cost); day = lambda z: z.sum(axis=1).div(n).fillna(0).resample("D").sum()[A:]; h, r, g, c, f, t, _ = one(); d = day(g - c - f); L1 = one(1); d1 = day(L1[2] - L1[3] - L1[4]); d2 = d - day(c); g, t, net = g[A:], t[A:], (g - c - f)[A:]; per = lambda s: round(1e4 * float(g[s].sum().sum() / t[s].sum().sum()), 1); oth = [c for c in C if c not in ours and t[c].sum() > 0]; mk = (r.where(k)).mean(axis=1).fillna(0).resample("D").sum()[A:]; b = d.cov(mk) / mk.var(); e = (1 + d).cumprod(); z20 = d - (20 / 9.5 - 1) * day(c)
            keep(f"25 most traded at the time: {w}", {"sharpe": fast.sh(d), "t": t_(d), "one bar late, sharpe, t": [fast.sh(d1), t_(d1)], "double cost": fast.sh(d2), "20 bps a side": [fast.sh(z20), t_(z20)], "by year": {int(y): fast.sh(v) for y, v in d.groupby(d.index.year)}, "bps a dollar": per(list(C)), "ours": per(ours), "the others": per(oth), "others' share of the dollars %": round(100 * float(t[oth].sum().sum() / t.sum().sum())), "coins up": f"{int((net.sum()[t.sum() > 0] > 0).sum())} of {int((t.sum() > 0).sum())}",
                "without the 10 best days, t": t_(d.sort_values()[:-10]), "without the 20 best days, t": t_(d.sort_values()[:-20]), "market taken out: share, t": [round(b, 3), t_(d - b * mk)], "holding the list, sharpe": fast.sh(mk), "worst fall %": round(100 * float(1 - (e / e.cummax()).min()), 1), "a day %": round(100 * d.mean(), 4), "distance to 2 % a day": fast.distance(d), "at work %": round(100 * float((h.abs().sum(axis=1) / n)[A:].mean()), 1)})
            if w == "falls": d.rename("falls_top25").to_csv(HERE / "falls_top25_daily.csv", float_format="%.6g")
    else:
        B = candles.panel("1h"); p4 = falls.four(B); x = falls.signal(B["close"]); h, r, g, c, f, t, n = fast.run(x, p4); me = (g - c - f).sum(axis=1).div(n).fillna(0).resample("D").sum()["2018-04":]; rd = lambda p: pd.read_csv(S / p, index_col=0, parse_dates=True).iloc[:, 0]
        O = {"learning_trees_4h": rd("learning/tables/trees_4h_binance_daily_to_2021.csv.gz"), "scales own16": rd("scales/candidate_daily.csv.gz"), "premium avg24 long": rd("premium/avg24_long_daily.csv"), "the bot": rd("bot_daily.csv.gz")[:"2021-12-31"]}; tr = pd.read_csv(HERE / "falls_top25_daily.csv", index_col=0, parse_dates=True).iloc[:, 0] if (HERE / "falls_top25_daily.csv").exists() else None
        for who, m in {"25 coins": me, **({"most traded": tr} if tr is not None else {})}.items():
            for k, o in O.items():
                assert o.index[-1] <= pd.Timestamp("2021-12-31"); y = pd.concat({"me": m, "o": o}, axis=1).dropna(); b1, b2 = y.me.cov(y.o) / y.o.var(), y.me.cov(y.o) / y.me.var(); v = y / y.std(); s = fast.sh
                keep(f"FALLS on {who} x {k}", {"days in common": len(y), "correlation, 1 day": round(y.corr().iloc[0, 1], 2), "7 days": round(y.resample("7D").sum().corr().iloc[0, 1], 2), "sharpe: falls, other": [s(y.me), s(y.o)], "falls without the other, t": t_(y.me - b1 * y.o), "the other without falls, t": t_(y.o - b2 * y.me), "both at equal risk, sharpe": s(v.me + v.o), "a quarter of the risk to falls": s(.25 * v.me + .75 * v.o)})
        # where they hold: hours FALLS is in, and whether the model is long, short or out there
        z = pd.read_csv(S / "learning/share/signals/learning_trees_4h.csv.gz", parse_dates=["known_at"]); w = z.pivot_table(index="known_at", columns="coin", values="way", aggfunc="last").reindex(columns=x.columns); q = pd.concat([w, pd.DataFrame(index=x.index + pd.Timedelta("4h"))]).sort_index(); q = q[~q.index.duplicated()]; q = q.ffill().reindex(x.index + pd.Timedelta("4h")).fillna(0).set_axis(x.index)["2018-04":]; i = x["2018-04":] > 0
        keep("where FALLS holds, the model is, of 100: long, short, out", [round(100 * float(((q * 1)[i] > 0).sum().sum() / i.sum().sum())), round(100 * float((q[i] < 0).sum().sum() / i.sum().sum())), round(100 * float((q[i] == 0).sum().sum() / i.sum().sum()))]); keep("of 100 dollars-hours the model is long, FALLS holds too", round(100 * float((i & (q > 0)).sum().sum() / (q > 0).sum().sum())))
