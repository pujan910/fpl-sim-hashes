# Result: historical blend test (Part A), the one sealed run

Run 18 Dec 2026, 20:42:36-20:42:37 UTC, once, by the script sealed in `SEAL-lab-blend-partA.md` (this repository, 14 Dec 2026, with a timestamp proof). Published as the seal promised, whatever the result. This file is never edited; any correction is a new dated file.

## Verdict: PASS (evidence only; it promotes nothing)

| Item | Value |
| --- | --- |
| Primary: blend (w = 0.5) vs model, mean log-likelihood gain per fixture | **+0.0188** |
| One-sided 90% lower bound (10,000 resamples over whole gameweeks) | **+0.0105** |
| n | **463** fixtures, 47 gameweeks (the pre-registered n) |

## Integrity

- Script SHA-256 `ae43837eb47cfef74d9cd2fb916a7d0c0b226e92e48203582db7e97a358029fd`, byte-identical to `lab_blend_partA.py` in this repository.
- Inputs SHA-256 `a19ace864ce50b707cffb2714fc991b07b57a8151a2215cac486339b321947ed`, as named in the seal. The inputs contain no match outcomes.
- Outcomes SHA-256 `409b595804aa471fb54b3e1b7b4e6fb83eb17b5af01beafbd2144caf1eda179d`: built at run time from official FPL results (`season, fixture_id, home_goals, away_goals`, 1,520 fixtures).
- The script refuses a second run (run lock).

## Reported, not judged

| Comparison | Mean gain | 90% lower bound |
| --- | --- | --- |
| Market alone vs model | +0.0209 | +0.0045 |
| Market alone vs blend | +0.0021 | −0.0059 |
| Blend vs model, 2023-24 only (226 fixtures) | +0.0275 | +0.0136 |
| Blend vs model, 2024-25 only (237 fixtures) | +0.0104 | +0.0021 |
| Blend vs model, all 760 fixtures (odds timing not proven) | +0.0168 | +0.0109 |
| Blend vs model, 2025-26 replication (210 fixtures) | +0.0070 | −0.0014 |

Clean-sheet Brier score (lower is better): model 0.1650, market 0.1630, blend 0.1634.

## Reading

- The betting market adds information to our team model: the blend beat the model in both test seasons. The test was tilted against the blend, because the model was designed while looking at these seasons.
- Our team model adds little or nothing to the market: market alone scored slightly better than the blend (+0.002, not significant).
- The 2025-26 replication points the same way but is weaker (mean positive, lower bound just below 0).
- No promotion follows from this result. The live challenger arms (blend and market-only, from GW17) are the route to any change of champion, under the pre-registered challenger test.

Market inputs are derived from odds data credited to football-data.co.uk. No raw odds are published.

## Full output of the run (JSON)

SHA-256 of the JSON text below (from the first `{` to the last `}`, no trailing newline): `caa4809032909e5926ad64ddb401d782000025a3106d0ca813a41dc5f45ef94c`

```json
{
  "meta": {
    "script_sha256": "ae43837eb47cfef74d9cd2fb916a7d0c0b226e92e48203582db7e97a358029fd",
    "inputs_sha256": "a19ace864ce50b707cffb2714fc991b07b57a8151a2215cac486339b321947ed",
    "outcomes_sha256": "409b595804aa471fb54b3e1b7b4e6fb83eb17b5af01beafbd2144caf1eda179d",
    "w": 0.5,
    "seed": 20261214,
    "resamples": 10000,
    "started_utc": "2026-12-18T20:42:36.718423+00:00",
    "finished_utc": "2026-12-18T20:42:37.834584+00:00"
  },
  "PRIMARY_blend_vs_model": {
    "n": 463,
    "gws": 47,
    "mean": 0.018763719003638817,
    "lower90": 0.010484533344495959,
    "verdict": "PASS"
  },
  "reported_not_judged": {
    "market_vs_model": {
      "n": 463,
      "gws": 47,
      "mean": 0.02086065833733635,
      "lower90": 0.004518546628000346
    },
    "market_vs_blend": {
      "n": 463,
      "gws": 47,
      "mean": 0.0020969393336975335,
      "lower90": -0.005890879977606587
    },
    "season_2023-24_blend_vs_model": {
      "n": 226,
      "gws": 23,
      "mean": 0.027541844563112653,
      "lower90": 0.01355307694228464
    },
    "season_2024-25_blend_vs_model": {
      "n": 237,
      "gws": 24,
      "mean": 0.010393016993338871,
      "lower90": 0.002125955319989609
    },
    "brier_cs_mean": {
      "model": 0.16499026897114868,
      "market": 0.16303507701133974,
      "blend": 0.16336233409030304
    },
    "timing_not_proven_all_fixtures_blend_vs_model": {
      "n": 760,
      "gws": 76,
      "mean": 0.016848250474021796,
      "lower90": 0.01094079518783106
    },
    "replication_2025-26_blend_vs_model": {
      "n": 210,
      "gws": 21,
      "mean": 0.007021695535645534,
      "lower90": -0.0014266288159533954
    }
  }
}
```
