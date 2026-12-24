"""Direction 13, second part: every idea shared in the night (182 signals of */share/signals, failed ones too), 0 to 240 minutes late, to 2021-12-31.   DELAY_CACHE=DIR VENV_PYTHON -W ignore delay/ideas.py
Written before the result (2026-12-24, 02:00 Paris). A measure: no idea is chosen, saved or turned round by it; 0 variant.
- A signal's position on a coin is `way` from `known_at` until its next row (all files are written so); it starts at the coin's first price on Binance and ends on 2021-12-31. The order is the change of position.
- Prices, gain at once, lost, t over days: exactly bot.py. Prices are Binance's one-minute; coins with no dollar pair there are left out, their share of the orders is given.
- HALF-LIFE, minutes: the first delay at which half of the gain at once is gone (straight line between the delays measured); "over 240" if never; none is given if the gain at once is under 0 or its t under 2.
- LEFT AFTER COST = gain at once - lost at 1 minute - 9.5 bps, a dollar traded.
- DOES WAITING PAY: an idea x delay (182 x 7 = 1,274 looked at, so t 4) where lost is under 0 with t -4 or beyond, in 4 of the years 2018 to 2021, and what is left at that delay is over 15 bps.
- Which ideas can an hourly bot hold? Those with t 2 or more at once that keep at least three quarters of their gain at 5 minutes and half at 60.
- For the families, the middle idea: by direction and by bar (1h, 4h, 1d in the name, else the hours it holds).
EXPECTED: returns after a move (panic, opening, limits' kind) lose half in 15 to 60 minutes; trends and breakouts lose nothing in an hour; learning's trees lose a quarter in an hour; waiting pays for none.
Known limits: no cost, no funding; the t are not corrected for 182 ideas: a gain here proves nothing, only how it fades is read. Shorts on coins without a perpetual are counted as if they could be had.
Why this can't leak: known_at is when the signal could be used; the first price used is that minute's first; no price after 2021-12-31 is used (cut below)."""
import glob, warnings; warnings.filterwarnings("ignore")
from bot import *
END = int((pd.Timestamp("2022-01-01") - F.START) / pd.Timedelta("1min")); FINAL = {"ICP", "CVX", "QNT", "MANA"}
def one(f):
    d = pd.read_csv(f, parse_dates=["known_at"]); d = d[d.known_at < "2022-01-01"]; name = f"{Path(f).parts[-4]}: {Path(f).name[:-7]}"; X = []; allo = lost = 0
    for c, g in d.groupby("coin"):
        g = g.sort_values("known_at").drop_duplicates("known_at", keep="last"); m = np.ceil((g.known_at - F.START) / pd.Timedelta("1min")).to_numpy().astype(int); p = g.way.to_numpy(float); n = np.abs(np.diff(np.r_[0, p])).sum(); allo += n; h = F.CACHE / "spot" / f"{c}.npy"
        if c in FINAL or not h.exists(): lost += n; continue
        P = np.load(h, mmap_mode="r")[:END]; ok = np.flatnonzero(np.isfinite(P))
        if not len(ok): lost += n; continue      # its dollar pair opened after 2021
        a, z = ok[0], ok[-1]
        if m[-1] < a or m[0] >= z: continue
        k = np.searchsorted(m, a, side="right"); m, p = (np.r_[a, m[k:]], np.r_[p[k - 1], p[k:]]) if k else (m, p); q = m < z; m, p = np.r_[m[q], z], np.r_[p[q], 0]      # starts at the first price, all sold at the last
        u, q = spread(m, p, P); x = orders(u, q, P); X.append(pd.DataFrame(x, columns=["m", "o", "p", "g", *D]))
    if not X: return {"idea": name, "without a dollar pair, of 100": 100}
    x = pd.concat(X); x["day"] = (F.START + pd.to_timedelta(x.m.to_numpy(), unit="min")).normalize(); r = line(x); y = {int(k): line(v) for k, v in x.groupby(x.day.dt.year)}
    g0, t0 = r["gain at once"], r["t"]; left = {0: g0, **{k: round(g0 - r["lost"][k][0], 2) for k in D}}; ds = [0, *D]; hl = None
    if g0 > 0 and (t0 or 0) >= 2:
        hl = "over 240"
        for a, b in zip(ds, ds[1:]):
            if left[b] <= g0 / 2: hl = round(a + (left[a] - g0 / 2) / (left[a] - left[b]) * (b - a), 1); break
    pay = [k for k in D if (r["lost"][k][1] or 0) <= -4 and left[k] > 15 and sum((y.get(v) or {"lost": {k: (1, 0)}})["lost"][k][0] < 0 for v in range(2018, 2022)) >= 4]
    return {"idea": name, "orders": r["orders"], "without a dollar pair, of 100": round(100 * lost / allo), "gain at once": g0, "t": t0, **{f"left {k}": left[k] for k in D}, "t lost 1": r["lost"][1][1], "t lost 60": r["lost"][60][1], "half-life, min": hl, "left after a minute and 9.5": round(left[1] - 9.5, 1), "waiting pays at": pay or None, "most t of waiting": min((r["lost"][k][1] or 0) for k in D), "years above 0": [v for v in y if y[v] and y[v]["gain at once"] > 0]}
if __name__ == "__main__":
    fs = sorted(glob.glob(str(HERE.parent / "*/share/signals/*.csv.gz")))
    with ProcessPoolExecutor(4) as ex: T = pd.DataFrame(list(ex.map(one, fs, chunksize=2)))
    (HERE / "tables").mkdir(exist_ok=True); T.sort_values("t", ascending=False).to_csv(HERE / "tables/ideas.csv", index=False); print(len(T), "ideas"); pd.set_option("display.width", 260); pd.set_option("display.max_rows", 300); T["dir"] = T.idea.str.split(":").str[0]; T["bar"] = T.idea.str.extract(r"_(1h|4h|1d)$")[0].fillna("-")
    S = T[T.t >= 2].sort_values("t", ascending=False); print("t 2 or more at once:", len(S)); print(S.drop(columns=["dir", "bar", "years above 0", "most t of waiting", "waiting pays at"]).to_string(index=False))
    print("waiting pays:", T[T["waiting pays at"].notna()].idea.tolist(), "| strongest t of waiting:", T.nsmallest(5, "most t of waiting")[["idea", "gain at once", "most t of waiting"]].values.tolist())
    keep = S[(S["left 5"] >= .75 * S["gain at once"]) & (S["left 60"] >= .5 * S["gain at once"])]; print("an hourly bot can hold:", len(keep), "of", len(S), "| over 9.5 bps after a minute:", int((S["left after a minute and 9.5"] > 0).sum()), "| both:", int((keep["left after a minute and 9.5"] > 0).sum()))
    G = S.groupby(["dir", "bar"]); print(G[["gain at once", "left 1", "left 5", "left 15", "left 60", "left 240"]].median().round(1).assign(ideas=G.size()).to_string())
