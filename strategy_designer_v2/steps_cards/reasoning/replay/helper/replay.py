"""replay (card: ../card.md; definition: common/replay.md, notion F): one part of the workflow run again with one
setting changed, side by side with today's run, and the portfolio it gives judged by the judge's rule.

    VENV_PYTHON reasoning/replay/helper/replay.py SPEC.json --out RESULT.json

A spec: {"part": "step5|admission|sizing|regime", "portfolio": path or null, "setting": {...}, "band_on": a key of
setting or null, "setting_kind": "length|share|threshold|none", "chosen_on": [start, end]}.

A part is one module, parts/<part>.py, with one function:
    replay(spec, settings) -> {"inputs": "built from" | "held only",
                               "check": {"today_reproduced": bool, ...},
                               "today": {"weights": {...}} (optional: the part at today's setting on the same inputs and
                                        chosen_on; the judge's base when given, else the live file),
                               "by_setting": {str(value): {"decisions": [{"strategy", "today", "replayed"}],
                                                           "is_today": true when the value is today's own (optional),
                                                           "weights": {key: w} (optional),
                                                           "coin_factors": {...}, "correlation_factor": x (optional)}}}
This file only gives the band, calls the part, and judges each setting's portfolio in the judge's frame.

Why this cannot leak: the part reads finished records; the replayed rule decides on `chosen_on`, and the judge part
starts the day after it (`judge_from`).
"""
import argparse, importlib.util, json, sys, time
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[2]
JUDGE = STEPS / "reasoning" / "judge" / "helper"
for _p in (STEPS / "common", JUDGE, HERE):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

PARTS = ("step5", "admission", "sizing", "regime")


def part_module(name):
    if name not in PARTS:
        raise SystemExit(f"replay: unknown part {name!r}; the parts: {', '.join(PARTS)}")
    path = HERE / "parts" / f"{name}.py"
    if not path.exists():
        raise SystemExit(f"replay: the part {name} is not built yet ({path})")
    spec = importlib.util.spec_from_file_location(f"replay_part_{name}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def settings_of(spec):
    """The band (change.md): the values of `band_on` judged; one value (the spec's) when its kind is none."""
    import modifiers as md
    kind, key = spec.get("setting_kind") or "none", spec.get("band_on")
    if kind == "none" or not key:
        return [None], "no band: a band of one (common/replay.md)"
    return md.band(kind, spec["setting"][key]), md.RULES[kind]


def judge_from(spec):
    """The judge part's first day: the day after `chosen_on` ends (common/replay.md)."""
    import datetime as dt
    return (dt.date.fromisoformat(str(spec["chosen_on"][1])[:10]) + dt.timedelta(days=1)).isoformat()


def same_portfolio(p, w0, short=lambda k: k):
    """True when a setting's portfolio is today's: no new factors, and no weights or the same weights (keys read by
    their short names, as the parts may give either)."""
    if "coin_factors" in p or "correlation_factor" in p:
        return False
    w = p.get("weights")
    if not w:
        return True
    a = {short(k): v for k, v in w.items() if v}
    b = {short(k): v for k, v in w0.items() if v}
    return a.keys() == b.keys() and all(abs(a[k] - b[k]) < 1e-9 for k in a)


def judge_rows(spec, by_setting, settings, today=None):
    """The judge's rows: the base, then each setting's portfolio, in the judge's frame from judge_from.
    The base is the part at today's setting on the same inputs and days (`today`, when the part gives it), else the
    live file: a setting is compared with its own part at today's setting, never with a portfolio made under other
    rules or on other days (the regime session's finding, 2026-12-10). A strategy a portfolio weights that the book
    does not hold is joined to it from its records (the judge's `add`); when it has none, nothing is judged."""
    import judge as jg
    import portfolio_book as pb
    B = pb.Book(jg.ACCOUNT, spec.get("portfolio") or pb.LIVE)
    split = judge_from(spec)
    full = {**{pb.short(k): k for k in B.rows}, **{k: k for k in B.rows}}
    norm = lambda w: {full.get(k, k): v for k, v in (w or {}).items() if v}
    w_ref = norm((today or {}).get("weights")) or dict(B.weights)
    if all(same_portfolio(by_setting[str(s)], w_ref, pb.short) and not ("weights" in by_setting[str(s)]
           and not norm(by_setting[str(s)]["weights"])) for s in settings):
        return None, None, None
    wanted = set(w_ref) | {k for s in settings for k in norm(by_setting[str(s)].get("weights"))}
    joined, missing = [], []
    for k in sorted(wanted - set(B.R.columns)):
        try:
            jg.join_candidate(B, k)
            joined.append(pb.short(k))
        except (SystemExit, KeyError) as e:
            missing.append(f"{k}: {e}")
    if missing:
        return None, {"not judged": missing}, joined
    base = {"setting": "today's setting" if today else "none (the live file)", **jg.evaluate(B, w_ref, None, pb, split),
            "weights": {pb.short(k): round(v, 4) for k, v in w_ref.items()}}
    rows = []
    for s in settings:
        p = by_setting[str(s)]
        if "coin_factors" in p or "correlation_factor" in p:
            r = {"setting": s, **part_module("sizing").evaluate(B, p, w_ref, split)}
        elif "weights" in p and not norm(p["weights"]):
            r = {"setting": s, "empty": True, "yearly_accepted_all": 0.0, "yearly_accepted_judge": 0.0, "weights": {},
                 "note": "the replayed rule holds no strategy: the portfolio earns nothing"}
        else:
            w = norm(p.get("weights")) or w_ref
            r = {"setting": s, **jg.evaluate(B, w, None, pb, split), "weights": {pb.short(k): round(v, 4) for k, v in w.items()}}
        if p.get("is_today"):
            r["is_today"] = True                     # today's own setting: it is the base, not a candidate
        else:
            r["helps"] = not jg.row_helps(r, base)
        rows.append(r)
    return [base] + rows, jg.verdict([r for r in rows if not r.get("is_today")], base), joined


def run(spec):
    t0 = time.time()
    if pd.Timestamp(spec["chosen_on"][1]) >= pd.Timestamp.today().normalize():
        return {"replay": spec, "verdict": "chosen on the judge part", "decided_by": "chosen_on reaches the last day"}
    settings, rule = settings_of(spec)
    out = part_module(spec["part"]).replay(spec, settings)
    res = {"replay": spec, "band": {"settings": settings, "rule": rule}, "judge_from": judge_from(spec),
           "inputs": out["inputs"], "check": out["check"], "by_setting": out["by_setting"]}
    changed = any(d["today"] != d["replayed"] for p in out["by_setting"].values() for d in p.get("decisions", []))
    if not changed and not any("coin_factors" in p for p in out["by_setting"].values()):
        res["verdict"], res["decided_by"] = "no change", "the replayed rule decides the same for every input"
    else:
        rows, v, joined = judge_rows(spec, out["by_setting"], settings, out.get("today"))
        if joined:
            res["joined"] = joined
        if rows is None and v:
            res["verdict"], res["decided_by"] = "not judged", v
        elif rows is None:
            n = sum(d["today"] != d["replayed"] for p in out["by_setting"].values() for d in p.get("decisions", []))
            res["verdict"] = "no change"
            res["decided_by"] = (f"the portfolio the replayed rule gives is today's at every setting "
                                 f"({n} decisions differ, none changes what is held or its weight)")
        else:
            res["judge"], (res["verdict"], res["decided_by"]) = rows, v
    res["seconds"] = round(time.time() - t0, 1)
    return res


def main():
    a = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    a.add_argument("spec")
    a.add_argument("--out", required=True)
    x = a.parse_args()
    res = run(json.loads(Path(x.spec).read_text()))
    Path(x.out).parent.mkdir(parents=True, exist_ok=True)
    Path(x.out).write_text(json.dumps(res, indent=1, default=str) + "\n")
    print(json.dumps({"verdict": res["verdict"], "decided_by": res["decided_by"], "seconds": res.get("seconds")}))


if __name__ == "__main__":
    import pinned
    pinned.ensure()
    main()
