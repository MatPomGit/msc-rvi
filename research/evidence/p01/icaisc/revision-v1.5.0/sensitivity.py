"""E3-06--10: exact resampling sensitivity and paired diagnostics.

Preserve the preplanned exploratory Monte Carlo analysis separately.
No policy runs, fitting, or new scenario generation.
"""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from math import factorial, fsum
import json
from pathlib import Path

from metrics import (PAIRS, METHODS, describe, read, require, original,
                     validate_label, transition, visible, mean, close)


def allocations(n, k):
    """All nonnegative integer vectors of length k summing to n."""
    if k == 1:
        yield (n,)
    else:
        for i in range(n + 1):
            for tail in allocations(n - i, k - 1):
                yield (i,) + tail


def exact_resampling(stats):
    """Exact multinomial resampling of equally probable family identities."""
    n = len(stats)
    require(n > 0 and all(s[0] > 0 for s in stats), "Empty family denominator")
    dist = [Counter(), Counter()]
    vectors = 0
    for counts in allocations(n, n):
        vectors += 1
        weight = factorial(n)
        for k in counts:
            weight //= factorial(k)
        den = sum(k * s[0] for k, s in zip(counts, stats))
        require(den > 0, "Empty resampled denominator")
        for i in range(2):
            num = sum(k * s[i + 1] for k, s in zip(counts, stats))
            dist[i][Fraction(100 * num, den)] += weight
    total = n ** n
    require(all(sum(d.values()) == total for d in dist), "Resampling mass mismatch")
    def inverse_cdf(d, p):
        cum = 0
        for value, weight in sorted(d.items()):
            cum += weight
            if Fraction(cum, total) >= p:
                return float(value)
        raise ValueError("Invalid quantile")
    return {"families": n, "count_vectors": vectors, "ordered_draws": total,
            "valid_draws": total, "quantile_definition": "weighted inverse CDF",
            "interpretation": "exploratory family-resampling sensitivity",
            **{name: [inverse_cdf(d, Fraction(1, 40)),
                      inverse_cdf(d, Fraction(39, 40))]
               for name, d in zip(("completion_95_pp", "first_dead_end_95_pp"), dist)}}


def outcome(label):
    return "FLF" + str(label["flf"]) if label["flf"] is not None else label["category"]


def pair_details(group, rows, labels, left, right):
    ids = [c["scene_id"] for c in group]
    checks = [rows[s, left]["expanded_transitions"] -
              rows[s, right]["expanded_transitions"] for s in ids]
    table = Counter((outcome(labels[s, left]), outcome(labels[s, right])) for s in ids)
    require(len(checks) == sum(table.values()), "Paired denominator mismatch")
    return {"n": len(ids), "checks_left_minus_right": describe(checks),
            "left_less": sum(x < 0 for x in checks),
            "equal": sum(x == 0 for x in checks),
            "left_greater": sum(x > 0 for x in checks),
            "flf_transitions": [{"left": a, "right": b, "n": v}
                                for (a, b), v in sorted(table.items())]}


def first_choice_changes(scenes, rows, labels, method):
    records = []
    for base, group in sorted(scenes.items()):
        lo, hi = sorted(group, key=lambda x: x["ratio"])
        require([lo["ratio"], hi["ratio"]] == [1.05, 1.4], "Budget pair mismatch")
        a, b = rows[lo["scene_id"], method], rows[hi["scene_id"], method]
        first_a = a["route"][0] if a["route"] else None
        first_b = b["route"][0] if b["route"] else None
        low_dead = labels[lo["scene_id"], method]["flf"] == 1
        records.append({"base": base, "first_low": first_a, "first_high": first_b,
                        "same_first": first_a == first_b, "low_dead_end": low_dead,
                        "low_choice_viable_high": first_a in hi["af"],
                        "high_choice_viable": first_b in hi["af"],
                        "high_completed": b["success"]})
    dead = [r for r in records if r["low_dead_end"]]
    return {"n": len(records), "same_first": sum(r["same_first"] for r in records),
            "low_dead_end": len(dead),
            "low_choice_viable_high": sum(r["low_choice_viable_high"] for r in dead),
            "same_first_and_viable_high": sum(r["same_first"] and r["high_choice_viable"] for r in dead),
            "high_completed_among_low_dead_end": sum(r["high_completed"] for r in dead),
            "cases": records}


def compute(pop, raw, cases, prefixes, metrics):
    rows = {(r["scene_id"], r["method"]): r for r in raw}
    labels = {(r["scene_id"], r["method"]): r for r in prefixes}
    by_id = {c["scene_id"]: c for c in cases}
    require(len(cases) == len(by_id) == 192 and set(by_id) == set(pop), "Case denominator")
    require(len(raw) == len(rows) == len(prefixes) == len(labels) == 1728
            and set(rows) == set(labels) == {(sid, m) for sid in by_id for m in METHODS},
            "Policy denominator")
    for key, label in labels.items():
        validate_label(label, rows[key], by_id[key[0]])
    feasible = [c for c in cases if c["af"]]
    require(len(feasible) == 84, "Feasible denominator")
    scenes, families = defaultdict(list), defaultdict(list)
    for c in feasible:
        scenes[c["base"]].append(c)
        families[c["family"]].append(c)
    require(len(scenes) == 42 and len(families) == 8, "Nested design mismatch")
    strata = {"all": feasible, **{str(b): [c for c in feasible if c["ratio"] == b]
                                    for b in (1.05, 1.4)}}
    comparisons = {}
    for left, right in PAIRS:
        key = left + "__" + right
        stats = []
        for f, group in sorted(families.items()):
            ids = [c["scene_id"] for c in group]
            stats.append((len(ids),
                          sum(int(rows[s, left]["success"]) - int(rows[s, right]["success"])
                              for s in ids),
                          sum(int(labels[s, left]["flf"] == 1) -
                              int(labels[s, right]["flf"] == 1) for s in ids)))
        exact = exact_resampling(stats)
        mc = metrics["paired"][key]["bootstrap"]
        require(mc["replicates"] == 10000 and mc["seed"] == 20261207
                and all(s[0] > 0 for s in stats), "Bootstrap design mismatch")
        comparisons[key] = {"strata": {k: pair_details(g, rows, labels, left, right)
                                       for k, g in strata.items()},
                            "exact": exact, "monte_carlo_valid_replicates": mc["replicates"],
                            "family_counts": stats}
    features = defaultdict(list)
    for c in feasible:
        sid = c["scene_id"]
        scene = pop[sid]["scene"]
        r = labels[sid, "receding_horizon_3"]
        require(bool(r["executed"]), "Absent H3 action")
        v = scene["route"][r["executed"][0] - 1]
        reason, cost, dist = transition(scene, scene["start"], v, 0.)
        require(reason is None, "Illegal H3 action")
        areas = {p["identifier"]: p["area_m2"] for p in scene["patches"]}
        feature = {"cost_fraction": cost / scene["motion"]["max_time_s"],
                   "distance_m": dist,
                   "area_gain": fsum(areas[i] for i in sorted(visible(scene, v))) / fsum(areas.values()),
                   "dead_fraction": c["dead_fraction"]}
        features[str(c["ratio"]), "dead_end" if r["flf"] == 1 else "other"].append(feature)
    grouped_features = {}
    for b in ("1.05", "1.4"):
        grouped_features[b] = {}
        for label in ("dead_end", "other"):
            g = features[b, label]
            grouped_features[b][label] = {"n": len(g), **{
                k: describe([r[k] for r in g]) for k in
                ("cost_fraction", "distance_m", "area_gain", "dead_fraction")}}
    coverage = {}
    for method in METHODS:
        coverage[method] = {}
        for key, g in [("all", cases), ("feasible", feasible),
                       ("infeasible", [c for c in cases if not c["af"]])]:
            ids = [c["scene_id"] for c in g]
            actual = [rows[s, method]["coverage"] for s in ids]
            opt = [pop[s]["oracle"]["optimal_coverage"] for s in ids]
            gap = [max(0., b - a) for a, b in zip(actual, opt)]
            require(all(b - a >= -1e-10 for a, b in zip(actual, opt)), "Negative regret")
            require(close(mean(gap), metrics["coverage_regret"][method][key]["mean"]),
                    "Retained regret mismatch")
            coverage[method][key] = {"coverage": describe(actual), "oracle": describe(opt),
                                     "regret": describe(gap)}
    return {"comparisons": comparisons, "h3_features_by_budget": grouped_features,
            "first_choice_by_budget": {m: first_choice_changes(scenes, rows, labels, m)
                                       for m in ("gain_per_cost", "receding_horizon_2", "receding_horizon_3")},
            "coverage_vs_regret": coverage}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--population", type=Path, required=True)
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--prefix-results", type=Path, required=True)
    parser.add_argument("--metrics", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    pop = original.load_population(args.population)
    original.load_full_archive(args.archive, pop)
    report = compute(pop, read(args.archive)["rows"],
                     read(args.prefix_results / "cases.json"),
                     read(args.prefix_results / "prefixes.json"), read(args.metrics))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, sort_keys=True, indent=2, allow_nan=False) + "\n")
    print("PASS: E3-06--10 exact family resampling and paired diagnostics", flush=True)


if __name__ == "__main__":
    main()
