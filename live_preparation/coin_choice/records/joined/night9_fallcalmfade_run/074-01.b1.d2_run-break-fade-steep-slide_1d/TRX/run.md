# Backtest of 074-01.b1.d2_run-break-fade-steep-slide_1d

- Plan: `../../../../../../../strategy_designer_v2/steps_cards/03_test_plan/night9_fallcalmfade_run/plans/074-01.b1.d2_run-break-fade-steep-slide_1d.md`
- Config: `config.json` (a copy of the plan's config)
- Data: TRX as TRXUSD; 1d bars; windows research_2016; joined prices (the common record: every coin asked, each window the coin is used in by common/data_use.md, section 3)
- Venue: Kraken spot prices, then Kraken futures' own; funding not modelled
- Engine: trading-bot/backtest/run_protocol.py around trading-bot's run_backtest, unchanged; warm-up loaded before each window

- TRXUSD: 18 of 32 windows run. 14 left out by the data use (common/data_use.md, section 3): w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14 (the coin's first 90 days).

| window | trades | forecast vs next return (all bars) | net return % |
|---|---|---|---|
| w15 | 2 | -0.065063 | -3.534 |
| w16 | 0 | None | 0.0 |
| w17 | 8 | -0.133825 | -5.957 |
| w18 | 4 | 0.031914 | 1.828 |
| w19 | 8 | 0.155325 | 9.243 |
| w20 | 4 | -0.072939 | -2.804 |
| w21 | 7 | 0.004782 | 0.055 |
| w22 | 0 | None | 0.0 |
| w23 | 0 | None | 0.0 |
| w24 | 0 | None | 0.0 |
| w25 | 2 | 0.021534 | 0.104 |
| w26 | 1 | -0.072786 | -1.118 |
| w27 | 0 | None | 0.0 |
| w28 | 4 | -0.03577 | -1.902 |
| w29 | 0 | None | 0.0 |
| w30 | 10 | 0.023618 | 0.471 |
| w31 | 0 | None | 0.0 |
| w32 | 0 | -0.015436 | 0.0 |

