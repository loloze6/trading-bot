"""Is the follow bet (follow.py, Kraken, the bot's 25) the same bet as crowd's "excited" or direction 1's lead?   STUDY_CACHE=DIR (hours.pkl) VENV_PYTHON -W ignore twins/overlap.py
A measure, no choice. Lead of direction 1 as in scales/RUN.md: a 4-hour bar up of 1 usual move or more (spread of the last 100 bars), wait 4 hours, hold the next 16. Same coins, hours, days."""
from follow import *
sys.path.insert(0, str(HERE.parent / "crowd/share")); import panic
C, ls, _ = lists("Kraken"); px = fast.panel("1h"); own = -positions(C, ls, hedge=None).shift(1).fillna(0); hed = -positions(C, ls).shift(1).fillna(0); ex = panic.hourly("excited", px).reindex_like(C).fillna(0)
Q = C.resample("4h").last(); r = np.log(Q.ffill()).diff(); e = (r / r.rolling(100).std().shift(1) >= 1) * 1.; lead = e.shift(1).replace(0, np.nan).ffill(limit=3).fillna(0)      # waits one 4-hour bar, holds four
lead.index = lead.index + pd.Timedelta("3h"); lead = lead.reindex(C.index).ffill(limit=3).fillna(0); S = {"follow (coin's own side)": own, "excited": ex, "lead of direction 1": lead}; day = {}
for n, p in (S | {"follow, hedged": hed}).items(): h, _, g, c, f, _, m = fast.run(p, px, 0); day[n] = (g - c - f).sum(axis=1).div(m).resample("D").sum()["2018":]
a = own["2018":].to_numpy(); out = {"gain of the days, correlation over 7 days": pd.DataFrame(day).resample("7D").sum().corr().round(2).to_dict()}
for n in ("excited", "lead of direction 1"): b = S[n]["2018":].to_numpy(); out[n] = {"coin-hours, of 100, follow in": round(100 * float((a != 0).mean()), 1), "this one in": round(100 * float((b != 0).mean()), 1), "of follow's coin-hours, also in this one, same way": round(100 * float(((a * b) > 0).sum() / (a != 0).sum()), 1), "the other way": round(100 * float(((a * b) < 0).sum() / (a != 0).sum()), 1)}
print(json.dumps(out, indent=1)); (HERE / "overlap.json").write_text(json.dumps(out, indent=1) + "\n")
