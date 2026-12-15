# Spec + pre-registration: rank-aware objective (v1.1)

15 Dec 2026 · Owner: 03 Lab · Code: 01 Build (after GW16, shadow-only) · Check: 04 Red Team (approved with edits RA1-RA6, 14 Dec) · Freeze week: spec only, nothing on main.

**v1.1:** applies Red Team's RA1-RA6.
- **RA1:** fresh-seed re-scoring.
- **RA2:** a disclosure line for T1.
- **RA3:** T2 point-estimate cap.
- **RA4:** one EO rule.
- **RA5:** role renamed `experiment-rank-aware`.
- **RA6:** size of the captain-EO gap reported.

**Question.** If the optimizer chooses squads to maximise the **probability of reaching a target rank**, instead of expected points, does it serve the aim (1st in the world) better than the pure-points champion?

## 1. The objective

**Relative gain.** In GW g, the gain against the field is r_g = Σ_i (m_i − EO_i) · p_i.
- m_i is our multiplier for player i: 0 bench, 1 XI, 2 captain, 3 under Triple Captain.
- p_i is his points.
- EO_i is the field's **effective ownership**.

Rank moves with r_g. Players everyone owns cancel out; differentials don't.

**What is maximised.** Let G be the remaining relative points needed to reach the target rank, and R the season's remaining relative gain under our joint simulation. The objective is P(R ≥ G), approximated as Φ((E[R] − G) / SD[R]). So:
- when **behind**, it accepts more variance (differentials);
- when **ahead**, it covers the template.

**Field EO (one rule, RA4).**
- When the target is an **overall rank**, EO_i = overall ownership (`selected_by_percent`) from the **last snapshot before the deadline**.
- Mini-league EO (rivals' previous-GW picks) is used only if Matchday later sets a **mini-league** target.
- There is no captaincy term, because FPL doesn't publish captain shares before the deadline. This is a known limitation, and its size is reported (RA6).

**Targets G (fixed now).**
- Shadow team: overall top 10k.
- Real entry: overall top 100k, until Matchday proposes otherwise.
- Both are overall targets, so both use overall ownership.

**Search and re-scoring (RA1).**
1. Build generates **50 candidate squad and transfer plans**: the EV-optimal plan, MILP solutions with no-good cuts, plus 0-3 forced-differential variants.
2. Each plan is scored by P(R ≥ G) from the joint Monte Carlo with the **search seeds**: seed = first 8 hex digits of SHA-256("rank-aware-search|<season>|gw<g>"), read as an integer.
3. The best plan is then **re-simulated with fresh seeds**: seed = first 8 hex digits of SHA-256("rank-aware-rescore|<season>|gw<g>").
4. **Only the re-scored values** (P(R ≥ G), the r_g distribution as a `pmf`, the predicted points cost against the champion) go into the hashed file and are used for T1 and T2. The in-search values are reported only.
5. Chips and hits are planned exactly as the champion does.

**Role (RA5).** `experiment-rank-aware`. It is excluded by role from the player-level test and from the challenger test (W2 condition 2). It never feeds the shadow team or the real entry during the test.

## 2. Why the test isn't "who finishes higher"

- Expected relative gain = own expected points − field expected points, and the field term is the same for both arms. So **on average a rank-aware team must score fewer points than the champion**. Its only edge is in the *shape* of the outcome distribution.
- One season gives **one** final rank per arm (n = 1), and that proves nothing.
- So the live test checks what the objective depends on: **(a)** the distribution of relative gain is calibrated, and **(b)** the points it gives up match what the model predicted.

## 3. Pre-registered test (shadow only, from the first GW after GW16 with both files hashed)

Both the champion and `experiment-rank-aware` use the same predictions and the same pinned inputs, and are hashed in the same pre-deadline commit.

**Judged after at least 10 scored GWs, at one look only: the first month-end after the 10th GW.**

| Check | Pass |
| --- | --- |
| **T1. Relative-gain calibration.** Each GW, randomised-PIT credit (as in target 4) of the realised r_g (computed with the EO_i stored in the hashed file) against the arm's **re-scored** r_g distribution in the hashed file | Mean credit in **0.70-0.90**, and the mean PIT value in **0.35-0.65** |
| **T2. Cost honesty.** The realised weekly points cost (champion points − experiment points), both counted without auto-substitutions (XI, plus the bench under Bench Boost, plus the captain's extra points, minus 4 per hit), the definition the simulation uses, against the **re-scored** predicted cost | The one-sided 90% GW-resampling bootstrap interval of (realised − predicted) cost contains 0 or lies below it, **and** the point estimate of (realised − predicted) is **≤ 1.0 point per GW** (RA3) |

**Disclosure (RA2):** "A T1 pass shows calibration of relative gain against overall ownership only. It is not evidence of better rank." Any Matchday proposal to use this objective for the real entry must quote this line.

**Outcome.**
- **Both pass:** the objective is eligible. Using it for the **real entry** is a one-way decision: Matchday proposal (quoting the RA2 line) + Red Team check + the owner's yes. Using it for the shadow team needs a new challenger pre-registration under C3.
- **Either fails:** Graveyard v1, with the reason (for example, overall ownership is a poor stand-in for top-10k EO).

**Reported, not judged.** Every GW:
- each arm's own predicted P(top 10k), both in-search and re-scored;
- realised overall rank and relative gain;
- the number of differentials (EO < 5%) in the XI;
- **the captain-EO gap (RA6):** how often the champion and the experiment captain one of the 10 most-owned players.

At season end: both arms' final ranks, labelled n = 1.

## 4. Later (v2, when the Time Machine unfreezes)

A historical replay with lagged ownership (`selected`, lagged one GW under R4) over the pick seasons. That is the only way to get many seasons of rank outcomes. It needs its own pre-registration.
