# Seal: historical blend test (Part A) analysis script

Written 14 Dec 2026, before the script has read any 2023-25 match outcome. This file and the script beside it are hashed and timestamped with OpenTimestamps in this repository and are never edited. The one and only run happens after this commit.

| Item | Value |
| --- | --- |
| Script | `lab_blend_partA.py` (this repository), Python standard library only |
| Script SHA-256 | `ae43837eb47cfef74d9cd2fb916a7d0c0b226e92e48203582db7e97a358029fd` (6,182 bytes) |
| Inputs table used | `lab_blend_inputs_2022-26.csv`, SHA-256 `a19ace864ce50b707cffb2714fc991b07b57a8151a2215cac486339b321947ed`, 1,490 fixtures. It contains no match outcomes. Its 2022-25 rows are identical to the earlier `lab_blend_inputs_2022-25.csv` (SHA-256 `ca53c087f4c54956db8aae0235ca22f033e2514ccc0aca9f656122c4590d421e`); 2025-26 rows were added for the reported-only replication |
| Outcomes | Built at run time from official results: `season, fixture_id, home_goals, away_goals` |
| Frozen settings | Blend weight w = 0.5 (geometric), Dixon-Coles with each fixture's ρ, primary sample = 2023-24 and 2024-25 fixtures whose odds were collected before the gameweek deadline day, **n = 463** (otherwise the run aborts with no verdict), one-sided 90% bootstrap over whole gameweeks, 10,000 resamples, seed 20261214 |
| Verdict | Pass if the mean log-likelihood gain of the blend over the model is above 0 and its lower bound is above 0; not proven if only the mean is above 0; fail otherwise. A pass is evidence only and promotes nothing |

The script refuses to run twice. Its result, including the hashes of the script, inputs and outcomes, will be published here whatever it says.
