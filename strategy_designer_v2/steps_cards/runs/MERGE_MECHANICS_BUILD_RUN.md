# Merge mechanics (2026-12-04): rule A built in night_merge (rule 8); approved branches merged by the conductor

Branch `merge-mechanics-rule-a-approved` (from the working branch `ccr-6624e33e-aakrpv` at `7f105b2602e`). The
operator's go (2026-12-04, "go for 1 and 3"). Nothing merged into the working branch; no PR; the running campaign's
folder (`loop20261203_campaign`) not touched. Scripts and outputs: `merge_mechanics_build/`.

## Purpose and expected outcomes (written before the proofs)
1. **Rule A** (`night_merge`, an existing class both sides changed differently): the two real cases, replayed from
   their commits, merge by rule with the class the hand resolution kept (FallCloseLocation: r03's, already merged;
   LowerWick: r01's, the branch's); a case whose values differ stops. Every other real merge of the two nights,
   replayed with the new code, gives the files its merge commit has.
2. **Approved branches** (`research_loop`'s conductor): an `approve` line in the journal; `tick` prints its merge after
   the finished runs, in approval order; recorded as a run's merge; a failed one stops the campaign; never counted in
   the stop rule's streak. The dry campaign's expected journal unchanged (it has no approval).
3. Both test suites pass on the pinned venv.

RESULTS_PLACEHOLDER
