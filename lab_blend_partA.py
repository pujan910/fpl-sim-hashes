#!/usr/bin/env python3
"""Lab blend Part A analysis (pre-registered, claude/lab-odds-blend-spec.md v2.2).

Run ONCE:  python lab_blend_partA.py INPUTS.csv OUTCOMES.csv OUT_DIR
  INPUTS.csv   = Build's lab_blend_inputs_2022-25.csv (sha256 ca53c087...421e)
  OUTCOMES.csv = columns: season, fixture_id, home_goals, away_goals
Frozen: w = 0.5 (geometric blend), Dixon-Coles with the row's rho,
primary sample = 2023-24 + 2024-25 rows with timing_ok, expected n = 463,
one-sided 90% bootstrap over whole GWs, 10,000 resamples, seed 20261214.
Standard library only.
"""
import csv, json, math, os, random, sys, hashlib, datetime

W = 0.5
SEED = 20261214
B = 10_000
EXPECTED_N = 463
PRIMARY = ("2023-24", "2024-25")
REPLICATION = ("2025-26",)

def truthy(v): return str(v).strip().lower() in ("1", "true", "t", "yes")

def pois(k, lam): return math.exp(-lam) * lam**k / math.factorial(k)

def tau(x, y, l, m, rho):
    if x == 0 and y == 0: return 1 - l*m*rho
    if x == 0 and y == 1: return 1 + l*rho
    if x == 1 and y == 0: return 1 + m*rho
    if x == 1 and y == 1: return 1 - rho
    return 1.0

def dc_p(x, y, l, m, rho): return tau(x, y, l, m, rho) * pois(x, l) * pois(y, m)

def loglik(x, y, l, m, rho): return math.log(dc_p(x, y, l, m, rho))

def cs_probs(l, m, rho, kmax=12):
    """P(home keeps CS) = P(away goals = 0); P(away keeps CS) = P(home goals = 0)."""
    ph = sum(dc_p(x, 0, l, m, rho) for x in range(kmax))
    pa = sum(dc_p(0, y, l, m, rho) for y in range(kmax))
    return ph, pa

def arms(r):
    lm = (float(r["lam_h_model"]), float(r["lam_a_model"]))
    lk = (float(r["lam_h_mkt"]), float(r["lam_a_mkt"]))
    lb = (lm[0]**W * lk[0]**(1-W), lm[1]**W * lk[1]**(1-W))
    return {"model": lm, "market": lk, "blend": lb}

def bootstrap_lower(rows, key, q=0.10):
    """rows: list of (cluster, value). Resample clusters; pooled mean; lower q-quantile."""
    clusters = {}
    for c, v in rows: clusters.setdefault(c, []).append(v)
    ids = sorted(clusters)
    rng = random.Random(f"{SEED}-{key}")
    stats = []
    for _ in range(B):
        tot = n = 0
        for _ in ids:
            vals = clusters[ids[rng.randrange(len(ids))]]
            tot += sum(vals); n += len(vals)
        stats.append(tot / n)
    stats.sort()
    return stats[int(math.floor(q * B))]

def summarise(sample, a, b, key):
    """Mean and 90% one-sided lower bound of loglik(a) - loglik(b)."""
    d = [((r["season"], int(r["gw"])), r["ll"][a] - r["ll"][b]) for r in sample]
    if not d: return {"n": 0}
    mean = sum(v for _, v in d) / len(d)
    return {"n": len(d), "gws": len({c for c, _ in d}), "mean": mean,
            "lower90": bootstrap_lower(d, key)}

def verdict(s):
    if s["mean"] <= 0: return "FAIL"
    return "PASS" if s["lower90"] > 0 else "NOT PROVEN"

def main(inp, outc, outdir):
    os.makedirs(outdir, exist_ok=True)
    lock = os.path.join(outdir, "RUN_LOCK")
    if os.path.exists(lock):
        sys.exit("Refusing: this analysis has already been run once (RUN_LOCK exists).")
    with open(lock, "w") as f:
        f.write(datetime.datetime.now(datetime.timezone.utc).isoformat() + "\n")

    def sha(p):
        with open(p, "rb") as fh: return hashlib.sha256(fh.read()).hexdigest()
    def dump(obj):
        with open(os.path.join(outdir, "result.json"), "w") as fh: json.dump(obj, fh, indent=2)
    me = os.path.abspath(__file__)
    meta = {"script_sha256": sha(me), "inputs_sha256": sha(inp), "outcomes_sha256": sha(outc),
            "w": W, "seed": SEED, "resamples": B, "started_utc": datetime.datetime.now(datetime.timezone.utc).isoformat()}

    with open(outc, newline="") as f:
        goals = {(r["season"], str(r["fixture_id"])): (int(r["home_goals"]), int(r["away_goals"]))
                 for r in csv.DictReader(f)}

    rows = []
    with open(inp, newline="") as f:
        for r in csv.DictReader(f):
            if any(k.lower() in ("home_goals", "away_goals", "fthg", "ftag") for k in r):
                sys.exit("Inputs table contains outcome columns; aborting.")
            if not r.get("lam_h_mkt") or not r.get("lam_h_model"): continue
            key = (r["season"], str(r["fixture_id"]))
            if key not in goals: continue          # postponed/unplayed: no outcome
            x, y = goals[key]; rho = float(r["rho"])
            a = arms(r)
            r["ll"] = {k: loglik(x, y, l, m, rho) for k, (l, m) in a.items()}
            r["brier"] = {}
            for k, (l, m) in a.items():
                ph, pa = cs_probs(l, m, rho)
                r["brier"][k] = ((ph - (y == 0))**2 + (pa - (x == 0))**2) / 2
            r["timing_ok_b"] = truthy(r["timing_ok"])
            rows.append(r)

    prim = [r for r in rows if r["season"] in PRIMARY and r["timing_ok_b"]]
    if len(prim) != EXPECTED_N:
        meta["abort"] = f"primary n = {len(prim)}, pre-registered n = {EXPECTED_N}"
        dump(meta)
        sys.exit(meta["abort"] + " -> aborted; no verdict. Report to Head.")

    res = {"meta": meta}
    p = summarise(prim, "blend", "model", "primary")
    res["PRIMARY_blend_vs_model"] = {**p, "verdict": verdict(p)}
    rep = {}
    rep["market_vs_model"] = summarise(prim, "market", "model", "mkt_model")
    rep["market_vs_blend"] = summarise(prim, "market", "blend", "mkt_blend")
    for s in PRIMARY:
        rep[f"season_{s}_blend_vs_model"] = summarise([r for r in prim if r["season"] == s], "blend", "model", s)
    rep["brier_cs_mean"] = {k: sum(r["brier"][k] for r in prim) / len(prim) for k in ("model", "market", "blend")}
    allfx = [r for r in rows if r["season"] in PRIMARY]
    rep["timing_not_proven_all_fixtures_blend_vs_model"] = summarise(allfx, "blend", "model", "all")
    repl = [r for r in rows if r["season"] in REPLICATION and r["timing_ok_b"]]
    rep["replication_2025-26_blend_vs_model"] = summarise(repl, "blend", "model", "repl") if repl else "not available in inputs"
    res["reported_not_judged"] = rep
    res["meta"]["finished_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    dump(res)
    print(json.dumps(res["PRIMARY_blend_vs_model"], indent=2))

if __name__ == "__main__":
    if len(sys.argv) != 4: sys.exit(__doc__)
    main(*sys.argv[1:])
