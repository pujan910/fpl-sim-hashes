# fpl-sim-hashes

The public, timestamped record of an FPL prediction system's live test in 2026-27.

- `PREREG.md` (and dated `PREREG-addendum-*.md` files): what is tested and how it is judged, written before any results. Never edited.
- `hashes/2026-27.csv`: one line per prediction file, published **before** each FPL deadline: season, gameweek, role, SHA-256, commit time, deadline. Only `role=champion` is the shadow team. Chips: the shadow team holds Bench Boost and Triple Captain up to GW19 and the full set (Wildcard, Free Hit, Bench Boost, Triple Captain) from GW20; its fresh GW16 squad stands in for a first-half Wildcard. The ep_next benchmark team uses the same chip rules.
- `ots/`: OpenTimestamps proofs that anchor each hash in Bitcoin, so dates can't be faked.
- `reveal/`: after each deadline, the listed files byte for byte, plus the FPL data they used. Check any file with `shasum -a 256 <file>` against its line.
- `scores/`: each gameweek's results, published automatically, including misses.

Note: the `benchmark-ep_next` team uses FPL's `ep_next`, which covers only the next gameweek; its later weeks are a naive extrapolation, so the team comparison partly tests planning horizon. The player-level test does not depend on this.
