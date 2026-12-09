"""Falling power (runs/FALLING_POWER_RUN.md): the chance of confirmation each step 5 verdict had, by its idea's regime.

  VENV_PYTHON runs/falling_power/measure_falling_power.py        writes verdicts.csv.gz and summary.md beside this file

Reads existing records only (step 5's verdicts, their plans, ideas and size.json); no model call, no backtest.
Why this cannot leak: it reads finished verdicts after the fact; nothing here feeds a strategy or a step.
"""
import csv, gzip, math, re, statistics, sys
from collections import Counter, defaultdict
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
REPO = STEPS.parents[1]
sys.path.insert(0, str(STEPS / "common"))
sys.path.insert(0, str(STEPS / "05_verification" / "helper"))
import pinned  # noqa: E402
from make_verdict import count_of, idea_direction, CONFIRM_T  # noqa: E402  (step 5's own readings)
from lib import header_fields  # noqa: E402
import target_box  # noqa: E402

SKIP = {"planted_test", "cut_records"}
Z80 = 0.8416212335729143


def phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def answer(res):
    s = res.get("status")
    if s == "rejected":
        return "no effect"
    if s == "inconclusive" and (res.get("effect_check") or {}).get("no_effect") is True:
        return "no effect"
    return s


def regime_group(plan_text):
    m = re.search(r"^Regime:\s*(.*)$", plan_text, re.M)
    words = re.split(r"[\s(:,]+", m.group(1).strip().lower()) if m else []
    head = words[:2]
    trend = next((w for w in head if w in ("falling", "choppy", "rising")), None)
    agit = next((w for w in head if w in ("calm", "agitated")), None)
    if trend == "falling":
        return ("falling " + agit) if agit else "falling", trend
    if trend:
        return trend, trend
    return "no trend named", "none"


def min_cases(plan_text):
    m = re.search(r"fewer than (\d+)[^.;]{0,60}?case", plan_text, re.I)
    return int(m.group(1)) if m else 30


def threshold(plan_text):
    m = re.search(r"^- Confirm:(.*?)(?=^- Reject:|\Z)", plan_text, re.M | re.S)
    k = CONFIRM_T.search(m.group(1)) if m else None
    if not k:
        return 2.0, True
    v = re.search(r"(\d+(?:\.\d+)?)\s*$", k.group(0))
    return float(v.group(1)), False


def side_of(plan_text, run, idea_files):
    iid = header_fields(plan_text).get("idea", "")
    f = idea_files.get(iid)
    if f:
        s = target_box.idea_side(f.read_text(encoding="utf-8"), run, STEPS, iid)
        if s:
            return s
    m = re.search(r"^- Outcome:(.*)$", plan_text, re.M)
    if m:
        o = m.group(1).lower()
        has_l, has_s = bool(re.search(r"\blong\b", o)), bool(re.search(r"\bshort\b", o))
        if has_l != has_s:
            return "long" if has_l else "short"
    return "unknown"


def line_path(text, label):
    m = re.search(rf"^{label}:\s*`([^`]+)`", text, re.M)
    if not m:
        return None
    p = m.group(1)
    return REPO / "strategy_designer_v2" / p if p.startswith("steps_cards/") else REPO / p


def collect():
    idea_files = {}
    for p in STEPS.glob("**/ideas/*.md"):
        idea_files.setdefault(p.stem, p)
    rows = []
    for res_f in sorted((STEPS / "05_verification").glob("**/result.json")):
        rel = res_f.relative_to(STEPS / "05_verification").parts
        if rel[0] in SKIP or "verdicts" not in rel:
            continue
        run = rel[0] if rel[0] != "verdicts" else "(default)"
        plan_id = res_f.parent.name
        res = json.loads(res_f.read_text())
        a = answer(res)
        if a in (None, "mismatch"):
            continue
        vtext = (res_f.parent / "verdict.md").read_text() if (res_f.parent / "verdict.md").exists() else ""
        plan_f = line_path(vtext, "Plan") or (STEPS / "03_test_plan" / run / "plans" / f"{plan_id}.md")
        if not plan_f.exists():
            plan_f = STEPS / "03_test_plan" / "plans" / f"{plan_id}.md"
        ptext = plan_f.read_text() if plan_f.exists() else ""
        rec = line_path(vtext, "Record")
        du = "from data use 2" if rec and (rec / "data_use.json").exists() else "before"
        grp, trend = regime_group(ptext)
        T, t_default = threshold(ptext)
        direction = idea_direction(ptext) or 1
        st = (res.get("main_measure") or {}).get("statistic")
        t = st.get("value") if isinstance(st, dict) else None
        n = count_of(res.get("counts") or {}, "case")
        size = {}
        if (res_f.parent / "size.json").exists():
            size = json.loads((res_f.parent / "size.json").read_text())
        dc = res.get("direction_check") or {}
        sc = res.get("supporting_check") or {}
        why = ("direction check disagreed" if dc.get("agrees") is False else
               "supporting check failed" if sc.get("passed") is False else "t below the threshold")
        rows.append(dict(why=why if a == "inconclusive" else "",
            run=run, plan=plan_id, idea=header_fields(ptext).get("idea", ""), regime=grp, trend=trend,
            side=side_of(ptext, run if run != "(default)" else "", idea_files), data_use=du, answer=a,
            T=T, T_default=t_default, min_cases=min_cases(ptext),
            t_dir=(direction * t) if isinstance(t, (int, float)) and math.isfinite(t) else None,
            cases=n if isinstance(n, (int, float)) and n > 0 else None,
            strength=size.get("strength"), strength_t=size.get("unusual_move_t"),
            plan_found=bool(ptext)))
    return rows


def add_power(rows, d_star, s_star):
    for r in rows:
        r["d"] = r["t_dir"] / math.sqrt(r["cases"]) if r["t_dir"] is not None and r["cases"] else None
        if r["cases"]:
            ok = r["cases"] >= r["min_cases"]
            r["power"] = phi(d_star * math.sqrt(r["cases"]) - r["T"]) if ok else 0.0
            r["power_half"] = phi(d_star / 2 * math.sqrt(r["cases"]) - r["T"]) if ok else 0.0
        else:
            r["power"] = r["power_half"] = None
        r["n80"] = max(r["min_cases"], math.ceil(((r["T"] + Z80) / d_star) ** 2))
        st, stt = r["strength"], r["strength_t"]
        if isinstance(st, (int, float)) and isinstance(stt, (int, float)) and stt != 0 and st != 0:
            r["power_size"] = phi(s_star / abs(st / stt) - 2.0)
        else:
            r["power_size"] = None


def med(xs):
    xs = [x for x in xs if x is not None]
    return statistics.median(xs) if xs else None


def table(rows, key, order):
    out = ["| Group | Verdicts (distinct plans) | Median cases | Median chance | Chance < 50 % | Median chance at d*/2 "
           "| Median chance, size unit | confirmed / inconclusive / no effect / not observable |",
           "|---|---|---|---|---|---|---|---|"]
    by = defaultdict(list)
    for r in rows:
        by[key(r)].append(r)
    for g in order + sorted(set(by) - set(order)):
        rs = by.get(g)
        if not rs:
            continue
        c = Counter(r["answer"] for r in rs)
        pw = [r["power"] for r in rs if r["power"] is not None]
        low = sum(p < 0.5 for p in pw)
        f = lambda v, pct=True: "-" if v is None else (f"{100 * v:.0f} %" if pct else f"{v:.0f}")
        out.append(f"| {g} | {len(rs)} ({len({r['plan'] for r in rs})}) | {f(med(r['cases'] for r in rs), False)} "
                   f"| {f(med(pw))} | {low} of {len(pw)} ({100 * low / len(pw):.0f} %) | {f(med(r['power_half'] for r in rs))} "
                   f"| {f(med(r['power_size'] for r in rs))} | {c['confirmed']} / {c['inconclusive']} / {c['no effect']} / {c['not observable']} |"
                   if pw else f"| {g} | {len(rs)} | - | - | - | - | - | - |")
    return "\n".join(out)


def main():
    pinned.ensure()
    rows = collect()
    conf = [r for r in rows if r["answer"] == "confirmed" and r["t_dir"] is not None and r["cases"]]
    d_star = statistics.median(r["t_dir"] / math.sqrt(r["cases"]) for r in conf)
    s_star = statistics.median(r["strength"] for r in conf if isinstance(r["strength"], (int, float)))
    add_power(rows, d_star, s_star)
    usable = [r for r in rows if r["power"] is not None]
    order = ["falling calm", "falling agitated", "falling", "choppy", "rising", "no trend named"]
    tord = ["falling", "choppy", "rising", "none"]

    fields = ["run", "plan", "idea", "regime", "trend", "side", "data_use", "answer", "T", "T_default", "min_cases",
              "t_dir", "cases", "d", "power", "power_half", "n80", "strength", "strength_t", "power_size", "plan_found", "why"]
    with gzip.open(HERE / "verdicts.csv.gz", "wt", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        for r in rows:
            w.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items() if k in fields})

    def gap(rs):
        f = med(r["power"] for r in rs if r["trend"] == "falling")
        ri = med(r["power"] for r in rs if r["trend"] == "rising")
        nf = sum(r["trend"] == "falling" for r in rs); nr = sum(r["trend"] == "rising" for r in rs)
        if f is None or ri is None or nf < 10 or nr < 10:
            return None, f, ri, nf, nr
        out = 1 if (f < 0.5 and ri - f >= 0.15) else 2 if (ri - f < 0.15 and f >= 0.5) else 3
        return out, f, ri, nf, nr

    L = [f"# Falling power: the measure's outputs (`measure_falling_power.py`)\n",
         f"Verdicts read: {len(rows)} (mismatch and test sets left out); with a t and a count of cases: {len(usable)}; "
         f"plan not found: {sum(not r['plan_found'] for r in rows)}; confirm threshold not found (2 taken): "
         f"{sum(r['T_default'] for r in rows)}; side unknown: {sum(r['side'] == 'unknown' for r in rows)}.\n",
         f"Typical real effect d* (median t per sqrt(case) of {len(conf)} confirmed verdicts): {d_star:.4f}. "
         f"Cases needed for an 80 % chance at T = 2: {math.ceil(((2 + Z80) / d_star) ** 2)}; at d*/2: "
         f"{math.ceil(((2 + Z80) / (d_star / 2)) ** 2)}.",
         f"Size unit: typical strength (median of the confirmed) {s_star:.4f} of the coin's usual move.\n",
         "## By regime (all sides, both data uses)\n", table(usable, lambda r: r["regime"], order), "",
         "## By trend\n", table(usable, lambda r: r["trend"], tord), ""]
    for side in ("long", "short", "both", "unknown"):
        rs = [r for r in usable if r["side"] == side]
        if rs:
            L += [f"## Side {side}\n", table(rs, lambda r: r["regime"], order), ""]
    for du in ("before", "from data use 2"):
        rs = [r for r in usable if r["data_use"] == du]
        L += [f"## Data use: {du}\n", table(rs, lambda r: r["regime"], order), ""]
    L += ["## The comparison (falling against rising, rule of FALLING_POWER_RUN.md)\n",
          "| Slice | Falling verdicts | Rising verdicts | Falling median chance | Rising median chance | Outcome |",
          "|---|---|---|---|---|---|"]
    slices = [("all", usable)] + [(f"side {s}", [r for r in usable if r["side"] == s]) for s in ("long", "short")] + \
             [(du, [r for r in usable if r["data_use"] == du]) for du in ("before", "from data use 2")]
    for name, rs in slices:
        o, f, ri, nf, nr = gap(rs)
        L.append(f"| {name} | {nf} | {nr} | {'-' if f is None else f'{100*f:.0f} %'} | "
                 f"{'-' if ri is None else f'{100*ri:.0f} %'} | {o if o else 'too few'} |")
    fall = [r for r in usable if r["trend"] == "falling"]
    inc = [r for r in fall if r["answer"] == "inconclusive"]
    pos = [r for r in inc if r["t_dir"] is not None and r["t_dir"] > 0]
    cand_plans = {r["plan"] for r in [x for x in pos if x["power"] < 0.5]}
    cand = sorted([r for r in pos if r["power"] < 0.5], key=lambda r: -r["t_dir"])
    L += ["", f"## Falling-market inconclusive verdicts\n",
          f"Falling verdicts: {len(fall)}; inconclusive: {len(inc)}; with t pointing the idea's way: {len(pos)} "
          f"(t ≥ 1: {sum(r['t_dir'] >= 1 for r in pos)}); of these, chance < 50 %: {len(cand)} "
          f"(t ≥ 1: {sum(r['t_dir'] >= 1 for r in cand)}); distinct plans: {len(cand_plans)}. Why they are inconclusive: "
          f"{dict(Counter(r['why'] for r in cand))}.\n",
          "Added after reading (not in the plan): the median t per sqrt(case) of the confirmed verdicts, by trend: "
          + ", ".join(f"{g} {med(r['d'] for r in usable if r['answer'] == 'confirmed' and r['trend'] == g):.4f} "
                      f"({sum(r['answer'] == 'confirmed' and r['trend'] == g for r in usable)})" for g in tord) + ".\n",
          "The candidates (inconclusive, t the idea's way, chance < 50 %), sorted by t:\n",
          "| Plan | Run | Regime | Side | t (idea's way) | Cases | Chance | Cases for 80 % | Why inconclusive |", "|---|---|---|---|---|---|---|---|---|"]
    for r in cand:
        L.append(f"| {r['plan']} | {r['run']} | {r['regime']} | {r['side']} | {r['t_dir']:.2f} | {r['cases']:.0f} | "
                 f"{100 * r['power']:.0f} % | {r['n80']} | {r['why']} |")
    (HERE / "summary.md").write_text("\n".join(L) + "\n")
    print("\n".join(L[:12]))


if __name__ == "__main__":
    main()
