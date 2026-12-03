"""The regime-or-strategy readings by box (regime label), v9 / v10 / v11 every window and weak windows: held / late."""
import json, pandas as pd
rows = []
for v in ["v9", "v10", "v11"]:
    for on in ["all", "weak"]:
        d = json.load(open(f"ros_{v}_{on}.json"))
        for r in d["by_box"]:
            if r["element"] == "regime" and r["verdict"] in ("held", "late"):
                rows.append({"version": v, "on": on, "box": r["group"], "verdict": r["verdict"], "net": r["net"], "se": r["se"], "coin_days": r["coin_days"]})
T = pd.DataFrame(rows)
P = T.pivot_table(index=["box"], columns=["version", "on", "verdict"], values="net").round(1)
P.to_csv("ros_by_box.csv")
pd.set_option("display.width", 250)
print(P.to_string())
