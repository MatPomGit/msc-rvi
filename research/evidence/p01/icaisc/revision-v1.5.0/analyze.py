"""Independent offline prefix-feasibility analysis of frozen ICAISC R05/R06.

No policy execution or fitting. Geometry is reused from the independent R03-R06
audit, never from the production simulator or oracle.
"""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import json
from math import fsum, isclose, ulp
from pathlib import Path
import sys
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "research/evidence/p01/rvi-r03-r06"))
from rvi_oracle_audit import transition, visible  # independent implementation

# Existing archive checks and first-action comparator; not an oracle.
from importlib.util import module_from_spec, spec_from_file_location
spec = spec_from_file_location("first_action_archive",
    ROOT / "research/evidence/p01/icaisc/history/audit_first_actions_v1.2.0.py")
original = module_from_spec(spec)
spec.loader.exec_module(original)

require = original.require
METHODS = original.METHODS


def budget_ok(t, b):
    return t <= b or t - b <= 8 * max(ulp(t), ulp(b))


def close(a, b):
    return isclose(a, b, rel_tol=0, abs_tol=1e-10)


def search(scene, *, budget=None):
    """Enumerate legal distinct routes, recording all full-route prefixes.

    positive contains prefixes admitting a full continuation with positive
    gain at every subsequent step (prefix itself may contain zero gains).
    """
    if budget is not None:
        scene = {**scene, "motion": {**scene["motion"], "max_time_s": budget}}
    b = scene["motion"]["max_time_s"]
    poses = [scene["start"], *scene["route"]]
    n = len(poses) - 1
    require(0 < n <= 9, "Bounded independent enumeration")
    areas = {p["identifier"]: p["area_m2"] for p in scene["patches"]}
    ids = sorted(areas)
    require(ids and all(areas[i] > 0 for i in ids), "Invalid patch areas")
    weights = [fsum(areas[i] for j, i in enumerate(ids) if mask & (1 << j))
               / fsum(areas.values()) for mask in range(1 << len(ids))]
    masks = [0] + [sum(1 << ids.index(i) for i in visible(scene, v))
                   for v in poses[1:]]
    target = len(weights) - 1
    edges = {}
    for i, a in enumerate(poses):
        for j in range(1, n + 1):
            if i != j:
                reason, cost, _ = transition(scene, a, poses[j], 0.)
                if reason is None:
                    edges[i, j] = cost
    a0 = {j for j in range(1, n + 1) if (0, j) in edges}
    viable, positive = set(), set()
    first_times = {}
    best = (0., 0., ())
    prefixes = 0

    def visit(last, used, mask, t, route, gains):
        nonlocal best, prefixes
        prefixes += 1
        key = (-weights[mask], t, route)
        if key < best:
            best = key
        if mask == target:
            first_times[route[0]] = min(first_times.get(route[0], float("inf")), t)
            viable.update(route[:k] for k in range(len(route) + 1))
            positive.add(route)
            for k in range(len(route) - 1, -1, -1):
                if not gains[k]:
                    break
                positive.add(route[:k])
            return
        for j in range(1, n + 1):
            bit = 1 << (j - 1)
            if used & bit or (last, j) not in edges:
                continue
            elapsed = t + edges[last, j]
            if budget_ok(elapsed, b):
                new = mask | masks[j]
                visit(j, used | bit, new, elapsed, route + (j,),
                      gains + (new != mask,))

    visit(0, 0, 0, 0., (), ())
    af = set(first_times)
    af_plus = {j for j in af if (masks[j] != 0 and (j,) in positive)}
    require(af_plus <= af <= a0, "Invalid action subset")
    return {"a0": a0, "af": af, "af_plus": af_plus, "viable": viable,
            "positive": positive, "first_times": first_times,
            "best": best, "prefixes": prefixes, "masks": masks,
            "weights": weights, "poses": poses}


def replay(scene, route, result):
    """Replay only the attempted route using independent geometry."""
    executed = ()
    mask = 0
    elapsed = travel = 0.
    reason = None
    gains = []
    for k, j in enumerate(route):
        require(type(j) is int and 1 <= j < len(result["poses"])
                and j not in executed, "Invalid attempted route")
        last = executed[-1] if executed else 0
        reason, t, d = transition(scene, result["poses"][last],
                                  result["poses"][j], elapsed)
        if reason is not None:
            require(k == len(route) - 1, "Attempt after illegal transition")
            break
        elapsed, travel = t, travel + d
        new_mask = mask | result["masks"][j]
        gains.append(new_mask != mask)
        mask = new_mask
        executed += (j,)
        require(mask != len(result["weights"]) - 1 or k == len(route) - 1,
                "Attempt after full coverage")
    return executed, result["weights"][mask], elapsed, travel, reason, gains


def check_oracle(case, result):
    oracle = case["oracle"]
    require(result["a0"] == set(case["immediately_feasible_first_views"]),
            "A0 disagreement: " + case["scene"]["scene_id"])
    require(result["af"] == set(case["completion_feasible_first_views"]),
            "Af disagreement: " + case["scene"]["scene_id"])
    require(bool(result["af"]) == oracle["full_feasible"], "Feasibility disagreement")
    require(result["prefixes"] == oracle["prefixes"], "Prefix count disagreement")
    require(close(-result["best"][0], oracle["optimal_coverage"])
            and close(result["best"][1], oracle["optimal_elapsed_s"]),
            "Optimum disagreement")
    for j, t in enumerate(oracle["first_full_min_times_s"], 1):
        actual = result["first_times"].get(j)
        require((actual is None and t is None) or
                (actual is not None and t is not None and close(actual, t)),
                "Conditional optimum disagreement")
    for route, coverage, t in [(oracle["optimal_route"], oracle["optimal_coverage"],
                                oracle["optimal_elapsed_s"])] + (
        [(oracle["full_route"], 1., oracle["full_min_time_s"])] if result["af"] else []
    ):
        _, observed, elapsed, _, reason, _ = replay(case["scene"], route, result)
        require(reason is None and close(observed, coverage) and close(elapsed, t),
                "Witness disagreement")
    if result["af"]:
        require(close(min(result["first_times"].values()), oracle["full_min_time_s"]),
                "Full minimum disagreement")


def label(case, row, result, structural):
    executed, coverage, elapsed, travel, illegal, gains = replay(
        case["scene"], row["route"], result)
    success = row["success"]
    require(close(coverage, row["coverage"]) and close(elapsed, row["elapsed_s"])
            and close(travel, row["travel_m"]), "Trace disagreement: " + row["scene_id"])
    require(success == (coverage == 1.) and success == (row["failure_reason"] is None),
            "Trace completion disagreement")
    require(illegal == (row["failure_reason"] if row["failure_reason"] in
                        {"time_budget_exceeded", "path_collision"} else None),
            "Illegal terminal reason disagreement")
    initially_feasible = bool(result["af"])
    flags = [executed[:k] in result["viable"] for k in range(len(executed) + 1)]
    plus = [executed[:k] in result["positive"] for k in range(len(executed) + 1)]
    require(not any(not a and b for a, b in zip(flags, flags[1:])),
            "Nonmonotone prefix feasibility")
    require(all(not p or f for p, f in zip(plus, flags)), "Positive prefix subset")
    flf = next((k for k in range(1, len(flags)) if not flags[k]), None) if initially_feasible else None
    category = ("structural_infeasible" if not structural else
                "budget_infeasible" if not initially_feasible else
                "completed" if success else "flf_1" if flf == 1 else
                "flf_later" if flf is not None else "stopped_viable")
    require(not success or (initially_feasible and all(flags)), "Invalid completion")
    return {"scene_id": row["scene_id"], "method": row["method"],
            "family": row["family"], "ratio": row["ratio"],
            "category": category, "flf": flf, "executed": list(executed),
            "prefix_viable": flags, "positive_continuation": plus,
            "positive_gain": gains, "illegal_attempt": illegal,
            "terminal_reason": row["failure_reason"],
            "first_class": ("infeasible" if not initially_feasible else
                            "completed" if success else "no_first_action" if not row["route"] else
                            "illegal_first_attempt" if row["route"][0] not in result["a0"] else
                            "dead_end_first_action" if row["route"][0] not in result["af"] else
                            "failure_after_viable_first_action")}


def analyze(population_path, archive_path):
    cases = original.load_population(population_path)
    old = original.classify(original.load_full_archive(archive_path, cases), cases)
    rows = json.loads(archive_path.read_bytes())["rows"]
    by_scene = defaultdict(list)
    for row in rows:
        by_scene[row["scene_id"]].append(row)
    with ZipFile(population_path) as z:
        bases = json.loads(z.read("decision-population.json"))["rows"]
    output, case_rows = [], []
    for base in bases:
        sorted_cases = sorted(base["cases"], key=lambda c: c["budget_ratio"])
        structural = bool(search(sorted_cases[0]["scene"], budget=100.)["af"])
        require(structural == base["reference_oracle"]["full_feasible"], "Structural label disagreement")
        previous = set()
        for case in sorted_cases:
            sid = case["scene"]["scene_id"]
            result = search(case["scene"])
            check_oracle(case, result)
            require(previous <= result["af"], "Budget monotonicity")
            previous = result["af"]
            af, a0 = result["af"], result["a0"]
            case_rows.append({"scene_id": sid, "base": base["scene_id"],
                              "family": base["family"], "ratio": case["budget_ratio"],
                              "structural": structural, "a0": sorted(a0),
                              "af": sorted(af), "af_plus": sorted(result["af_plus"]),
                              "dead_fraction": len(a0 - af) / len(a0) if af else None})
            require({r["method"] for r in by_scene[sid]} == set(METHODS)
                    and len(by_scene[sid]) == len(METHODS), "Incomplete policy matrix")
            output.extend(label(case, r, result, structural) for r in by_scene[sid])
    feasible = [c for c in case_rows if c["af"]]
    counts = Counter("feasible" if c["af"] else
                     "budget_infeasible" if c["structural"] else
                     "structural_infeasible" for c in case_rows)
    require(dict(counts) == {"feasible": 84, "budget_infeasible": 42,
                             "structural_infeasible": 66}, "Population counts")
    require(len(case_rows) == 192 and len(output) == 1728
            and len({c["base"] for c in feasible}) == 42
            and len({c["family"] for c in case_rows}) == 8, "Unexpected population")
    methods = {}
    for m in METHODS:
        records = [r for r in output if r["method"] == m and r["first_class"] != "infeasible"]
        require(len(records) == 84, "Feasible denominator")
        require(dict(Counter(r["first_class"] for r in records)) ==
                {k: v for k, v in old["counts"][m].items() if v},
                "Historical first-action classification disagreement")
        methods[m] = {"categories": dict(Counter(r["category"] for r in records)),
                      "flf_steps": dict(Counter(str(r["flf"]) for r in records if r["flf"] is not None)),
                      "stopped_viable_terminal_reasons": dict(Counter(r["terminal_reason"] for r in records if r["category"] == "stopped_viable")),
                      "positive_constraint_at_stop": sum(r["prefix_viable"][-1] and not r["positive_continuation"][-1] for r in records if r["category"] == "stopped_viable")}
    strata = {}
    for name, group in [("all", feasible)] + [(str(b), [c for c in feasible if c["ratio"] == b])
                                             for b in (1.05, 1.4)]:
        strata[name] = {"n": len(group),
                        "random_dead_end": fsum(c["dead_fraction"] for c in group) / len(group),
                        "a0_counts": dict(Counter(str(len(c["a0"])) for c in group)),
                        "af_counts": dict(Counter(str(len(c["af"])) for c in group)),
                        "af_minus_af_plus": sum(len(set(c["af"]) - set(c["af_plus"])) for c in group)}
    require(close(strata["all"]["random_dead_end"], 0.4607851473922904)
            and close(strata["1.05"]["random_dead_end"], 0.8053004535147392)
            and close(strata["1.4"]["random_dead_end"], 0.11626984126984127),
            "Random legal baseline disagreement")
    summary = {"population": dict(counts), "n_cases": len(case_rows),
               "n_policy_records": len(output), "n_feasible_records": 756,
               "independent_set_disagreements": 0, "methods": methods, "baseline": strata}
    return summary, case_rows, output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--population", type=Path, required=True)
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=False)
    summary, cases, records = analyze(args.population, args.archive)
    for name, data in [("summary.json", summary), ("cases.json", cases), ("prefixes.json", records)]:
        (args.out / name).write_text(json.dumps(data, sort_keys=True, indent=2, allow_nan=False) + "\n")
    files = sorted(args.out.glob("*.json"))
    (args.out / "SHA256SUMS").write_text("".join(
        f"{sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in files))
    print("PASS: independent sets, witnesses, all 1728 traces and prefix labels", flush=True)
    print(json.dumps(summary, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
