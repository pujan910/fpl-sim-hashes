# PREREG addendum: the real-team entry (role `entry`)

Dated 15 Dec 2026 · Nothing in PREREG.md or earlier addenda changes.

From GW16 of 2026-27, the same model that picks the shadow team also picks for **one real FPL team**. The model picks and its owner copies the picks, with no overrides. This addendum fixes the rules for its public record before its first pick.

1. **Role.** Each GW, the binding pick for the real team is hashed in `hashes/<season>.csv` with role `entry`. The real team is a **showcase**: it is **reported, not judged**, and it is not part of any PREREG target, arm or test. It is never labelled or scored as `champion`.
2. **Every GW, no selection.** Once started at GW16, an `entry` line is published **every GW to GW38**. A GW without a line is listed as **missing**, with the reason. There is at most one `entry` line per GW. The list is append-only, and a line is refused at or after the deadline.
3. **Computed once, copied as is.** The pick is computed **once**, at the first hourly run within 11 hours of the deadline, from public FPL data only: the team's squad, bank, free transfers, chips and selling prices. It is hashed at that moment, and the owner copies exactly that file. If no legal pick has been hashed by 6 hours before the deadline, a pick made outside the hourly run may be played. That GW is listed as **missing (unhashed fallback)**, and the check in point 4 still runs against it.
4. **Checked after the deadline.** After each deadline, the real picks are read from FPL's public endpoint and compared field by field: starting XI, bench order, captain, vice-captain, chip, transfers and hits. The result, `match` or `mismatch` per field, is published with the weekly scores. **Mismatches are published, never corrected or hidden.**
5. **Reveal.** Like every listed file, the entry file is revealed after its deadline. It contains picks and predictions only: no team id, team name, league or personal name.
6. **Legality check.** Before hashing, a separate automated check tests the pick against the real state: budget at selling prices, at most 3 players per club, free transfers and hits, chip availability, a valid formation, and a Free Hit reverting the next GW. An illegal pick is not written, and that GW is handled as in point 3.
7. **Priority.** The shadow-team champion always comes first. If the entry pick would put the champion's run at risk, the entry is switched off for that GW and listed as missing.
8. **What is reported (not judged).** From GW16, each GW: the real team's GW points against the average GW points of its private mini-league, and its overall rank gained or lost, **rounded to the nearest 1,000**. The exact overall rank and total points are not published until the owner chooses to make the team public.
