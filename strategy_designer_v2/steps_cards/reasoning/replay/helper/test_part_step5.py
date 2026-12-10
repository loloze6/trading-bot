"""The step5 part's rules: the windows a setting names, the record copy step 5 reads, today reproduced on one real
book, and the decisions (who leaves, who is only listed)."""
import gzip, json, sys, tempfile
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent / "parts"))
import step5 as s5  # noqa: E402

KEY = "night9_fallcalmfade_run__074-01.b1.d2_run-break-fade-steep-slide_1d"      # held in v8; folds A, B, C, D
NEW = "night11_riserun_run__092-01.e1.e1.e1_long-run-pause-continues_4h"        # held in v8; the new data use


def test_a_windows_dates_are_the_records_own():
    b = s5.book(KEY)
    d = s5.window_dates(b["plan"].read_text(), b["record"])
    assert d["w1"] == ("2022-01-01", "2022-04-30") and len(d) == 24          # its plan's first fold is A
    n = s5.book(NEW)
    d = s5.window_dates(n["plan"].read_text(), n["record"])
    assert d["w1"] == ("2016-01-01", "2016-04-30")                           # research_2016.json


def test_a_window_is_inside_when_both_its_days_are():
    d = {"w1": ("2021-09-01", "2021-12-31"), "w2": ("2022-01-01", "2022-04-30"), "w10": ("2023-09-01", "2024-01-31")}
    assert s5.inside(d, {"from": "2022-01-01", "to": "2023-12-31"}) == ["w2"]
    assert s5.inside(d, {"from": "2016-01-01", "to": "2099-01-01"}) == ["w1", "w2", "w10"]


def fake_record(root):
    r = root / "rec"
    for coin in ("AAAUSD", "BBBUSD"):
        (r / coin / "fold_A").mkdir(parents=True)
        for w in ("w1", "w2"):
            (r / coin / w).mkdir()
            (r / coin / w / "metrics.json").write_text("{}")
    (r / "config.json").write_text("{}")
    rows = ["coin,window,timestamp,close,forecast,position,value"] + [
        f"{c},{w},2022-01-0{i},1.50,0.00,0,1000" for c in ("AAAUSD", "BBBUSD") for w in ("w1", "w2") for i in (1, 2)]
    with gzip.open(r / "chart_bars.csv.gz", "wt") as f:
        f.write("\n".join(rows) + "\n")
    return r


def test_the_record_copy_holds_the_chosen_windows_only_with_the_chart_files_rows_unchanged():
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        src, wins = s5.stage(fake_record(t), t / "full" / "x")
        assert src == "the record's chart file" and wins == ["w1", "w2"]
        with gzip.open(t / "full" / "x" / "AAAUSD" / "w1" / "bars.csv.gz", "rt") as f:
            assert f.read().splitlines() == ["timestamp,close,forecast,position,value",
                                             "2022-01-01,1.50,0.00,0,1000", "2022-01-02,1.50,0.00,0,1000"]
        s5.select(t / "full" / "x", t / "sel" / "x", {"w2"})
        assert sorted(p.parent.name for p in (t / "sel" / "x").glob("*/w*/bars.csv.gz")) == ["w2", "w2"]
        assert (t / "sel" / "x" / "AAAUSD" / "fold_A").exists() and (t / "sel" / "x" / "config.json").exists()


def test_no_bars_and_no_chart_file_is_not_replayed():
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        r = fake_record(t)
        (r / "chart_bars.csv.gz").unlink()
        assert s5.stage(r, t / "full" / "x")[0] is None


def test_the_inputs_are_what_combine_read():
    kind, keys, held = s5.inputs(s5.STEPS.parents[1] / "trading-bot" / "portfolios" / "v8_24coins" / "portfolio.json")
    assert kind == "built from" and len(keys) == 122 and len(held) == 15 and set(held) <= set(keys)


def test_today_reproduced_on_one_real_book():
    with tempfile.TemporaryDirectory() as t:
        r = s5.one_book(KEY, [("all", {"from": "2016-01-01", "to": "2099-01-01"}),
                              ("2022-2023", {"from": "2022-01-01", "to": "2023-12-31"})], t)
    assert r["replayed"] and r["today_rerun"] == r["today"] == "confirmed" and r["main_difference"] < 1e-4
    assert r["by_setting"]["all"]["replayed"] == "confirmed" and len(r["by_setting"]["all"]["windows_read"]) == 24
    assert r["by_setting"]["2022-2023"]["windows_read"] == ["w1", "w2", "w3", "w4", "w5", "w6"]


def test_a_held_book_not_confirmed_leaves_and_a_book_not_held_is_only_listed(monkeypatch):
    books = [{"key": "h1", "today": "confirmed", "replayed": True, "by_setting": {"None": {"replayed": "confirmed"}}},
             {"key": "h2", "today": "confirmed", "replayed": True, "by_setting": {"None": {"replayed": "no effect"}}},
             {"key": "c1", "today": "inconclusive", "replayed": True, "by_setting": {"None": {"replayed": "confirmed"}}},
             {"key": "h3", "today": "confirmed", "replayed": False, "why": "no bars on this disk"}]
    monkeypatch.setattr(s5, "decide", lambda spec, settings: ("built from", ["h1", "h2", "h3"], books))
    monkeypatch.setattr(s5, "weights_after", lambda spec, held, leaving: {k: 0.5 for k in held if k not in leaving})
    out = s5.replay({"setting": {"from": "2022-01-01", "to": "2023-12-31"}, "chosen_on": ["2022-01-01", "2023-12-31"]}, [None])
    p = out["by_setting"]["None"]
    assert p["leaving"] == ["h2"] and p["weights"] == {"h1": 0.5, "h3": 0.5}
    assert p["not_added"]["books"] == ["c1"]
    assert out["check"]["not_replayed"] == [{"strategy": "h3", "held": True, "why": "no bars on this disk"}]


ON = ["2022-01-01", "2023-12-31"]


def test_the_settings_are_a_literal_dict_each_with_its_kind():
    import ast, re
    tree = ast.parse(Path(s5.__file__).read_text())
    node = next(n for n in tree.body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "SETTINGS")
    d = ast.literal_eval(node.value)
    assert set(d) == {"from", "to"} and all(re.search(r"its kind: (length|share|threshold|none)$", v) for v in d.values())


def test_a_setting_name_not_declared_is_refused():
    with pytest.raises(SystemExit, match="from, to"):
        s5.checked({"setting": {"from": "2022-01-01", "months": 24}, "chosen_on": ON})


def test_the_windows_read_are_inside_both_the_setting_and_chosen_on():
    assert s5.checked({"setting": {"from": "2016-01-01", "to": "2023-06-30"}, "chosen_on": ON}) == {"from": "2022-01-01", "to": "2023-06-30"}


def test_a_setting_past_chosen_on_is_refused():
    with pytest.raises(SystemExit, match="after chosen_on"):
        s5.checked({"setting": {"from": "2022-01-01", "to": "2024-12-31"}, "chosen_on": ON})


def test_a_rebuilt_record_is_read_when_the_environment_names_it(monkeypatch):
    committed = s5.book(KEY)["record"]
    with tempfile.TemporaryDirectory() as t:
        pid = KEY.split("__", 1)[1]
        monkeypatch.setenv(s5.BARS_ROOT, t)
        assert s5.book(KEY)["record"] == committed                     # nothing rebuilt: the committed record
        w = Path(t) / KEY / pid / "BTCUSD" / "w1"
        w.mkdir(parents=True)
        (w / "bars.csv.gz").write_bytes(gzip.compress(b"timestamp,close\n"))
        assert s5.book(KEY)["record"] == Path(t) / KEY / pid           # rebuilt: read in its place
        assert s5.book(NEW)["record"] != Path(t) / KEY / pid           # another book: its own
        src, _ = s5.stage(s5.book(KEY)["record"], Path(t) / "full" / pid)
        assert src == "the record's bars"
