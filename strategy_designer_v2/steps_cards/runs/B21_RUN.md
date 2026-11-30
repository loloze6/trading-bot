# B21 (2026-11-30): what do our tested ideas watch? (written before the census)

**The operator (topic 57, 2026-11-29):** "The idea categories: are we mostly focusing on one category of components
(e.g. bar variation ones) while forgetting others (e.g. volume oriented, divergence ones...). The 'category' notion
should get a business definition and be standardized, and side notions might be needed, e.g. 'watched notion' with:
close price, volume, trade books. E.g. complexity: from a simple bar variation to complex machine learning
components." Go given 2026-11-30. No model call, no backtest, no price file.

## Purpose
One question: **are the ideas we have tested so far spread over what the market shows, or do they all look at the
same thing in the same way?**

Why: the next run writes new ideas per regime. If the past ideas all read the close and bet on the same mechanism,
"nothing pays in a falling market" may say more about where we looked than about the market (topic 57, the aspect
"the idea's category").

## Method (second version, 2026-11-30)
- **The definitions** (proposed, not in force): `common/idea_category.md`, five standard questions, each with a fixed,
  complete list: the information used, the source of return, compared with what, the horizon, the method; and a
  sub-level counted apart, the signal's form. The rules of classing are written there.
- **The classing** (`topics/57_review/b21/components.csv`): every one of the bot's 146 component classes, by hand, from
  its docstring and catalogue row: its information, its reading, its direction, its source of return, its signal's
  form, its method, one line of why; its use counts (strategy configs, regime-detector configs) read from the plans.
- **The census** (`topics/57_review/b21/census.py`, no model call): the ideas with a backtest record and a step 5
  verdict, every run folder. An idea's components: its strategy's and its regime detector's, except those that compute
  the regime itself. Confirmed = step 5 "confirmed" on the idea's own record; paying = confirmed and step 6 "profitable
  enough" on it; the common record (25 coins) shown beside. Fixed before the first census and kept: the 2 % line, the
  grouping by night, "counts once in each value", the exclusive combinations.

## Expected outcomes (written before the first census; kept for the second, read with "information" for "watched notion" and "source of return" for "mechanism")
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| C1 | Concentrated: one watched notion **and** one mechanism family hold most of the ideas | over 60 % of ideas read the close alone, and continuation or reversal holds over 60 % | the search has looked at one thing; the next briefs should be asked for the absent notions and mechanisms, and the missing components built first |
| C2 | Spread: no notion beyond the close and no mechanism holds over 60 % | the shares | the category is not where the falling years fail; look at another aspect (the time scale, one coin against the market) |
| C3 | Concentrated on the notion, spread on the mechanism (or the reverse) | the shares | the search varies its reasoning over one kind of data (or the reverse): the brief should name the notion to watch |
| C4 | Whatever the spread, some notions are read by no idea because the bot has no component (other coins, the order book, funding, data from outside) | the absent list | a data question, not a search question: a topic card per notion, for the operator |

## Not in scope
- How each idea was reasoned from its brief (the operator's second aspect: the path from a thesis to an idea). It
  needs the briefs read one by one; not measured here.
- Whether a category confirms more often **because** of its category: the counts are small and the runs differ in
  their themes, coins and data use; the share confirmed is shown, not tested.

## During the run
- One run folder skipped: `paying_rerun_run` (35 ideas with a verdict and no config of their own in that run).
- The second version's outcomes were not written again before its rerun: the first version's are kept and read with
  the new words.

## Reading (second version)
(2026-11-30, about 15:30 Paris; `topics/57_review/b21/census.md`, `ideas.csv`, `components.csv`)

**Outcome: C1 and C4.** Of 1,474 tested ideas, 77.5 % use price and nothing else; 74.4 % rest on trend alone or
reversal alone (43.1 % and 31.3 %; 87.7 % hold one of the two). Every idea compares the coin with its own past.

| Question | What our ideas do | Never, or under 2 % |
|---|---|---|
| 1. Information | price 98.6 % (price only 77.5 %); volume 13.0 %; calendar 10.7 % (all through the detector) | trades and the order book, derivatives, on-chain, sentiment and news, macro and other markets: 0 |
| 2. Source of return | trend 49.5 %; reversal 41.2 %; seasonality 10.7 %; none named by the config 11.7 % | carry, value, volatility, relative value, event: 0; flow and liquidity 4 ideas (0.3 %) |
| 3. Compared with | the asset's own past 100 % | other assets at the same time: 0 |
| 4. Horizon | days 72.5 %; weeks 18.1 %; within a day 8.3 % | months: 15 ideas (1.0 %), none confirmed |
| 5. Method | one rule 33.4 %; several rules combined 65.0 % | a statistical model 1.6 % (0 paying); a learned model 0 |
| Signal's form (apart) | breakout 3.9 %; failed breakout 1.5 % | support and resistance 0.9 %; divergence 0.2 % |

- **The grid** (information by source of return): of its 80 cells, 13 hold an idea; only the price, volume and
  calendar rows are filled, and only the trend, reversal, seasonality, flow and "none named" columns.
- **The detector rule** (the regime's own components left out, the rest counted) moved 709 ideas: information 239 (the
  calendar ideas, 158), source of return 158 (seasonality), method 663 (a detector gate makes "several rules combined":
  one rule falls from about 78 % to 33 %), signal's form 7.
- **By night:** price only stays 57 to 99 % in every night; the calendar lives in night 4 (15 %), night 6 (13 %) and
  the other runs (26 %: the weekend, Monday, settlement and hourly retests); horizons beyond 29 days only in night 3
  and night 6.
- **Shown, not tested** (the runs differ in theme, coins and data use): paying on the common record, trend 57 of 730
  (7.8 %) against reversal 7 of 607 (1.2 %); seasonality 4 of 158 although 113 confirmed (72 %); "none named by the
  config" 11 of 172 (6.4 %); weeks 20 of 267 (7.5 %) against within a day 1 of 123.
- **What the bot could express today, for the absent values** (`census.md`'s last table): calendar and months and a
  statistical model, yes; carry (funding) and sentiment (Fear and Greed): components exist, whether the backtest's
  history holds their data, I do not know; trades: a large-trades component exists, the order book none, past data I do
  not know; on-chain, value, event, macro: neither component nor data; relative value and other assets: the data
  exists, but the idea's definition (one coin) and one coin per strategy rule it out; volatility as a source: no (the
  bot holds the coin, not volatility).
- **Untested:** the classing is one person's (the two-people check was not made); a component's direction is read
  from its formula, by hand, for 146 classes; a detector component's direction is not read (it names no source); the
  path from a thesis to an idea is out of scope.

**Step back: what does it show, and what one change would a practitioner make?** On standard categories the picture is
sharper than in the first version: the search has tested one corner of the map, a single coin's own price, betting
that a move goes on or comes back, held for days. Five of eight kinds of information, five of nine sources of return
and the whole cross-section were never tried, and some of them cannot be (relative value, the market) while an idea
reads one coin only. So "nothing pays in a falling market" says little about carry, flow, relative value or the
market's own state, which practitioners use most in falling markets. The one change: before the next run writes ideas
per regime, the operator chooses which empty cells of the grid it explores; a cell needing data the backtest lacks
(funding, the market, the order book) is a data question first, one topic card each. Added to `topics/NEXT_STEPS.md` (B21).

## First version, replaced (2026-11-30), and why
The first census classed each idea by a "watched notion" (the columns of a bar), a "mechanism" and a "complexity".
It found: the close alone 69.7 %; continuation or reversal only 81.9 %; no idea's strategy reading the calendar,
funding, trades, other coins or outside data; 41 of 146 components never used. **Replaced because** (the operator's
review): it was built from what the bot has (the notions were the bar's columns); one list mixed different questions
("volume" is information, "breakout" a way to build a signal, "chosen by a model" a method, beside continuation and
reversal); whole standard families had no place (comparing coins with each other, carry, value, event), so their
absence was invisible; and its rule left out every detector component, which hid 158 calendar ideas. Its figures on
price and the move-only bets hold in the second version.
