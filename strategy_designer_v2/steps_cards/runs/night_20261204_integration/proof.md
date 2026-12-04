# The proof: v8 and v13 rebuilt before and after the integration

| Version | Files | Identical, byte for byte | Differing |
|---|---|---|---|
| v8 | 8 | 6 | analysis/analysis.md, analysis/contributions.csv.gz |
| v13 | 8 | 6 | analysis/analysis.md, analysis/contributions.csv.gz |

What differs, and why:

- v8 `analysis/analysis.md`: 40 lines replaced by 46; lines not naming "no box" that differ: 33 gone, 33 new (|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|; | w1 | +0.7 (7; 0 %) | -0.1 (2; 0 %) | +0.1 (9; 0 %) | -0.0 (3; 0 %) | -0.6 (6; 0 %) | -0.5 (2; 0 %) |  |  | +0.5 (6; 0 ; | w2 | +8.6 (9; 0 %) | -0.2 (4; 0 %) | -0.3 (5; 0 %) | +0.3 (2; 0 %) | +0.5 (6; 0 %) | -0.4 (2; 0 %) |  |  |  |  |  |  |; | w3 | +8.6 (10; 0 %) | -0.1 (2; 0 %) | +0.3 (4; 0 %) | -0.1 (1; 0 %) | -0.8 (8; 0 %) | -0.5 (2; 0 %) |  |  | -0.2 (6; 0; | w4 | +2.2 (9; 0 %) | -1.2 (1; 0 %) | +2.3 (9; 0 %) | -0.9 (2; 0 %) | -2.2 (9; 0 %) | -0.1 (1; 0 %) | +8.7 (10; 0 %) | ; | w5 | +0.3 (1; 0 %) |  | +9.4 (11; 1 %) | -1.1 (3; 0 %) |  |  |  |  |  |  |  |  | +8.4 (11; 1 %) | +0.2 (15; 0 %) |)
- v8 `analysis/contributions.csv.gz`: every row outside "no box" identical: True; "no box" (67.30 points, 180253 coin-days) split into no box, unsettled 34.38, no box, warm-up 32.91, the same coin-days and money by window, book and category: True; "no box" left after: 0 rows
- v13 `analysis/analysis.md`: 40 lines replaced by 46; lines not naming "no box" that differ: 33 gone, 33 new (|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|; | w1 | +0.7 (7; 0 %) | -0.1 (2; 0 %) | +0.1 (9; 0 %) | -0.0 (3; 0 %) | -0.6 (6; 0 %) | -0.5 (2; 0 %) |  |  | +0.5 (6; 0 ; | w2 | +8.6 (9; 0 %) | -0.2 (4; 0 %) | -0.3 (5; 0 %) | +0.3 (2; 0 %) | +0.5 (6; 0 %) | -0.4 (2; 0 %) |  |  |  |  |  |  |; | w3 | +8.6 (10; 0 %) | -0.1 (2; 0 %) | +0.3 (4; 0 %) | -0.1 (1; 0 %) | -0.8 (8; 0 %) | -0.5 (2; 0 %) |  |  | -0.2 (6; 0; | w4 | +2.2 (9; 0 %) | -1.2 (1; 0 %) | +2.3 (9; 0 %) | -0.9 (2; 0 %) | -2.5 (10; 0 %) | -0.1 (1; 0 %) | +8.7 (10; 0 %) |; | w5 | +0.3 (1; 0 %) |  | +9.4 (11; 1 %) | -1.1 (3; 0 %) |  |  |  |  |  |  |  |  | +8.4 (11; 1 %) | +0.2 (17; 0 %) |)
- v13 `analysis/contributions.csv.gz`: every row outside "no box" identical: True; "no box" (67.29 points, 193715 coin-days) split into no box, unsettled 34.37, no box, warm-up 32.91, the same coin-days and money by window, book and category: True; "no box" left after: 0 rows
