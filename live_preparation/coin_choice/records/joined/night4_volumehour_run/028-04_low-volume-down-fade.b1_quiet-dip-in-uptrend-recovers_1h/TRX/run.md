# Backtest of 028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night4_volumehour_run/plans/028-04_low-volume-down-fade.b1_quiet-dip-in-uptrend-recovers_1h.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1h bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 158 | -0.024056 | -13.911 |
| w16 | 195 | 7.1e-05 | 14.171 |
| w17 | 111 | 0.008563 | -5.197 |
| w18 | 156 | 0.000577 | -26.408 |
| w19 | 133 | -0.005466 | -18.446 |
| w20 | 77 | -0.014876 | -9.146 |
| w21 | 31 | -0.019058 | -10.046 |
| w22 | 88 | -0.023326 | -20.005 |
| w23 | 126 | 0.014729 | 0.164 |
| w24 | 162 | 0.013054 | -34.852 |
| w25 | 122 | -0.004118 | -14.711 |
| w26 | 181 | -0.00306 | -11.321 |
| w27 | 157 | -0.007593 | 0.367 |
| w28 | 136 | -0.013624 | -21.356 |
| w29 | 172 | 0.025068 | 2.146 |
| w30 | 122 | 0.002395 | -24.303 |
| w31 | 218 | -0.011717 | -30.592 |
| w32 | 192 | -0.000583 | -22.184 |

