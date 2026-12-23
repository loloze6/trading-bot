"""panic_worst15 on the 25 coins most traded AT THE TIME, dead ones in (BRIEFS rule 17), and why the gain at a 20 % fall drops beside the bot.
  STUDY_CACHE=/root/crowd_data VENV_PYTHON -W ignore runs/study_1m/fast/crowd/then.py fetch | judge | beside
Written before the result (2026-12-24). Days to 2021. Not a new variant: the rule is minutes.py's `worst`, no number changed.
Members (the list of scales/at_the_time.py): each day the 25 most traded over the 30 days before (dollars, Binance spot, every USDT pair ever listed), listed 90 days; without the 4 final coins (never
fetched), dollars, currencies, gold, wrapped and leveraged tokens. BCH's three names are three pairs (BCC, BCHABC, BCH), as they traded. The average coin, the ranks and new positions are the members' only;
a coin that leaves the list keeps its position to the end of its 24 h; one that is removed from the exchange ends at its last price (kinder than life: said). Money is shared over the members.
GOES ON (the study session's condition) only if Sharpe after 9.5 bps and funding is at least 0.5 AND above 0 one bar (15 minutes) late. Shown: years, 15 bps, our coins against the others, long and short.
Expected: weaker than on our 25 (1.67): it buys what falls most, and the coins that never came back are here. Half of it (0.8) would not surprise.
beside  a measure: are the bot's worst days the rule's too, or is it the way fast.judge puts both at equal risk (each divided by its past 90 days' swing), which makes a rule that sleeps for weeks very
large when it wakes? Read: the days of the pair's worst fall, the rule's size over time, and the same pair with the rule's risk taken over all its past days instead of 90.
Why this can't leak: the list uses the 30 days before; closed bars only; a position earns from the next bar; nothing after 2021-12 is fetched."""
import json, os, sys, zipfile, io
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
import crowd as K, minutes as M, fetch_binance_daily as B, cross_section_wide as wide; fast = K.fast; CACHE = Path(os.environ["STUDY_CACHE"]); FINAL = {"ICP", "CVX", "QNT", "MANA"}
def raw(k, cols):
    z = zipfile.ZipFile(io.BytesIO(B.get(f"https://data.binance.vision/{k}"))); d = pd.read_csv(z.open(z.namelist()[0]), header=None); d = d[pd.to_numeric(d[0], errors="coerce").notna()].astype(float)
    x = pd.DataFrame({n: d[i].to_numpy() for i, n in cols.items()}); x["t"] = pd.to_datetime(d[0].astype("int64").to_numpy(), unit="ms"); x["coin"] = k.split("/")[4][:-4]; return x
def table(pairs, size, cols):
    with ThreadPoolExecutor(32) as ex:
        keys = [k for ks in ex.map(lambda p: B.ls(f"data/spot/monthly/klines/{p}/{size}/"), pairs) for k in ks if k.endswith(".zip") and k[-11:-4] <= "2021-12"]; d = pd.concat(ex.map(lambda k: raw(k, cols), keys))
    d["t"] = d.t.dt.floor({"1d": "D", "15m": "15min"}[size]); return d.drop_duplicates(["t", "coin"], keep="last").pivot(index="t", columns="coin").sort_index()
def daily_members():
    v = pd.read_pickle(CACHE / "then_days.pkl")["value"].asfreq("D"); old = v.notna().cumsum() > 90; return v.rolling(30, min_periods=20).mean().shift(1).where(old).rank(axis=1, ascending=False) <= 25
def worst_in(C, Mb, H=4):
    C = C.ffill(limit=24 * H); lr = np.log(C).diff(); mn = 480 * H; s = lr.rolling(720 * H, min_periods=mn).std(); N = 4 * H; m = lr.where(Mb).mean(axis=1); e = m.rolling(N).sum() / (m.rolling(720 * H, min_periods=mn).std() * N ** .5) <= -3
    k = -(np.log(C / C.shift(N)) / (s * N ** .5)).where(e, np.nan).where(C.notna() & Mb); n = k.notna().sum(axis=1); w = k.rank(axis=1); w = w.sub(w.mean(axis=1), axis=0); w = w.div(w.abs().max(axis=1).replace(0, np.nan), axis=0)
    w = w.where(n >= 4, np.nan); some = w.notna().any(axis=1); return w.where(w.notna() | ~some, 0).ffill(limit=24 * H - 1).fillna(0)      # at a new bar of panic, a coin not ranked goes to 0
if __name__ == "__main__":
    if sys.argv[1] == "fetch":
        pairs = [p.split("/")[-2] for p in B.ls("data/spot/monthly/klines/", "/")]; pairs = [p for p in pairs if p.endswith("USDT") and p.isascii() and wide.ok(p) and p[:-4] not in FINAL]
        if not (CACHE / "then_days.pkl").exists(): table(pairs, "1d", {4: "close", 7: "value"}).to_pickle(CACHE / "then_days.pkl")
        A = daily_members(); ever = [c for c in A if A[c].any()]; print(len(pairs), "pairs,", len(ever), "were ever in the 25:", " ".join(ever), flush=True); assert not FINAL & set(ever)
        q = table([c + "USDT" for c in ever], "15m", {4: "close"})["close"]; assert q.index[-1] <= pd.Timestamp("2021-12-31 23:59"); q.to_pickle(CACHE / "then_quarters.pkl"); print(q.shape)
    if sys.argv[1] == "judge":
        o = pd.read_pickle(CACHE / "quarters.pkl")["close"].reindex(columns=fast.COINS).dropna(axis=1, how="all").asfreq("15min"); assert np.allclose(worst_in(o, o.ffill(limit=96).notna()), M.worst({"close": o}, 4), atol=1e-9); print("on our coins the same positions as minutes.py")
        C = pd.read_pickle(CACHE / "then_quarters.pkl").asfreq("15min"); A = daily_members().reindex(columns=C.columns); Mb = A.reindex(C.index.normalize(), fill_value=False).set_axis(C.index).fillna(False).astype(bool) & C.ffill(limit=96).notna(); p = worst_in(C, Mb); n = Mb.sum(axis=1).replace(0, np.nan)
        cut = C.index.get_loc(pd.Timestamp("2020-03-12 23:00")); assert np.allclose(worst_in(C.iloc[:cut + 1], Mb.iloc[:cut + 1]), p.iloc[:cut + 1], atol=1e-9); out = {}; ours = set(fast.COINS); st = lambda d: {"sharpe": fast.sh(d), "t": round(float(d.mean() / d.std() * len(d) ** .5), 2)}
        for nm, late, cost in (("as decided", 0, 9.5e-4), ("15 min late", 1, 9.5e-4), ("at 15 bps", 0, 15e-4), ("at double cost", 0, 19e-4)):
            h, r, g, c, f, t, live = fast.run(p, {"close": C, "bar": "15min", "from": None}, late, cost); d = (g - c - f).sum(axis=1).div(n).fillna(0).resample("D").sum(); d = d[(h.abs().sum(axis=1).resample("D").sum() > 0).idxmax():]; out[nm] = st(d)
            if late == 0 and cost == 9.5e-4:
                d.rename("then25").to_csv(K.HERE / "daily_then25.csv.gz", float_format="%.8g"); out["by year"] = {int(y): fast.sh(v) for y, v in d.groupby(d.index.year)}; a = [x for x in C if x in ours]; b = [x for x in C if x not in ours]; per = lambda q, z: round(1e4 * float((g - c - f)[q].where(z[q]).sum().sum() / t[q].where(z[q]).sum().sum()), 1)
                out["net per dollar traded, bps"] = {"our coins": per(a, h.notna()), "the others": per(b, h.notna())}; out["share traded on ours, of 100"] = round(100 * float(t[a].sum().sum() / t.sum().sum())); W = (g - f).div(n, axis=0); out["gain before costs, % of the account"] = {"long, ours": round(100 * float(W[a].where(h[a] > 0).sum().sum()), 1), "long, others": round(100 * float(W[b].where(h[b] > 0).sum().sum()), 1), "short, ours": round(100 * float(W[a].where(h[a] < 0).sum().sum()), 1), "short, others": round(100 * float(W[b].where(h[b] < 0).sum().sum()), 1)}
        out["members a day, by year"] = {int(y): round(float(v.mean()), 1) for y, v in Mb.sum(axis=1).groupby(Mb.index.year)}; out["GOES ON"] = out["as decided"]["sharpe"] >= .5 and out["15 min late"]["sharpe"] > 0
        for k, v in out.items(): print(k, v)
        (K.HERE / "then.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
    if sys.argv[1] == "beside":
        x = pd.read_csv(K.HERE / "daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]; x = x[x.ne(0).idxmax():]; bot = pd.read_csv(fast.HERE / "bot_daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]; z = pd.concat({"bot": bot, "x": x}, axis=1).dropna()
        def fall(d): e = (1 + d).cumprod(); q = e / e.cummax() - 1; return round(100 * float(-q.min()), 1), str(e[:q.idxmin()].idxmax())[:10], str(q.idxmin())[:10]
        s90 = z.rolling(90, min_periods=60).std().shift(1).replace(0, np.nan); sall = z.expanding(60).std().shift(1); ok = s90.notna().all(axis=1)
        for nm, s in (("rule's risk over 90 days (fast.py)", s90), ("rule's risk over all its past", pd.concat({"bot": s90.bot, "x": sall.x}, axis=1))):
            u = (z / s)[ok]; pair = .75 * u.bot + .25 * u.x; k = u.bot.std() * .01 / u.bot.std(); print(nm, "| Sharpe bot", fast.sh(u.bot), "pair", fast.sh(pair), "| bot at 20 % fall", fast.distance(u.bot / 100)["a day at a 20 % fall, %"], "pair", fast.distance(pair / 100)["a day at a 20 % fall, %"], "| worst falls: bot", fall(u.bot / 100), "pair", fall(pair / 100))
            y = u[(u.index >= fall(pair / 100)[1]) & (u.index <= fall(pair / 100)[2])].sum(); print("   in the pair's worst fall: bot part", round(.75 * y.bot, 2), "rule's part", round(.25 * y.x, 2), "| the rule's 5 worst days, in its usual days:", {str(i)[:10]: round(v, 1) for i, v in u.x.nsmallest(5).items()}, "| the bot on them", {str(i)[:10]: round(u.bot[i], 1) for i in u.x.nsmallest(5).index})
        w = z.bot.nsmallest(20).index; print("the bot's 20 worst days: the rule in position", int((z.x[w] != 0).sum()), "won on", int((z.x[w] > 0).sum()), "lost on", int((z.x[w] < 0).sum()), "| in position on any day, of 100", round(100 * float((z.x != 0).mean()), 1), "| rule's average on them, bps", round(1e4 * float(z.x[w].mean()), 1))
