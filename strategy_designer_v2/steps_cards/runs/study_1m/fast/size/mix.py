"""HOW THE SURVIVORS ARE COMBINED: one rule, written and committed before the first reading of 2022 on is known (asked by the study session, 2026-12-24).
  VENV_PYTHON size/mix.py choose                       days to 2021-12-31 only: makes the two choices below, tests every subset -> size/mix.json
  VENV_PYTHON size/mix.py dry                          the final path, 2021 playing the part of "2022 on": must give `choose`'s own days back
  VENV_PYTHON size/mix.py final learning=F limits=F twins=F      only the bets that PASSED their reading, F = the daily series of that reading (date, gain after costs, same unit as to 2021) -> size/mix_final.json, .csv.   No choice is left.
THE RULE
- Each bet's size on a day = SWING x part / root(sum of the parts squared) / its own usual daily swing (the larger of its last 90 days', 60 needed, and all its past's), known the day before. Parts are equal; the bot counts as BOT_PARTS.
- MONEY: size x the most money that bet ever had at work at size 1 (MOST) is what it may ask for. If the bets together may ask for more than CAP times the account, all are cut alike, that day, BEFORE any fill (direction 10: a cap that acts after the fill is too late;
  direction 5's orders fill together, so the money is reserved, not hoped free).
- CAP = 1 x the account. Why: in the worst hour to 2021 direction 5's purchases lost 11.8 % with 0.67 of the account at work: 18 % of the money used. With no more than the account at work, an hour like it costs at most about 18 %, inside a 20 % worst fall. No borrowing either.
- MOST: bot 0.18 (largest at a midnight, bot_positions_to_2021), learning 1.0 (all coins at once), limits 0.67 (its RUN.md), twins: the most bets ever open at once x one bet (its series is a gain per bet), read from its signals.
CHOICES, made by `choose` on days to 2021, criteria written before:
- BOT_PARTS: 2, unless 1 gives a Sharpe higher by 0.1 or more on the average of the 7 subsets holding the bot, with each new bet keeping HALF its gain and learning at 15 bps. Why 2 by default: the bot runs live and was tested most; the others were picked this night.
- SWING: the largest multiple of 0.1 % a day whose worst fall is 20 % or less for all four together, half gains, learning at 15 bps, WITHOUT the cap. It then holds for every subset.
SHOWN for the 15 subsets, learning at 9.5, 15 and 20 bps, with whole and with HALF gains of the new bets (half of each one's average day taken off every day; the bot keeps its own): Sharpe; a day at a 20 % worst fall, its worst day, the money it may ask for;
and the rule as it would run (SWING, CAP): a day, worst fall, worst day. Same days for all.
PROPOSED PASS MARK for the final mix (the study session decides): Sharpe at least 0.2 over the bot alone on the same days. If nothing survives, there is no mix.
  Made STRICTER after `choose` was read and before any reading of 2022 on: the mix must ALSO earn at least as much a day as the bot alone, both under this same rule. To 2021 a higher Sharpe came with a smaller gain a day, the cap taking the bot's room.
EXPECTED: Sharpe of all four about 4 whole and 2.8 half; the cap binds often, because twins and learning use much money; 0.1 to 0.2 % a day half, under 10 % of the way to 2 %.
LIMITS: every new bet was chosen on these days: whole gains are a ceiling. Days are valued at midnight: direction 5 fell 11 to 13 % inside days where midnights say 5. Changes of size are not charged. Orders of two bets on one coin are not netted. 2018 to 2021 were rich years for the bot.
Why this can't leak: sizes use days before; MOST, CAP, SWING, BOT_PARTS are fixed here on days to 2021; `choose` cuts every file at 2021-12-31 (the bot's file goes further: cut on reading)."""
import itertools, json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; F = HERE.parent; sys.path[:0] = [str(HERE), str(F)]
import fast
NEW, CAP, A = ("learning", "limits", "twins"), 1.0, "2018-09-02"; CH = HERE / "mix_choices.json"; LC = HERE / "learning_costs_to_2021.csv.gz"
def rd(f, col=0, stop="2021-12-31"): d = pd.read_csv(f, index_col=0, parse_dates=True); return d.iloc[:, col].astype(float).groupby(level=0).sum()[:stop]
def past(cost="9.5"): L = pd.read_csv(LC, index_col=0, parse_dates=True)[cost]; return {"bot": rd(F / "bot_daily.csv.gz"), "learning": L, "limits": rd(F / "limits/daily/C k4 half.csv.gz"), "twins": rd(F / "twins/opening_daily.csv.gz")}
def swing(d): return np.maximum(d.rolling(90, min_periods=60).std(), d.expanding(60).std()).shift(1)
def mix(S, parts, sw, most, cap=CAP, live=None):
    """S: name -> daily gains at size 1 -> daily gain of the mix, money it may ask for. A bet with no usual swing yet is out, its part idle."""
    X = pd.DataFrame(S).sort_index(); V = pd.DataFrame({k: swing(d.dropna()).reindex(X.index) for k, d in X.items()}); p = pd.Series({k: parts if k == "bot" else 1. for k in X}); Z = (sw * p / float((p ** 2).sum()) ** .5 / V).replace(np.inf, np.nan).fillna(0); m = (Z * pd.Series(most)[list(X)]).sum(axis=1)
    cut = (cap / m).clip(upper=1).fillna(1) if cap else 1.; return (Z.mul(cut, axis=0) if cap else Z).mul(X.fillna(0)).sum(axis=1), m
def fall(d): e = np.r_[1., (1 + d).cumprod()]; return float(1 - (e / np.maximum.accumulate(e)).min())
def at20(d):
    lo, hi = 0., 200.
    for _ in range(50): k = (lo + hi) / 2; lo, hi = (k, hi) if d.min() * k > -1 and fall(d * k) < .2 else (lo, k)
    return lo
def halve(S): return {k: d if k == "bot" else d - .5 * d[A:].mean() for k, d in S.items()}
def costs():
    if LC.exists(): return
    import hold, candles, minutes
    C = candles.panel("1h")["close"]; m = hold.raw("move"); m.index = m.index - pd.Timedelta("1h"); p = hold.base_rule(m.reindex(index=C.index, columns=C.columns)[hold.A:]); px = fast.panel_from(C[hold.A:], "1h"); out = {}
    for c in (9.5, 15, 20): h, r, g, k, f, t, n = fast.run(p, px, 0, c * 1e-4); out[str(c)] = (g - k - f).sum(axis=1).div(n).fillna(0).resample("D").sum()
    d = pd.DataFrame(out); q = rd(F / "learning/tables/trees_4h_binance_daily_to_2021.csv.gz"); print("learning rebuilt: link with its published days", round(d["9.5"].corr(q), 4), "sharpe", {c: fast.sh(d[c]) for c in d}); d.to_csv(LC, float_format="%.6g")
MOST_TWINS = 10.      # counted on 2026-12-24 in twins/share/signals/opening_top50.csv.gz (twins' branch): most coins with a bet in one hour to 2021: 10 (2019-10-26 02:00); in 999 hours of 1,000 at most 3
def subsets(): return [s for k in range(1, 5) for s in itertools.combinations(("bot", *NEW), k)]
def choose():
    costs(); most = {"bot": .18, "learning": 1., "limits": .67, "twins": MOST_TWINS}; T0 = past("15"); st = max(swing(d[A:] if k == "bot" else d).first_valid_index() for k, d in T0.items()); H15 = halve(T0); B = [s for s in subsets() if "bot" in s and len(s) > 1]; av = {}
    for p in (1, 2): av[p] = round(float(np.mean([fast.sh(mix({k: H15[k] for k in s}, p, .01, most, None)[0][st:]) for s in B])), 3)
    parts = 1 if av[1] - av[2] >= .1 else 2; grid = [round(.001 * i, 4) for i in range(1, 60)]; ok = [g for g in grid if fall(mix(H15, parts, g, most, None)[0][st:]) <= .2]; sw = max(ok); out = {"first day judged": str(st.date()), "average sharpe, bot as 1 and 2 parts": av, "BOT_PARTS": parts, "SWING": sw, "CAP": CAP, "MOST": most}; CH.write_text(json.dumps(out, indent=1) + "\n"); print(out); R = {"choices": out}
    print("subset | learning's cost | gains | sharpe | at a 20 % fall: % a day, share of 2 %, worst day %, money it may ask for | the rule as it runs: % a day, worst fall %, worst day %, days the cap cuts of 100")
    for s in subsets():
        for c in (("9.5", "15", "20") if "learning" in s else ("-",)):
            S = {k: past("9.5" if c == "-" else c)[k] for k in s}
            for g, Y in (("whole", S), ("half", halve(S))):
                if s == ("bot",) and g == "half": continue
                d, m = mix(Y, parts, sw, most, None); d, m = d[st:], m[st:]; r = mix(Y, parts, sw, most)[0][st:]; k = at20(d) if d.mean() > 0 else np.nan; a = 100 * float(np.expm1(np.log1p(d * k).mean())) if k == k else np.nan
                R[f"{' + '.join(s)} | {c} | {g}"] = v = [fast.sh(d), round(a, 3), round(a / 2 * 100, 1), round(100 * d.min() * k, 1), round(float(m.max() * k), 1), round(100 * float(np.expm1(np.log1p(r).mean())), 3), round(100 * fall(r), 1), round(100 * r.min(), 1), round(100 * float((m > CAP).mean())), fast.sh(r)]; print(" + ".join(s), "|", c, "|", g, "|", *v, flush=True)
    (HERE / "mix.json").write_text(json.dumps(R, indent=1, default=float) + "\n")
def apply(after, a, stop):
    """after: name -> series from day `a`; the days before come from the committed files to 2021"""
    c = json.loads(CH.read_text()); assert set(after) <= {"bot", *NEW} and "bot" in after, "unknown bet"; P = past("9.5"); S = {k: pd.concat([P[k][:pd.Timestamp(a) - pd.Timedelta("1D")], d[a:stop]]) for k, d in after.items()}; bad = [k for k, d in S.items() if d.index.has_duplicates or d[a:].empty]; assert not bad, bad
    out = {}; D = {}
    for n, X in {"the bot alone": {"bot": S["bot"]}, "the mix": S}.items():
        d, m = mix(X, c["BOT_PARTS"], c["SWING"], c["MOST"]); d, m = d[a:], m[a:]; D[n] = d; out[n] = {"bets": list(X), "days": [str(d.index[0].date()), str(d.index[-1].date())], "sharpe": fast.sh(d), "t": round(float(d.mean() / d.std() * len(d) ** .5), 2), "a day %": round(100 * float(np.expm1(np.log1p(d).mean())), 4), "worst fall %": round(100 * fall(d), 1), "worst day %": round(100 * float(d.min()), 1), "days the cap cuts, of 100": round(100 * float((m > c["CAP"]).mean())), "by year": {int(y): fast.sh(v) for y, v in d.groupby(d.index.year)}}
    more = len(S) > 1; x, y = out["the mix"], out["the bot alone"]; out["PASSES the mark proposed"] = {"sharpe 0.2 over the bot alone": bool(more and x["sharpe"] - y["sharpe"] >= .2), "earns at least as much a day": bool(more and x["a day %"] >= y["a day %"])}; out["KEEP THE MIX"] = all(out["PASSES the mark proposed"].values()); return out, D
if __name__ == "__main__":
    w = sys.argv[1]
    if w == "choose": choose()
    if w == "dry":
        P = past("9.5"); o, D = apply({k: d["2021":] for k, d in P.items()}, "2021-01-01", "2021-12-31"); c = json.loads(CH.read_text()); same = mix(P, c["BOT_PARTS"], c["SWING"], c["MOST"])[0]["2021":]; assert np.allclose(same, D["the mix"]), "the final path differs"; print("the final path gives the same days: ok"); print(json.dumps(o, indent=1))
    if w == "final":
        f = dict(x.split("=", 1) for x in sys.argv[2:]); assert f and set(f) <= set(NEW), "name the bets that passed"; o, D = apply({"bot": rd(F / "bot_daily.csv.gz", stop="2026-08-31"), **{k: rd(v, stop="2026-08-31") for k, v in f.items()}}, "2022-01-01", "2026-08-31"); print(json.dumps(o, indent=1)); (HERE / "mix_final.json").write_text(json.dumps(o, indent=1) + "\n"); pd.DataFrame(D).to_csv(HERE / "mix_final.csv", float_format="%.6g")
