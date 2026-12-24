"""The news trial's one sign, on the 40 months it did not read, then as a rule. Days to 2021.
  STUDY_CACHE=/root/crowd_data VENV_PYTHON -W ignore runs/study_1m/fast/crowd/news_all.py fetch | test | judge        fetch: about 2 hours, resumes
Written after the trial (news.py: 8 months, 6 measures; one passed 1.5: attention of the press, whole market, next 24 h, t 1.71) and BEFORE any other month was fetched (2026-12-24).
test   the same measure, not one word changed, only on hours of the 40 other months of 2018 to 2021 (the look-back may reach into a trial month). Not a new variant. It is REAL if t is at least 2.5 beside the
       price terms, in the way written (more articles, then a rise). If the trial's effect is true, t of about 4 is expected; if it was luck, about 0. The five others are shown, and may not be picked up again.
       If it fails, the news are closed and `judge` is not run.
judge  variant 40, only if test passes: every hour, z = the attention measure over its own past 90 days' swing (not centred: 0 = the week's usual), position on EVERY coin = z cut at -2 and 2, halved, averaged
       over the last 24 hours. Both ways, so it does not live from a rising market alone. fast.judge on fast.panel("1h"), 2018 to 2021. THE BAR: t 3.3, one hour late still earns, 3 of the 4 years above 0;
       then BRIEFS rules 11 and 17 (neighbours; the coins of the time).
Expected: test between 0 and 2; it fails more likely than not.
Why this can't leak: news.py's note; z uses past hours only; an hour without files has no signal and the position stays."""
import json, sys
import numpy as np, pandas as pd
import news as N
TRIAL = list(N.MONTHS); ALL = [str(p) for p in pd.period_range("2018-01", "2021-12", freq="M")]
def attention(H): g = lambda s, n: s.rolling(n, min_periods=int(.9 * n)).sum(); wk = lambda s: g(s, 168).shift(24); return np.log((g(H.crypto, 24) / g(H["all"], 24)) / (wk(H.crypto) / wk(H["all"])))
def hours(): X = pd.concat([pd.read_csv(f, index_col=0, parse_dates=True) for f in sorted(N.CACHE.glob("*.csv"))]).sort_index(); assert X.index[-1] < pd.Timestamp("2022"); H = X.resample("h").sum(min_count=1); return H.reindex(pd.date_range(H.index[0], H.index[-1], freq="h"))
if __name__ == "__main__":
    if sys.argv[1] == "fetch": N.MONTHS[:] = [m for m in ALL if m not in TRIAL]; N.fetch()
    if sys.argv[1] == "test":
        got = {f.stem for f in N.CACHE.glob("*.csv")}; miss = [str(d)[:10] for d in pd.date_range("2018-01-01", "2021-12-31") if str(d)[:10] not in got]; print("days missing", len(miss), miss[:5]); keep = N.ols
        month = (pd.date_range("2018-01-01", "2021-12-31")).strftime("%Y-%m").isin(TRIAL)
        N.ols = lambda y, X, days: keep(np.where(month[np.clip(days, 0, len(month) - 1)], np.nan, y), X, days); N.measure(name="news_test.json")
        t = json.loads((N.Path(__file__).resolve().parent / "news_test.json").read_text())["attention, market, next 24 h"]["t in the way written"]; print("REAL" if t >= 2.5 else "NOT REAL", t)
    if sys.argv[1] == "judge":
        import crowd as K
        assert json.loads((K.HERE / "news_test.json").read_text())["attention, market, next 24 h"]["t in the way written"] >= 2.5, "the test did not pass"
        px = K.fast.panel("1h"); a = attention(hours()); z = a / a.rolling(2160, min_periods=1000).std(); p = (z.clip(-2, 2) / 2).rolling(24, min_periods=12).mean().ffill(limit=48).reindex(px["close"].index); P = pd.DataFrame({c: p for c in px["close"]}).where(px["close"].notna()); j = K.fast.judge(P, px, "crowd_news", save=False, verbose=False); print(K.line("news", j)); (K.HERE / "news_judge.json").write_text(json.dumps(j, indent=1) + "\n")
