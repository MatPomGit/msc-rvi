"""Paired descriptive metrics from validated archived trajectories (T03-T09)."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import json
from math import fsum
from pathlib import Path
from random import Random

from analyze import original, require, close, transition, visible, METHODS

POSITIVE = {"greedy_coverage", "greedy_distance", "fixed_weight",
            "fuzzy_budget", "feasible_greedy", "gain_per_cost"}
INSTRUMENTED = ("feasible_greedy", "gain_per_cost", "receding_horizon_2",
                "receding_horizon_3")
PAIRS = (("gain_per_cost", "receding_horizon_3"),
         ("receding_horizon_2", "receding_horizon_3"))


def read(path):
    return json.loads(path.read_text())


def mean(xs):
    return fsum(xs) / len(xs) if xs else None


def quantile(xs, p):
    s = sorted(xs)
    if not s:
        return None
    k = (len(s) - 1) * p
    i = int(k)
    return s[i] + (k - i) * (s[min(i + 1, len(s) - 1)] - s[i])


def describe(xs):
    return {"n": len(xs), "mean": mean(xs), "q1": quantile(xs, .25),
            "median": quantile(xs, .5), "q3": quantile(xs, .75)}


def validate_label(r, row, case):
    require(r["executed"] == row["route"][:len(r["executed"])],
            "Executed prefix mismatch")
    f = r["prefix_viable"]
    p = r["positive_continuation"]
    require(len(f) == len(p) == len(r["executed"]) + 1 and
            len(r["positive_gain"]) == len(r["executed"]), "Missing prefix label")
    require(f[0] == bool(case["af"]) and all(not b or a for a, b in zip(f, f[1:]))
            and all(not b or a for a, b in zip(f, p)), "Invalid feasibility labels")
    expected = next((i for i in range(1, len(f)) if not f[i]), None) if f[0] else None
    require(r["flf"] == expected, "FLF mismatch")
    category = ("structural_infeasible" if not case["structural"] else
                "budget_infeasible" if not f[0] else "completed" if row["success"]
                else "flf_1" if expected == 1 else "flf_later" if expected is not None
                else "stopped_viable")
    require(category == r["category"], "Category mismatch")
    require(not row["success"] or all(f), "Invalid successful prefix")
    require(r["terminal_reason"] == row["failure_reason"], "Terminal mismatch")
    illegal = row["failure_reason"] if row["failure_reason"] in {
        "path_collision", "time_budget_exceeded"} else None
    require(r["illegal_attempt"] == illegal and
            len(row["route"]) - len(r["executed"]) == int(illegal is not None),
            "Attempt/execution mismatch")
    first = ("infeasible" if not f[0] else "completed" if row["success"] else
             "no_first_action" if not row["route"] else
             "illegal_first_attempt" if row["route"][0] not in case["a0"] else
             "dead_end_first_action" if row["route"][0] not in case["af"] else
             "failure_after_viable_first_action")
    require(first == r["first_class"], "First-action mismatch")


def baseline(group, labels, method):
    require(group, "Empty baseline denominator")
    rows = [labels[c["scene_id"], method] for c in group]
    legal = [c for c, r in zip(group, rows) if r["first_class"] not in
             {"no_first_action", "illegal_first_attempt"}]
    dead = sum(r["flf"] == 1 for r in rows)
    b = mean([c["dead_fraction"] for c in group])
    matched = mean([c["dead_fraction"] for c in legal])
    require(len(legal) >= dead, "Invalid legal denominator")
    return {"n": len(rows), "legal_n": len(legal), "dead": dead,
            "illegal": sum(r["first_class"] == "illegal_first_attempt" for r in rows),
            "absent": sum(r["first_class"] == "no_first_action" for r in rows),
            "observed_all_case_rate": dead / len(rows), "random_all_case_rate": b,
            "legal_rate": dead / len(legal) if legal else None,
            "random_matched_legal_rate": matched,
            "difference_matched_legal_pp": 100 * (dead / len(legal) - matched) if legal else None,
            "difference_all_case_pp": 100 * (dead / len(rows) - b)
            if len(rows) == len(legal) else None}


def aggregate(group, labels):
    return {m: {"n": len(group),
                "completion": mean([int(labels[c["scene_id"], m]["category"] == "completed") for c in group]),
                "first_dead_end": mean([int(labels[c["scene_id"], m]["flf"] == 1) for c in group])}
            for m in METHODS}


def paired(group, labels, left, right):
    a = [labels[c["scene_id"], left] for c in group]
    b = [labels[c["scene_id"], right] for c in group]
    table = Counter((x["category"], y["category"]) for x, y in zip(a, b))
    return {"n": len(group), "transitions": [
        {"left": x, "right": y, "n": v} for (x, y), v in sorted(table.items())],
        "dead_end_overlap": sum(x["flf"] == y["flf"] == 1 for x, y in zip(a, b)),
        "completion_difference_pp": 100 * mean([int(x["category"] == "completed") -
            int(y["category"] == "completed") for x, y in zip(a, b)]),
        "first_dead_end_difference_pp": 100 * mean([int(x["flf"] == 1) -
            int(y["flf"] == 1) for x, y in zip(a, b)])}


def bootstrap(families, labels, left, right, seed=20261207, reps=10000):
    """Resample whole families; paired case-weighted descriptive contrasts."""
    stats = []
    for k in sorted(families):
        group = families[k]
        p = paired(group, labels, left, right)
        stats.append((len(group), p["completion_difference_pp"],
                      p["first_dead_end_difference_pp"]))
    require(len(stats) == 8 and reps > 0, "Invalid bootstrap design")
    rng = Random(seed)
    draws = [[], []]
    for _ in range(reps):
        picked = [stats[rng.randrange(len(stats))] for _ in stats]
        den = sum(x[0] for x in picked)
        for i in range(2):
            draws[i].append(fsum(x[0] * x[i + 1] for x in picked) / den)
    return {"seed": seed, "replicates": reps, "families": len(stats),
            "interpretation": "exploratory family-resampling sensitivity, not population inference",
            **{name: {"percentile_95_pp": [quantile(draws[i], .025), quantile(draws[i], .975)],
                       "equal_family_mean_pp": mean([x[i + 1] for x in stats]),
                       "leave_one_family_out_pp": {
                           k: fsum(x[0] * x[i + 1] for j, x in enumerate(stats) if j != h) /
                           sum(x[0] for j, x in enumerate(stats) if j != h)
                           for h, k in enumerate(sorted(families))}}
               for i, name in enumerate(("completion", "first_dead_end"))}}


def compute(pop, raw, cases, prefixes):
    by_id = {c["scene_id"]: c for c in cases}
    rows = {(r["scene_id"], r["method"]): r for r in raw}
    labels = {(r["scene_id"], r["method"]): r for r in prefixes}
    require(len(cases) == len(by_id) == 192 and set(by_id) == set(pop), "Case denominator")
    require(len(raw) == len(rows) == len(prefixes) == len(labels) == 1728
            and set(rows) == set(labels) == {(sid, m) for sid in by_id for m in METHODS},
            "Policy denominator")
    for key, r in labels.items():
        c = by_id[key[0]]
        require(set(c["af_plus"]) <= set(c["af"]) <= set(c["a0"]), "Action subset")
        validate_label(r, rows[key], c)
    feasible = [c for c in cases if c["af"]]
    require(len(feasible) == 84, "Feasible denominator")
    scenes, families = defaultdict(list), defaultdict(list)
    for c in feasible:
        scenes[c["base"]].append(c)
        families[c["family"]].append(c)
    require(len(scenes) == 42 and len(families) == 8 and
            all(sorted(c["ratio"] for c in group) == [1.05, 1.4]
                for group in scenes.values()), "Nested design mismatch")
    strata = {"all": feasible, **{str(b): [c for c in feasible if c["ratio"] == b]
                                    for b in (1.05, 1.4)}}
    base = {k: {m: baseline(g, labels, m) for m in METHODS} for k, g in strata.items()}
    class_limits = {}
    regret, effort = {}, {}
    for m in METHODS:
        records = [labels[c["scene_id"], m] for c in feasible]
        stopped = [r for r in records if r["category"] == "stopped_viable"]
        class_limits[m] = {"positive_gain_policy": m in POSITIVE,
                           "stopped_viable_n": len(stopped),
                           "stopped_without_positive_continuation_n":
                               sum(not r["positive_continuation"][-1] for r in stopped),
                           "initial_choice_outside_af_plus_n": sum(
                               bool(r["executed"]) and r["executed"][0] in
                               (set(by_id[r["scene_id"]]["af"]) -
                                set(by_id[r["scene_id"]]["af_plus"])) for r in records)}
        # No causal attribution: unrestricted methods may also enter such states.
        all_gaps = []
        for c in cases:
            row = rows[c["scene_id"], m]
            gap = pop[c["scene_id"]]["oracle"]["optimal_coverage"] - row["coverage"]
            require(gap >= -1e-10 and close(max(0., gap), row["gap"]), "Regret mismatch")
            require(not row["success"] or close(gap, 0.), "Successful regret")
            all_gaps.append((bool(c["af"]), max(0., gap)))
        regret[m] = {"all": describe([v for _, v in all_gaps]),
                     "feasible": describe([v for f, v in all_gaps if f]),
                     "infeasible": describe([v for f, v in all_gaps if not f])}
        rr = [rows[c["scene_id"], m] for c in feasible]
        if m in INSTRUMENTED:
            require(all(type(r["expanded_transitions"]) is int and r["expanded_transitions"] >= 0
                        for r in rr), "Missing operation counter")
            effort[m] = {"all": describe([r["expanded_transitions"] for r in rr]),
                         "completed": describe([r["expanded_transitions"] for r in rr if r["success"]]),
                         "failed": describe([r["expanded_transitions"] for r in rr if not r["success"]])}
        else:
            require(all(r["expanded_transitions"] is None for r in rr), "Unexpected counter")
            effort[m] = None
    h3 = defaultdict(list)
    for c in feasible:
        sid = c["scene_id"]
        row = rows[sid, "receding_horizon_3"]
        scene = pop[sid]["scene"]
        r = labels[sid, "receding_horizon_3"]
        require(r["executed"], "Missing H3 first action")
        v = scene["route"][r["executed"][0] - 1]
        reason, cost, dist = transition(scene, scene["start"], v, 0.)
        require(reason is None, "Illegal H3 first action")
        ids = visible(scene, v)
        areas = {p["identifier"]: p["area_m2"] for p in scene["patches"]}
        h3["first_dead_end" if r["flf"] == 1 else "other"].append({
            "cost_fraction": cost / scene["motion"]["max_time_s"],
            "distance_m": dist, "area_gain": fsum(areas[i] for i in sorted(ids)) / fsum(areas.values()),
            "dead_fraction": c["dead_fraction"]})
    require(len(h3["first_dead_end"]) == 24, "H3 mechanism denominator")
    comparisons = {}
    for left, right in PAIRS:
        comparisons[left + "__" + right] = {
            "all": paired(feasible, labels, left, right),
            "by_budget": {k: paired(g, labels, left, right) for k, g in strata.items() if k != "all"},
            "bootstrap": bootstrap(families, labels, left, right)}
    return {"baseline": base,
            "scene_aggregates": {k: aggregate(g, labels) for k, g in sorted(scenes.items())},
            "family_aggregates": {k: aggregate(g, labels) for k, g in sorted(families.items())},
            "positive_gain": {"feasible_with_positive_route": sum(bool(c["af_plus"]) for c in feasible),
                              "cases_with_restricted_first_actions": sum(c["af"] != c["af_plus"] for c in feasible),
                              "by_method": class_limits},
            "paired": comparisons, "effort_checks": effort, "coverage_regret": regret,
            "h3_first_action_features": {k: {v: describe([r[v] for r in g]) for v in g[0]}
                                         for k, g in sorted(h3.items())}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--population", type=Path, required=True)
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--prefix-results", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    pop = original.load_population(args.population)
    original.load_full_archive(args.archive, pop)
    raw = read(args.archive)["rows"]
    for line in (args.prefix_results / "SHA256SUMS").read_text().splitlines():
        digest, name = line.split()
        require(sha256((args.prefix_results / name).read_bytes()).hexdigest() == digest,
                "Prefix result hash mismatch")
    report = compute(pop, raw, read(args.prefix_results / "cases.json"),
                     read(args.prefix_results / "prefixes.json"))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, sort_keys=True, indent=2, allow_nan=False) + "\n")
    print("PASS: paired metrics, scene/family aggregation, regret, effort, bootstrap")
    for k, v in report["paired"].items():
        print(k, json.dumps(v["all"], sort_keys=True), json.dumps(v["bootstrap"], sort_keys=True))


if __name__ == "__main__":
    main()
