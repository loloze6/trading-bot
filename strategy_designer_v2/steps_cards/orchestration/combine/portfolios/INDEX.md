# Portfolio versions (every version tried stays listed)

**History, of another generation (2026-12-01; next steps A19):** v1 to v6 hold strategies made under the old market state (`common/market_profile.md`, before the regime in force): v1 one, v2 and v2b two, v3 to v6 three of their books. Those strategies left the similarity register (`common/regime.md`, "A result of the regime in force"), so these versions are kept as history only: the final test refuses them, and their analysis or a measure again cannot read the books that left. The next version is built on one generation.

| Version | Commit | Books | In-sample | Unseen coins |
|---|---|---|---|---|
| v1 | 438b097e9d | 9 books | in-sample Sharpe 1.973 | unseen coins Sharpe 0.989 ((a) 0.986, P4 0.134); 7 of 8 books hold alone |
| v2 | 150ce85532 | 10 books | in-sample Sharpe 2.055 | unseen coins Sharpe 1.008 ((a) 0.998, P4 0.134); 8 of 9 books hold alone |
| v2b | b30c67e224 | 10 books | in-sample Sharpe 2.055 | unseen coins Sharpe 1.008 ((a) 0.998, P4 0.134); 8 of 9 books hold alone |

## Versions by rule, on the common records (common/data_use.md, steps 10 to 12)

Correction of 2026-11-27 (next steps A10, `runs/BUILD_A8_A10.md`): holding's Sharpe for v3 and v4 was listed as 1.075.
That figure moved with the order of the strategies (0.945 in the order of `portfolio.json`) and was read from the
chart files' closes, which are rounded. It is now read from the coins' data files on the version's coin-days: **1.058**,
in every order. Both versions stay ready; their own Sharpe (1.914) is unchanged. The column "Yearly at a 20 % worst
fall" is new (A11): informative, before any cost of leverage, in no rule. Each version's `measures.json` is as built;
the figures measured again are in its `measured_again.json`.

| Version | Commit | Candidates | Books | Portfolio coins: Sharpe (holding) | In sample: yearly at a 20 % worst fall (scale) | Honest: 2018-2026 at a 20 % worst fall (Sharpe) | Ready | Final test |
|---|---|---|---|---|---|---|---|---|
| v3 | 0f2ce199b1 | 129 | 11 | 1.914 (1.058) | +47.9% (x 2.12) | not judged: built before its rules were recorded, or by rules the judge does not name | ready | not made |
| v4 | 210187f965 | 131 | 11 | 1.914 (1.058) | +47.9% (x 2.12) | not judged: built before its rules were recorded, or by rules the judge does not name | ready | not made |
| v5 | 67b76b9d74 | 132 | 11 | 1.914 (1.058) | +47.9% (x 2.12) | not judged: built before its rules were recorded, or by rules the judge does not name | ready | not made |
| v6 | 67b76b9d74 | 133 | 11 | 1.914 (1.058) | +47.9% (x 2.12) | not judged: built before its rules were recorded, or by rules the judge does not name | ready | not made |
| v7 | 4b3651dc5a | 122 | 19 | 2.068 (1.058) | +60.8% (x 2.933) | not judged: built before its rules were recorded, or by rules the judge does not name | ready | not made |
| v8 | 9a7343d93d | 122 | 15 | 2.079 (1.064) | +68.2% (x 2.691) | +26.3% (1.398) | ready | final_XLM-SOL-DASH-UNI-LINK-FET-SHIB: Sharpe 1.479 (holding 0.375); the workflow's bar met; the operator decides |
| v9 | f384a5fc87 | 123 | 15 | 2.161 (1.058) | +80.1% (x 3.154) | +26.3% (1.398) | ready | not made |
| v10 | ee2dfda328 | 126 | 16 | 2.154 (1.058) | +78.7% (x 3.067) | +25.7% (1.408) | ready | not made |
| v11 | 5a1a74c9f4 | 129 | 16 | 2.154 (1.058) | +78.7% (x 3.067) | +27.0% (1.433) | ready | not made |
| v12 | 2f21d12f31 | 130 | 17 | 2.173 (1.058) | +80.4% (x 3.067) | +27.0% (1.433) | ready | not made |
| v13 | 375283bd6a | 131 | 17 | 2.173 (1.058) | +80.4% (x 3.067) | +27.0% (1.433) | ready | not made |
| v14 | 1565e20eb7 | 132 | 17 | 2.173 (1.058) | +80.4% (x 3.067) | +27.0% (1.433) | ready | not made |
| v15 | 59bc3fb7ad | 133 | 17 | 2.073 (1.064) | +66.6% (x 2.562) | +27.0% (1.433) | ready | not made |
| v16 | ca26bc3b90 | 133 | 14 | 2.006 (1.064) | +65.6% (x 2.427) | +27.0% (1.433) | ready | not made |
| v17 | e72e8e98b7 | 133 | 14 | 1.988 (1.064) | +65.5% (x 2.416) | +27.0% (1.433) | ready | not made |
| v18 | f3f0cb91a5 | 133 | 17 | 1.986 (1.064) | +57.3% (x 2.429) | +33.9% (1.526) | ready | not made |
| v19 | c2aa0eb02f | 134 | 17 | 1.986 (1.064) | +57.3% (x 2.429) | +33.9% (1.526) | ready | not made |
| v20 | 022b04ee03 | 141 | 17 | 1.986 (1.064) | +57.3% (x 2.429) | +33.9% (1.526) | ready | not made |
| v21 | bad6b5b798 | 142 | 17 | 1.986 (1.064) | +57.3% (x 2.429) | +34.7% (1.531) | ready | not made |
| v22 | 1c4644f1b2 | 144 | 17 | 1.986 (1.064) | +57.3% (x 2.429) | +43.4% (1.542) | ready | not made |
| v23 | 0aa8fbad1b | 146 | 17 | 1.986 (1.064) | +57.3% (x 2.429) | +41.4% (1.563) | ready | not made |
| v24 | 52cf91cd69 | 148 | 18 | 2.006 (1.064) | +58.5% (x 2.426) | +41.4% (1.563) | ready | not made |
| a1218_today | 4bfcedfb4b | 148 | 18 | 1.939 (1.064) | +54.8% (x 2.425) | +41.4% (1.563) | ready | final_ICP-CVX-QNT-MANA: Sharpe 0.642 (holding 0.688); the workflow's bar not met; the operator decides |
| a1218_distinct_bets | b4194f2650 | 259 | 34 | 2.408 (1.064) | +84.4% (x 9.735) | +59.6% (2.018) | ready | final_ICP-CVX-QNT-MANA: Sharpe 0.703 (holding 0.688); the workflow's bar met; the operator decides |
| a1218_distinct_bets_full | c4a44d987c | 275 | 36 | 2.432 (1.064) | +94.4% (x 10.583) | +70.5% (2.06) | ready | not made |
| v25 | a69fd41f45 | 275 | 36 | 2.432 (1.064) | +94.4% (x 10.583) | +70.5% (2.06) | ready | not made |
| v26 | 32099d625a | 288 | 37 | 2.51 (1.064) | +91.1% (x 10.003) | +67.6% (2.113) | ready | not made |
| v27 | ed27b447f8 | 290 | 37 | 2.51 (1.064) | +91.1% (x 10.003) | +67.6% (2.119) | ready | not made |
| v28 | bc59630a54 | 283 | 36 | 2.461 (1.064) | +79.4% (x 9.034) | +67.6% (2.119) | ready | not made |
