"""Topic 62 build (2026-12-04): the gap-rule risk of loading stable_bars instead of 2 x required_bars. For each proof
plan, the 25 portfolio coins and the 32 research windows: the coin-windows used before and after (data_use.md
section 3, the same count as step 4: coins.left_out with each warm-up), and on every coin-window used by both, the
holes of the coin's daily file in each load (a hole = missing days between two recorded days):
- in the old load only (before start - stable_bars): the gap rule saw it before, not now. A hole of 2 days or more
  is a 'middle' or 'large' gap (default_gap_policy on daily bars: 1 day ignored): it blocks new entries, or restarts
  the warm-up, for required_bars bars after it; this matters only if those bars reach the window's start.
- in the new load (the last stable_bars days before start): in both loads; it leaves fewer real bars than
  stable_bars before the window.
Read only (the coins' daily files' dates). Run: VENV_PYTHON gap_risk.py -> gap_risk.json"""
import datetime as dt, json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "common"))
import coins  # noqa: E402

WINDOWS = json.loads((STEPS / "04_backtest" / "windows" / "research_2016.json").read_text())
PLANS = {  # required_bars and stable_bars as the bot gives them (AdvancedStrategy, this build)
    "074-01.b1.d2": (61, 92), "077-01.b1": (475, 475), "031-01.g1.g1.g1.g3": (385, 385)}
DAY = 86400


def holes(days, lo, hi):
    """[(first missing day, missing days)] for days missing in [lo, hi)."""
    inside = [d for d in days if lo <= d < hi]
    out = []
    for a, b in zip(inside, inside[1:]):
        if (b - a).days > 1:
            out.append((str(a + dt.timedelta(days=1)), (b - a).days - 1))
    return out


res = {}
for plan, (req, stable) in PLANS.items():
    rows = {"required_bars": req, "old_load_days": 2 * req, "new_load_days": stable, "used_old": 0, "used_new": 0,
            "added": [], "removed": [], "hole_in_old_load_only": [], "hole_in_new_load": []}
    for c in coins.portfolio_group():
        days = coins.dates(c)
        for k, w in enumerate(WINDOWS, 1):
            s, e = w["test"]["start"], w["test"]["end"]
            if not coins.usable(c, s):
                continue
            o = coins.left_out(c, s, e, days=days, warmup_seconds=2 * req * DAY) is None
            n = coins.left_out(c, s, e, days=days, warmup_seconds=stable * DAY) is None
            rows["used_old"] += o
            rows["used_new"] += n
            if n and not o:
                rows["added"].append(f"{c} w{k}")
            if o and not n:
                rows["removed"].append(f"{c} w{k}")
            if o and n:
                start = dt.date.fromisoformat(s)
                new_lo = coins.warmup_start(s, stable * DAY)
                old_lo = coins.warmup_start(s, 2 * req * DAY)
                for h in holes(days, old_lo, new_lo + dt.timedelta(days=1)):
                    rows["hole_in_old_load_only"].append({"coin_window": f"{c} w{k}", "hole": h,
                                                          "days_before_start": (start - dt.date.fromisoformat(h[0])).days})
                for h in holes(days, new_lo, start + dt.timedelta(days=1)):
                    rows["hole_in_new_load"].append({"coin_window": f"{c} w{k}", "hole": h})
    res[plan] = rows
    print(plan, {k: (len(v) if isinstance(v, list) else v) for k, v in rows.items()})
(HERE / "gap_risk.json").write_text(json.dumps(res, indent=1))
