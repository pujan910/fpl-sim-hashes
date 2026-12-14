# PREREG clarification: shadow-team target 4 (prediction ranges)

Dated 14 Dec 2026 · Written by 03 Lab, population rule from 04 Red Team (Round 1e, R1-R3) · Build publishes it in fpl-sim-hashes with an OpenTimestamps proof **before the GW16 deadline (19 Dec 2026, 11:00 UTC)** · Public text, no secrets

PREREG.md target 4 reads: *"Predicted 10-90% ranges contain 75-85% of actual outcomes."* It does not say whose ranges. This note fixes the meaning before any outcome exists. Nothing else in PREREG.md changes.

## Which ranges count

**Player level.** The target is judged on the **champion's per-player predictions**, over every valid player-GW in PREREG.md's primary shadow-team window (GW17-GW38, or GW18-GW38 if GW16 is vetoed). GW16 is reported separately, as for the other targets.
- This gives hundreds of outcomes per gameweek, against 22 for the team, so it is the stronger test.
- The **team's** 10-90% range (`team_range` in the champion file) is **reported, not judged**. See below.

## Which player-GWs are valid

- The champion's predicted **probability of appearing** (playing at least 1 minute; in a double GW, in at least one fixture) is **0.5 or more** at the deadline. This is the champion file's `p_app` field.
- The player is in the pinned snapshot, the snapshot's "next" GW equals g (same as the primary test), and his outcome is the official `total_points`.
- Players below 0.5 are excluded in advance, because otherwise non-players (predicted and actual 0) would decide the result. The share excluded is reported.
- A missed GW follows PREREG's missed-GW rule; its player-GWs are listed as missing, not invented.

## How "contains" is counted

FPL points are whole numbers, so a predicted 10% or 90% point often lands exactly on a likely score. Counting with a closed range would overstate coverage, and an open range would understate it. So each player-GW earns **coverage credit** from the champion's full predicted points distribution (`pmf`, stored in the hashed file):

- F(y−) is the predicted probability of scoring **less than** the actual y.
- F(y) is the predicted probability of scoring **y or less**.
- **Credit** is the share of the interval [F(y−), F(y)] that lies inside [0.10, 0.90]. This is the expected value of the standard randomised PIT test, so no random numbers are needed.
- For a well-calibrated model, average credit is exactly 80%.

**Target 4 is met if mean credit over all valid player-GWs in that window is between 0.75 and 0.85 inclusive.**

## Fallbacks (only if a GW's file lacks a field)

- **No `pmf`:** for that GW, credit = 1 if p10 < y < p90; 0.5 if y equals p10 or p90 (with p10 ≠ p90); 0 otherwise. Results that include such GWs are labelled **"approximate"**.
- **No `p_app`:** that GW's target-4 result is **"not pre-registered"** and is left out of the verdict.

## Team range (reported, not judged)

The team range is simulated **without auto-substitutions**. So it is compared with the actual team total **computed the same way**: the XI, plus the bench under Bench Boost, plus the captain's extra points (×2 under Triple Captain), minus 4 per hit. We report how many GWs fell inside. The real FPL total, with auto-subs, is still the one used for targets 1-3.

## Also reported (not judged)

- Inclusive coverage (p10 ≤ y ≤ p90) and exclusive coverage (p10 < y < p90).
- The share of outcomes below p10 and above p90, as a two-sided check: ideally about 10% each.
- Coverage by position and by minutes-risk band.
- A GW-resampling bootstrap interval for mean credit.
