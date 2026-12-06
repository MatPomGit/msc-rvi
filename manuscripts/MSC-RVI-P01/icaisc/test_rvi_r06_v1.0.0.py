#!/usr/bin/env python3
"""Verify MSC-RVI-P01 R06 and report the ICAISC exploratory analysis (v1.0.0)."""
import argparse
from collections import defaultdict
from hashlib import sha1
import json
from pathlib import Path
from statistics import median, quantiles
import subprocess
import sys

REV = "f2278a3d98b3788772fde7071f3ad6ccd873a060"
ARCHIVE = "research/evidence/p01/rvi-r03-r06/rvi_r06_results.json"
BLOB = "cb03c57cdde885c9e0d53ad9c55819e5b4d41383"
SIMPLE = "gain_per_cost"
LOOKAHEAD = "receding_horizon_3"
ADAPTIVE = "fuzzy_budget"
FIXED = "fixed_weight"
RATIOS = (0.8, 1.05, 1.4)
METHODS = (
    "fixed_order", "greedy_coverage", "greedy_distance", FIXED, ADAPTIVE,
    "feasible_greedy", SIMPLE, "receding_horizon_2", LOOKAHEAD,
)
EXPECTED = (0, 9, 62, 62, 62, 17, 70, 41, 56)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha_blob(raw):
    return sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()


def read_archive(repo, archive):
    if archive is not None:
        raw = archive.read_bytes()
    else:
        ref = f"{REV}:{ARCHIVE}"
        result = subprocess.run(
            ["git", "-C", str(repo.expanduser()), "show", ref],
            capture_output=True, check=False,
        )
        if result.returncode:
            detail = result.stderr.decode(errors="replace").strip()
            raise ValueError(f"Git nie odczytał zestawu R06: {detail}")
        raw = result.stdout
    require(sha_blob(raw) == BLOB, "Archiwum różni się od przypiętego pliku R06.")
    return json.loads(raw)["rows"]


def group_cases(rows):
    by_scene = defaultdict(dict)
    require(len(rows) == 1728, "Oczekiwano 1728 wierszy.")
    for row in rows:
        scene, method = row["scene_id"], row["method"]
        require(method in METHODS, f"Nieznana metoda: {method}")
        require(method not in by_scene[scene], f"Duplikat: {scene}, {method}")
        require(row["ratio"] in RATIOS, f"Nieznany budżet: {scene}")
        for key in ("feasible", "order_sensitive", "success"):
            require(type(row[key]) is bool, f"Nieprawidłowa flaga {key}: {scene}")
        require(0 <= row["coverage"] <= 1, f"Pokrycie poza [0,1]: {scene}")
        require(not row["success"] or row["feasible"], f"Sukces poza oracle: {scene}")
        require(row["success"] == (row["coverage"] >= 1 - 1e-12),
                f"Pokrycie nie zgadza się z sukcesem: {scene}, {method}")
        steps = row["expanded_transitions"]
        if method in ("feasible_greedy", SIMPLE, "receding_horizon_2", LOOKAHEAD):
            require(type(steps) is int and steps >= 0, f"Błędny licznik: {scene}, {method}")
        by_scene[scene][method] = row
    require(len(by_scene) == 192, "Oczekiwano 192 sparowanych przypadków.")
    for scene, records in by_scene.items():
        require(set(records) == set(METHODS), f"Brak pełnego zestawu metod: {scene}")
        for key in ("ratio", "family", "feasible", "order_sensitive"):
            require(len({row[key] for row in records.values()}) == 1,
                    f"Niespójne {key} w scenie {scene}")
    cases = [by_scene[scene] for scene in sorted(by_scene)]
    families = {c[SIMPLE]["family"] for c in cases}
    require(len(families) == 8, "Oczekiwano ośmiu rodzin geometrii.")
    require(all(sum(c[SIMPLE]["family"] == f for c in cases) == 24 for f in families),
            "Oczekiwano 24 przypadków na rodzinę.")
    return cases


def paired(cases, left, right):
    counts = dict(both=0, left_only=0, right_only=0, neither=0)
    for c in cases:
        key = {
            (True, True): "both", (True, False): "left_only",
            (False, True): "right_only", (False, False): "neither",
        }[(c[left]["success"], c[right]["success"])]
        counts[key] += 1
    return counts


def stats(cases, method):
    rows = [c[method] for c in cases]
    n = len(rows)
    completed = sum(x["success"] for x in rows)
    transitions = [x["expanded_transitions"] for x in rows
                   if x["expanded_transitions"] is not None]
    q = quantiles(transitions, method="inclusive") if len(transitions) >= 2 else None
    return {
        "n": n, "completed": completed,
        "success_rate": completed / n if n else None,
        "mean_coverage_all_cases": sum(x["coverage"] for x in rows) / n if n else None,
        "transition_count_n": len(transitions),
        "transition_mean": sum(transitions) / len(transitions) if transitions else None,
        "transition_median": median(transitions) if transitions else None,
        "transition_iqr": [q[0], q[2]] if q else None,
    }


def all_methods(cases):
    return {m: stats(cases, m) for m in METHODS}


def analyze(cases):
    feasible = [c for c in cases if c[SIMPLE]["feasible"]]
    require(len(feasible) == 84, "Oczekiwano 84 wykonalnych przypadków.")
    require(tuple(sum(c[m]["success"] for c in feasible) for m in METHODS) == EXPECTED,
            "Wyniki ukończenia różnią się od wzorca R06.")
    comparison = paired(feasible, SIMPLE, ADAPTIVE)
    require(tuple(comparison.values()) == (55, 15, 7, 7),
            "Niezgodne wyniki sparowanego porównania.")
    require(all(c[FIXED]["success"] == c[ADAPTIVE]["success"] for c in cases),
            "Oczekiwano identycznej flagi ukończenia dla obu wariantów wag.")
    by_ratio = {}
    for ratio, expected in zip(RATIOS, (0, 42, 42)):
        group = [c for c in cases if c[SIMPLE]["ratio"] == ratio]
        feasible_group = [c for c in group if c[SIMPLE]["feasible"]]
        require(len(group) == 64 and len(feasible_group) == expected,
                f"Błędne liczebności budżetu {ratio}.")
        by_ratio[str(ratio)] = {
            "n_all": len(group), "n_feasible": len(feasible_group),
            "methods_on_feasible": all_methods(feasible_group),
        }
    first = {}
    for flag, key, expected in (
        (False, "without_trap", (21, 21)), (True, "with_trap", (63, 49)),
    ):
        group = [c for c in feasible if c[SIMPLE]["order_sensitive"] == flag]
        simple = stats(group, SIMPLE)
        require((len(group), simple["completed"]) == expected,
                f"Niezgodny podział pułapki pierwszego ruchu: {key}")
        first[key] = all_methods(group)
    families = sorted({c[SIMPLE]["family"] for c in cases})
    sensitivity = []
    for family in families:
        group = [c for c in feasible if c[SIMPLE]["family"] != family]
        gains = paired(group, SIMPLE, LOOKAHEAD)
        difference = (gains["left_only"] - gains["right_only"]) / len(group)
        sensitivity.append({
            "omitted_family": family, "n": len(group),
            "paired_gain_per_cost_vs_horizon_3": gains,
            "difference_in_completion_pp": 100 * difference,
        })
    return {
        "version": "1.0.0", "archive_commit": REV, "git_blob": BLOB,
        "n_cases": len(cases), "n_feasible": len(feasible), "n_families": len(families),
        "all_cases": all_methods(cases), "oracle_feasible_cases": all_methods(feasible),
        "by_budget_ratio": by_ratio, "by_first_move_trap_on_feasible": first,
        "paired_gain_per_cost_vs_adaptive": comparison,
        "paired_gain_per_cost_vs_horizon_3": paired(feasible, SIMPLE, LOOKAHEAD),
        "leave_one_family_out": sensitivity,
        "interpretation": (
            "Eksploracyjna reanaliza archiwum. Licznik przejść nie jest czasem wykonania. "
            "Rodziny są grupami scen; analiza z pominięciem rodziny jest opisowa. "
            "Etykieta pułapki oznacza istnienie złego pierwszego ruchu, nie przyczynę konkretnego błędu."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--repo", type=Path, default=Path.cwd(), help="Ścieżka do klonu msc-rvi")
    source.add_argument("--archive", type=Path, help="Oryginalny plik JSON R06 zamiast odczytu Git")
    parser.add_argument("--out", type=Path, help="Zapis pełnego raportu JSON")
    args = parser.parse_args()
    try:
        report = analyze(group_cases(read_archive(args.repo, args.archive)))
        if args.out:
            args.out.parent.mkdir(parents=True, exist_ok=True)
            args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n",
                                encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print("PASS: integralno\u015b\u0107 archiwum i wyniki referencyjne R06.")
    print("192 przypadki, 84 wykonalne, 8 rodzin geometrii.")
    for method in (SIMPLE, LOOKAHEAD):
        a = report["oracle_feasible_cases"][method]
        print(f"{method}: {a['completed']}/{a['n']} ukończonych; "
              f"\u015brednio {a['transition_mean']:.2f} sprawdzonych przej\u015b\u0107.")
    print("Pu\u0142apka pierwszego ruchu (gain_per_cost): bez pu\u0142apki 21/21, z pu\u0142apk\u0105 49/63.")
    diffs = [s["difference_in_completion_pp"] for s in report["leave_one_family_out"]]
    print(f"Po pomini\u0119ciu jednej rodziny: r\u00f3\u017cnica skuteczno\u015bci od {min(diffs):.1f} "
          f"do {max(diffs):.1f} p.p. (opisowo).")
    if args.out:
        print(f"Raport JSON: {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

