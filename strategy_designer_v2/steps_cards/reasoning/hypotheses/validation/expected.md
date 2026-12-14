# Step 2 (hypotheses): expected outcomes (written before the run, 2026-12-13 UTC)

**Purpose.** One call of `helper/hypothesize.py` on the facts of step 1's rerun (campaign `v2test_20261213`, facts equal
to `diagnosis/fourth_20261211_run/facts.json` if step 1's test holds), budget 1 USD.

**Expected outcomes.**
1. The call costs at most 1 USD; its answer is readable (no second call).
2. **Every hypothesis written has exactly one of the four positions and a full address** (a box among the twelve, a
   behaviour, an information): by construction of the code's check; the answers set aside for an incomplete address
   are counted (expected 0 to 2).
3. **No two hypotheses share (box, position)** (code's check; duplicates set aside, counted).
4. **None outside the frame**: no statement proposes removing, re-weighting or protecting held strategies, or
   changing a rule (code's check, counted; expected 0 set aside; any set aside is listed with its words, and the
   written ones are read by hand for a false negative).
5. Counts reported, not required: hypotheses by position (at least one of each of three positions is NOT required);
   by status (`needs information` for a kind no data provides).
6. Between 6 and 12 hypotheses (the prompt's instruction; a count outside is reported, not refused).

The reading (`reading.md`) gives the counts and says which held.
