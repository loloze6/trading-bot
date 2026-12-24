"""The final run of the mix, and BESIDE it, deciding nothing, the same bets with the room SHARED. Written before any file of a reading reached this session; mix.py (THE rule, commit 0a49a39778d) is not touched, it is called.
  VENV_PYTHON size/mix_beside.py final [learning=F] [limits=F] [positions=F]     runs mix.py's own `final` with the bets named (once: it refuses if size/mix_final.json exists), then prints the shared room if limits is among them
  VENV_PYTHON size/mix_beside.py dry                                            the same path on 2021
positions=F: the bot's positions from 2022 on, in the format of fast/bot_positions_to_2021.csv.gz (day, coin, bar, held = at the previous close). Without it the shared room is not shown: it needs to know what the bot leaves free.
SHARED ROOM, the only version, no choice: the other bets keep the accepted rule among themselves, as if limits were not there. Each day limits is placed for the smaller of 67 % of the account and what they leave free of 1 x the account: the bot counts for what it
held at the previous close, learning for the most it may ask. Size of limits = that money / 0.67.
It is a description. If limits passes its reading and the mix fails its mark, both facts stand, and sharing is a NEW rule to test on its own (the study session, 2026-12-24).
Why this can't leak: positions of the close before, sizes from the days before."""
import json, subprocess, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import mix, fast
RULE = "0a49a39778d"; R = .67
def check():
    for f in ("mix.py", "mix_choices.json"): assert subprocess.run(["git", "show", f"{RULE}:./{f}"], cwd=HERE, capture_output=True, check=True).stdout == (HERE / f).read_bytes(), f"{f} is not the accepted one"
def shared(after, a, stop, pos):
    c = json.loads(mix.CH.read_text()); P = mix.past("9.5"); S = {k: pd.concat([P[k][:pd.Timestamp(a) - pd.Timedelta("1D")], d[a:stop]]) for k, d in after.items()}; O = {k: d for k, d in S.items() if k != "limits"}; X = pd.DataFrame(O).sort_index(); part = {k: c["BOT_PARTS"] if k == "bot" else 1. for k in O}; root = sum(v ** 2 for v in part.values()) ** .5
    Z = pd.DataFrame({k: c["SWING"] * part[k] / root / mix.swing(d.dropna()).reindex(X.index) for k, d in X.items()}).replace(np.inf, np.nan).fillna(0); m = (Z * pd.Series(c["MOST"])[list(X)]).sum(axis=1); Z = Z.mul((c["CAP"] / m).clip(upper=1).fillna(1), axis=0); rest = Z.mul(X.fillna(0)).sum(axis=1)
    n = pos.groupby("day").coin.nunique(); use = (pos.groupby(["day", "coin"]).held.sum().abs().groupby("day").sum() / n).reindex(X.index).fillna(c["MOST"]["bot"])      # a day without the bot's positions counts at its most
    busy = Z.bot * use + (Z.learning * c["MOST"]["learning"] if "learning" in Z else 0); room = (c["CAP"] - busy).clip(lower=0, upper=R); l = S["limits"].reindex(X.index).fillna(0); d = (rest + room / c["MOST"]["limits"] * l)[a:]
    assert np.allclose(rest, mix.mix(O, c["BOT_PARTS"], c["SWING"], c["MOST"])[0].reindex(X.index)), "the others do not follow the accepted rule"
    return {"DECIDES NOTHING": f"room shared, reserve {R:.0%}", "bets": list(S), "sharpe": fast.sh(d), "a day %": round(100 * float(np.expm1(np.log1p(d).mean())), 4), "worst fall %": round(100 * mix.fall(d), 1), "worst day %": round(100 * float(d.min()), 1), "days limits is cut, of 100": round(100 * float((room[a:] < R - 1e-9).mean())), "by year": {int(y): fast.sh(v) for y, v in d.groupby(d.index.year)}}
def positions(f): return pd.read_csv(f, parse_dates=["day"])
if __name__ == "__main__":
    check(); w = sys.argv[1]
    if w == "dry": P = mix.past("9.5"); S = {k: P[k]["2021":] for k in ("bot", "learning", "limits")}; print(json.dumps(mix.apply(S, "2021-01-01", "2021-12-31")[0], indent=1)); print(json.dumps(shared(S, "2021-01-01", "2021-12-31", positions(mix.F / "bot_positions_to_2021.csv.gz")), indent=1))
    if w == "final":
        assert not (HERE / "mix_final.json").exists(), "the final mix was already run"; f = dict(x.split("=", 1) for x in sys.argv[2:]); pos = f.pop("positions", None); subprocess.run([sys.executable, "-W", "ignore", str(HERE / "mix.py"), "final", *[f"{k}={v}" for k, v in f.items()]], check=True)
        if "limits" in f and pos: o = shared({"bot": mix.rd(mix.F / "bot_daily.csv.gz", stop="2026-08-31"), **{k: mix.rd(v, stop="2026-08-31") for k, v in f.items()}}, "2022-01-01", "2026-08-31", positions(pos)); print(json.dumps(o, indent=1)); (HERE / "mix_beside.json").write_text(json.dumps(o, indent=1) + "\n")
        else: print("shared room: not shown (", "limits did not pass" if "limits" not in f else "no positions file", ")")
