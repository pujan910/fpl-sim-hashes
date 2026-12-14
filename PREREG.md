# Pre-registration: FPL-Sim live test, 2026-27

Written 14 Dec 2026, before any of the results below existed. This file is hashed and timestamped with OpenTimestamps in this repository. It is never edited; any change is a new, dated file.

## What is being tested

A Fantasy Premier League prediction and decision system ("the model") makes its own predictions and picks its own team every gameweek from GW16, with no human input. Before each deadline, the SHA-256 hash of every prediction file is published in `hashes/2026-27.csv` with a role label. The files themselves are revealed after the deadline, so anyone can check that nothing was changed afterwards.

## Arms (all built from the same pinned FPL snapshot)

| Role | What it is | From |
| --- | --- | --- |
| `champion` | The model's predictions. They feed the shadow team. **Only this role counts as the shadow team.** | GW16 |
| `challenger-blend` | Team strength = 50/50 log-blend of model and betting market (w = 0.5) | GW17 |
| `challenger-market-only` | Team strength from betting odds alone | GW17 |
| `benchmark-ep_next` | FPL's own published expected points (`ep_next`) from the same snapshot, fed through the same optimizer, horizon, seed and chip rules | GW17 |

There is exactly one `champion` line per gameweek. The list is append-only.

## Primary test: player-level accuracy against FPL's own `ep_next`

- **Population:** every player in the pinned snapshot, including players who don't play (actual = 0).
- **Measure:** squared-error gain per player-GW = (actual − ep_next)² − (actual − ours)². Positive means we were closer.
- **Statistic:** mean gain over all valid player-GWs, GW16-GW38.
- **Interval:** one-sided bootstrap resampling whole gameweeks (10,000 resamples).
- **Looks:** exactly two. After GW29: early pass only if the 99% lower bound is above 0. After GW38: **pass** if the 95% lower bound is above 0; **not proven** if the mean is above 0 but the bound isn't; **fail** if the mean is 0 or below.
- **Second measure (reported, not decisive):** mean per-GW Spearman rank correlation, ours minus ep_next.
- **Also reported:** a skill score; the same test against the market-only arm; a breakdown by FPL scoring component, by position and by minutes risk.

## Shadow team targets (primary window GW17-GW38)

The shadow team started GW16 from a fresh £100m squad, which is a free Wildcard that real managers didn't get. So GW16 is reported separately.

1. Total points above the `benchmark-ep_next` team.
2. Total points above the top-10k average.
3. Captain points above the most-captained player's, as a paired comparison over the window.
4. Predicted 10-90% ranges contain 75-85% of actual outcomes.

## Rules fixed in advance

- **Missed gameweek:** scored as FPL would score it (last XI, no transfers). It is never dropped.
- **Unanchored:** a gameweek whose hash has no Bitcoin attestation 48 hours after the deadline is labelled "unanchored" in all results.
- **Veto:** if the internal quality check vetoes GW16, the shadow team starts at GW17 and its primary window becomes GW18-GW38.
- **Odds blend weight:** frozen at **w = 0.5** on 14 Dec 2026 (line `blend-w` in the hashes list). Fits considered: 0.049 (full 2022-23, dominated by an early-season model with no history), 0.567 (2022-23 GW20+, mature model), 0.5 (the fallback registered before either fit was seen).
- **No challenger replaces the champion** without passing a separate test that is pre-registered before GW17.
- **Every result is published, including misses.**
