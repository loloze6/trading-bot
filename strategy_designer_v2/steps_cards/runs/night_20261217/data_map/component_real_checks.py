import sys, types
sys.path.insert(0, "/home/user/trading-bot/trading-bot"); sys.path.insert(0, "/home/user/trading-bot/trading-bot/tests")
import logging; logging.disable(logging.CRITICAL)
import component_harness as H
import strategies.strategy_components as SC
cls = SC.FundingRateComponent
FINAL = {"XLMUSD", "SOLUSD", "UNIUSD", "LINKUSD", "SHIBUSD", "DASHUSD", "FETUSD"}
data = {c: d for c, d in H.real_data(feeds=("funding_rate",)).items() if c not in FINAL}   # final coins never read
print("coins", len(data), "rows", sum(len(d) for d in data.values()))
for p in [{}, {"period": 7}, {"period": 24}]:
    print(p, H.check_real_data(cls, p, data) or "ok: a finite value on every bar once warm")
old_src = open("/tmp/claude-0/s/183965293984/scratchpad/FundingRateComponent_old.py").read()
ns = dict(vars(SC)); exec(old_src, ns)
print("defaults", H.check_defaults(ns["FundingRateComponent"], cls, {}, dict(list(data.items())[:3])) or "ok: output unchanged at the defaults")
print("new setting", H.check_new_setting(ns["FundingRateComponent"], cls, {"period": 7}, set(), dict(list(data.items())[:3])) or "ok: the setting changes the output on real data")
