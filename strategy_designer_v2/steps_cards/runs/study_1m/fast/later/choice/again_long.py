"""The main line of LONG.md made again by other code (plain loops, from the engine's day files).   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore later/choice/again_long.py
Why this can't leak: finished days up to 2026-08-31 only; chooses nothing."""
import gzip, hashlib, json, os, sys; from collections import defaultdict; from pathlib import Path; import pandas as pd
os.environ["PRICE_SERIES"] = "spot"; H = Path(__file__).resolve().parent; FA = H.parents[1]; sys.path[:0] = [str(H.parent / "held"), str(FA), str(FA.parent)]; import replay_days as rd, held as HE
jr = rd.jr; L = json.loads((H / "tables/match_long.json").read_text()); T0 = json.loads((H / "tables/match.json").read_text())["table"]; W = json.loads(next(iter(rd.STEPS.glob("**/research_2016.json"))).read_text()); hd = json.load(gzip.open(rd.STEPS / "orchestration/combine/portfolios/v28/honest.held.json.gz"))["distinct_bets"]; jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])}); alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r)); C = Path("/root/choice")
F = HE.tables()[4]; F.columns = [c[:-4] for c in F]; fund = {c: F[c].dropna().to_dict() for c in F}; use = {(q, c) for m in (L["12"], L["24"]) for q, v in m.items() for b, al in v.items() for c in (b, *al)}; cell = defaultdict(float); pos = defaultdict(float); turn = defaultdict(float); cost = {}
for s in range(18, 32):
    per, old = ("22", "/root/moving") if s < 27 else ("25", "/root/more"); bar = {j["k"]: j["bar"] for j in json.loads(Path(old, "jobs.json").read_text())}; last = {}; [last.update(json.loads((C / f / "last_day.json").read_text())) for f in (per, per + "L")]
    for k, w in jr.weights(hd[str(s)], None, "erc", frozenset(range(1, s + 1)), alls).items():
        if bar[k] != "1d": continue
        n = hashlib.md5(k.encode()).hexdigest()[:12] + ".csv.gz"
        for f in (Path(old, "days", n), C / per / "days_match" / n, C / per / "days_rest" / n, C / (per + "L") / "days_long" / n):
            if not f.exists(): continue
            d = pd.read_csv(f); d = d[d.window == f"w{s + 1}"].fillna(0)
            for day, coin, ret, p, t in zip(d.day.str[:10], d.coin, d.ret, d.prev_pos, d.turn):
                c = coin.removesuffix("USD"); q = f"{day[:4]}-{(int(day[5:7]) - 1) // 3 * 3 + 1:02d}-01"
                if (q, c) not in use or day > last.get(c, "2026-08-31"): continue
                cost.setdefault(c, rd.bt.engine_cost(c)); cell[q, c] += w * (ret + t * cost[c]); pos[day, c] += w * p; turn[day, c] += w * t
for (day, c), p in pos.items():
    q = f"{day[:4]}-{(int(day[5:7]) - 1) // 3 * 3 + 1:02d}-01"; f = fund.get(c, {}).get(pd.Timestamp(day), .000237 if p > 0 else 0); pl = (T0[q] | L["table"][q])[c][1]; r = (9.5 if pl < 12 else 15 if pl < 25 else 20 if pl < 60 else 25) * {"2022": 1.6, "2023": 1.4}.get(day[:4], 1) * .82e-4; cell[q, c] -= p * f + turn[day, c] * r
for m in ("12", "24"):
    for n, a, z in (("2022-24", "2022", "2025"), ("2025-26", "2025", "2027")):
        o = al = D = 0
        for q, v in L[m].items():
            if not a <= q < z: continue
            days = min(pd.Period(q, "Q").end_time.normalize(), pd.Timestamp("2026-08-31")) - pd.Timestamp(q)
            for b, x in v.items():
                if x: o += cell[q, b]; al += sum(cell[q, y] for y in x) / len(x); D += days.days + 1
        print(m, n, f"ours {365e3 * o / D:.1f} alike {365e3 * al / D:.1f} left {365e3 * (o - al) / D:.1f}")
