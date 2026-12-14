# Pre-registration addendum, 14 Dec 2026

Written 14 Dec 2026, before the GW17 deadline and before any GW16 or later result existed. It adds to `PREREG.md` and changes nothing in it. Like `PREREG.md`, this file is hashed, timestamped with OpenTimestamps and never edited; any later change is a new, dated file.

## A. Challenger vs champion test (the only way a challenger can replace the champion)

- **Arms.** Champion: model-only, from GW16. Challengers from GW17: `challenger-blend` (w = 0.5) and `challenger-market-only` (w = 0). All arms use the same player layer and the same pinned FPL snapshot and odds, and are hashed in the same public commit before each deadline. An arm hashed after the deadline, or missing, is excluded from every comparison for that GW, and the exclusion is listed. There are exactly 2 challengers; adding one needs a new pre-registration.
- **Measure.** All players, non-players scored 0, official `total_points`. Gain per player-GW = (actual − champion)² − (actual − challenger)²; positive means the challenger was closer. GW-level gain d_g = the mean gain over all valid players in GW g. Decision statistic T = the mean of d_g over the n paired GWs since the current champion took office; each GW counts equally.
- **Decision test: exact one-sided sign-flip.** Under the null hypothesis that the challenger is no better, each d_g is equally likely to be positive or negative. The p-value is the share of sign assignments (±d_g for every GW) whose T is at least the observed T, counting the observed one. For n ≤ 20 all 2ⁿ assignments are enumerated; for n > 20, 100,000 random assignments with seed 20261214 plus the look number, and p = (1 + count) / (1 + 100,000).
- **Promotion requires** T > 0 **and** p < 0.001 **and** n ≥ 10. With n = 10 the smallest possible p is 1/1,024, so promotion is impossible before 10 paired GWs and then needs every one of them to favour the challenger.
- **Looks.** Exactly 5, fixed now: using every GW whose data FPL has marked final by the last day of January, February, March, April and May 2027. Familywise error 1% over 2 challengers × 5 looks = 10 tests, so α = 0.001 per test. A look with fewer than 10 paired GWs is skipped but still counts toward the 5. α never loosens.
- **Decision.** If a challenger qualifies it is promoted (if both qualify, the higher T wins) through a hashed `champion.json` that cites the SHA-256 of that look's published result file; it takes effect at the next deadline, and the old champion becomes a challenger. Paired data then restarts and the 10-GW minimum applies again. Otherwise nothing changes.
- **Reported every look, not deciding:** T, the p-value, the number of positive and negative GWs, the gameweek-resampling bootstrap mean and its one-sided 99.9% lower bound (100,000 resamples), the Spearman difference, the skill score, the component breakdown (section E), and splits by position and by minutes-risk band (predicted P(60+ min) ≥ 0.8, 0.3-0.8, below 0.3). The market-only vs champion line is published every month whatever the decision. Every look's result file is published with its hash, including "no change".
- **Historical evidence does not promote.** A pass in the historical blend test (2023-25) is evidence only.

## B. Player-level test: added report (does not change its verdict)

The player-level test in `PREREG.md` also reports an exact one-sided sign-flip p-value on its GW-level mean gains over `ep_next`, computed exactly as in section A. Its pass, not-proven and fail rules are unchanged.

## C. Odds fallback

If a fixture has no market odds by 3 hours before the deadline, the challengers use the model's team strength for that fixture, and the file records `odds_source = fallback-model` for it. All player-GWs count as hashed, including those in fallback fixtures. The share of fallback fixtures is reported per GW. If more than 25% of fixtures in a reporting window fell back, the market comparison for that window is labelled **"diluted"**.

## D. The `ep_next` benchmark team is treated the same as ours

- It uses FPL's `ep_next` from the same pinned snapshot, through the same optimizer, horizon, random seed and chip rules, and starts at GW17 from its own fresh £100m squad.
- FPL publishes `ep_next` for the next gameweek only, so the benchmark's later weeks are a naive extrapolation: `ep_next` × (the team's fixtures that week ÷ its fixtures next week), and 0 if the team blanks next week. The team comparison therefore partly tests our planning horizon, not only our predictions; the player-level test is unaffected.
- A missed gameweek for either team (ours or the benchmark) is scored as FPL would score it: the last XI, no transfers, no chip. It is never dropped.
- From GW17 a private backup pick is committed 12 hours before each deadline; if no champion line is public 1 hour before the deadline, the backup is published with its exact bytes and hash.

## E. Component table for all breakdowns (signed by Lab and Build, 14 Dec 2026)

Actual component points come from FPL's official per-player breakdown (`event/{gw}/live`, `explain`) and must add up to the official `total_points` for every player; an unknown item stops the scoring rather than being dropped. Predicted components add up to the prediction.

| # | Component | FPL breakdown item(s) | Modelled |
| --- | --- | --- | --- |
| 1 | Minutes (appearance) | `minutes` | Yes |
| 2 | Goals | `goals_scored` | Yes |
| 3 | Assists | `assists` | Yes |
| 4 | Clean sheets | `clean_sheets` | Yes |
| 5 | Goals conceded | `goals_conceded` | Yes |
| 6 | Saves | `saves` | Yes |
| 7 | Bonus | `bonus` | Yes |
| 8 | Defensive contributions | `defensive_contribution` | Yes |
| 9 | Cards and own goals | `yellow_cards`, `red_cards`, `own_goals` | Yes |
| 10 | Penalties saved | `penalties_saved` | No (predicted 0) |
| 11 | Penalties missed | `penalties_missed` | No (predicted 0) |

**Naive baseline** (reported for every component): each player's average actual points in that component over his last 5 matches before the deadline, 0 if he has none.

## F. Reveal

After each deadline, every file listed in `hashes/2026-27.csv` for that gameweek is copied byte for byte into `reveal/`, together with the pinned FPL `bootstrap-static` and `fixtures` data it used, so anyone can check them against their hash lines. Betting-odds files are never revealed; only their SHA-256 appears inside the prediction files. A file whose hash line was not public before the deadline is never listed and never revealed.
