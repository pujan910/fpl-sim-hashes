# Pre-registration: news-adjusted minutes model (v1.1)

15 Dec 2026 · Owner: 03 Lab · Code: 01 Build (after GW16, shadow-only) · Check: 04 Red Team · Freeze week: spec only.

**v1.1:** the Pass row follows Red Team's C3 ruling (14 Dec). A component upgrade goes live only as a new challenger. Nothing else changed.

**Question.** Do FPL's news and status snapshots (G0) improve the minutes model's predictions over the base model? This is a component diagnostic.

## Arms (same run, same pinned inputs, hashed in the same pre-deadline commit)

- **Base:** the champion's current minutes model (LightGBM), producing P(0), P(1-59) and P(60+) per player-fixture.
- **News:** the base model's three log-odds plus a small **multinomial logistic adjustment layer** that uses only news features. The features come from the pinned bootstrap and the G0 snapshots captured before the deadline:
  1. `status` (a / d / i / s / u / n), one-hot
  2. `chance_of_playing_next_round`, in buckets: missing, 0, 25, 50, 75, 100
  3. hours since `news_added`, in buckets: none, < 24 h, 24-72 h, > 72 h
  4. whether the status changed since the snapshot about 72 h before the deadline
  5. news-text flags (case-insensitive keywords): *knock, illness, injury, suspended, loan, left the club, international, doubt*

**Build must state before the first scored GW** which of these fields the base model already uses. Those features are then dropped from the news layer, so the test measures only what's new.

**Training.**
- Walk-forward only: at deadline g, the layer is fitted on every player-fixture from GW16 to g−1 with final outcomes.
- L2 penalty fixed at C = 1.0, and no tuning.
- The **first scored GW is the first with at least 3 completed training GWs** (GW19 if capture starts with GW16).
- The base model is never refitted on news.

## Measure

- **Population:** every player-fixture in the pinned snapshot for GW g (both fixtures in a double GW). The outcome class comes from official minutes.
- **Gain per player-fixture:** log loss(base) − log loss(news), three classes. Positive means news is better.
- **GW statistic d_g:** the mean gain over that GW's player-fixtures.

## Decision (exact sign-flip on GW-level d_g, as in the challenger test)

- **Two looks:** the first month-end with at least 8 scored GWs, and after GW38.
- **Bonferroni over 2 looks:** α = 0.005 each. With 8 GWs, the smallest p is 1/256 ≈ 0.0039, so a pass is possible.

| Result | Action |
| --- | --- |
| **Pass:** mean > 0 and p < 0.005 at a look | Eligible. It goes live only through a new challenger pre-registration (`challenger-news`) and challenger test v2 (Red Team C3 ruling, 14 Dec) |
| **Not proven:** mean > 0, p ≥ 0.005 | Continue to the next look |
| **Fail:** mean ≤ 0 at the final look | Graveyard, with the reason |

**Reported, not judged:**
- The **news-affected subgroup** (status ≠ a, or news in the last 7 days), where the effect should concentrate.
- Calibration per class.
- FPL's `chance_of_playing` alone, as a third arm (base probabilities overwritten by the bucket rates learned from the same training GWs).
- Total-points squared error with the news minutes passed through the champion, to show what the change means in points.

## Leakage rules

- Every feature comes from a snapshot captured **before** the deadline, with its capture time stored.
- No post-deadline status (for example "injured" set after kickoff) can enter.
- L2 future-shuffle test on one GW.
