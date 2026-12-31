#!/usr/bin/env python3
"""Verify the frozen R05/R06 data, manuscript tables and optional LNCS build.

Read-only with respect to the repository. No scene generation or policy replay.
Outputs and logs are written outside the repo.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[2]
EVIDENCE = REPO / "research/evidence/p01/icaisc/history"
SOURCE = "main.tex"
R05_SHA256 = "3b3c9d4f5da790be44748d28eeee915561d6480996ae25027396618e15adb8c7"
R05_LOCAL = EVIDENCE.parent / "r05.zip"
REV = "f2278a3d98b3788772fde7071f3ad6ccd873a060"
ARCHIVE = "research/evidence/p01/rvi-r03-r06/rvi_r06_results.json"
LABELS = "oracle-first-action-labels-v1.3.0.tsv"
LABEL_HASH = "5f92006f883777f8f50b6920bbe4aee1126cf0d508c20866d83d7cb5b9d27e0c"
SCRIPTS = ("test_rvi_r06_v1.0.0.py", "audit_first_actions_v1.2.0.py")
INPUTS = (SOURCE, "llncs.cls", "LNCS-LICENSE.md", "figures/planning-effort.pdf",
          "scripts/verify.py", "scripts/plot.py")
METHOD_NAMES = (
    ("Fixed order", "fixed_order"), ("Greedy coverage", "greedy_coverage"),
    ("Greedy distance", "greedy_distance"), ("Fixed weight", "fixed_weight"),
    ("Budget-adaptive weight", "fuzzy_budget"), ("Feasible greedy", "feasible_greedy"),
    ("Gain per cost", "gain_per_cost"), ("Horizon 2", "receding_horizon_2"),
    ("Horizon 3", "receding_horizon_3"))
FIELDS = ("completed", "dead_end_first_action", "failure_after_viable_first_action",
          "illegal_first_attempt", "no_first_action")


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_evidence_manifest(directory):
    """Check all archived objects, including binary figures, before analysis."""
    expected = {}
    for line in (directory / "SHA256SUMS").read_text().splitlines():
        digest, name = line.split("  ", 1)
        path = Path(name)
        require(re.fullmatch(r"[0-9a-f]{64}", digest) is not None
                and not path.is_absolute() and ".." not in path.parts
                and path.parts[0] == "history" and name not in expected,
                "Invalid evidence manifest entry")
        expected[name] = digest
    actual = {path.relative_to(directory).as_posix()
              for path in (directory / "history").rglob("*")
              if path.is_file() and "__pycache__" not in path.parts}
    require(len(expected) == 25 and actual == set(expected),
            "Evidence manifest membership mismatch")
    for name, digest in expected.items():
        require(sha(directory / name) == digest, f"Evidence SHA-256 mismatch: {name}")
    print("PASS: 25 archived evidence objects", flush=True)


def check_build_inputs(root):
    for name in (SOURCE, "llncs.cls", "figures/planning-effort.pdf"):
        require((root / name).is_file() and (root / name).stat().st_size > 0,
                f"Missing build input: {name}")


def run(args, cwd=None, log=None):
    result = subprocess.run([str(x) for x in args], cwd=cwd,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if log is not None:
        log.write_bytes(result.stdout)
    if result.returncode:
        raise RuntimeError(f"Command failed ({result.returncode}): {args}\n"
                           + result.stdout.decode(errors="replace")[-3000:])
    return result.stdout


def compare(actual, expected, path="root"):
    if isinstance(expected, dict):
        require(isinstance(actual, dict) and actual.keys() == expected.keys(), f"Keys: {path}")
        for key in expected:
            compare(actual[key], expected[key], f"{path}.{key}")
    elif isinstance(expected, list):
        require(isinstance(actual, list) and len(actual) == len(expected), f"Length: {path}")
        for i, (a, b) in enumerate(zip(actual, expected)):
            compare(a, b, f"{path}[{i}]")
    elif type(expected) is float:
        require(type(actual) in (float, int) and math.isclose(actual, expected,
                rel_tol=0, abs_tol=1e-10), f"Value: {path}")
    else:
        require(type(actual) is type(expected) and actual == expected, f"Value: {path}")


def check_labels(population):
    with zipfile.ZipFile(population) as z:
        cases = [c for r in json.loads(z.read("decision-population.json"))["rows"]
                 for c in r["cases"]]
    require(len(cases) == 192, "Population size")
    def mask(values):
        return sum(1 << (i-1) for i in values)
    labels = "".join(f"{c['scene']['scene_id']} "
                     f"{mask(c['immediately_feasible_first_views']):02x} "
                     f"{mask(c['completion_feasible_first_views']):02x}\n"
                     for c in sorted(cases, key=lambda x: x["scene"]["scene_id"]))
    snapshot = EVIDENCE / LABELS
    require(sha(snapshot) == LABEL_HASH and snapshot.read_bytes() == labels.encode("ascii"),
            "Frozen first-action snapshot differs from verified R05")

    with zipfile.ZipFile(population) as archive:
        rows = json.loads(archive.read("decision-population.json"))["rows"]
    groups = {}
    for row in rows:
        key = (row["family"], row["fov_deg"], row["central_obstacle"])
        groups.setdefault(key, {})[row["candidate_count"]] = row["cases"][0]["scene"]["route"]
    require(len(groups) == 32, "Expected 32 nested pairs")
    for group in groups.values():
        six, eight = group[6], group[8]
        require(len(six) == 6 and len(eight) == 8 and
                     [pose for pose in eight if pose in six] == six and
                     six != eight[:6], "Incorrect nested candidate ordering")
    print("PASS: 32 nested candidate pairs", flush=True)



def check_tables(summary, diagnosis, source=None):
    if source is None:
        source = (ROOT / SOURCE).read_text()
    compact = lambda s: re.sub(r"\s+", "", s)
    document = compact(source)
    for name, method in METHOD_NAMES:
        counts = diagnosis["counts"][method]
        require(counts["no_first_action"] == 0, f"Unexpected missing action: {method}")
        require(sum(counts[k] for k in FIELDS) == 84, f"Denominator: {method}")
        row = [summary["all_cases"][method]["completed"]] + [counts[k] for k in FIELDS[:-1]]
        require(compact(name + "&" + "&".join(map(str, row)) + r"\\") in document,
                f"Table 1 mismatch: {method}")
        stats = summary["oracle_feasible_cases"][method]
        if stats["transition_count_n"] == 84:
            q1, q3 = stats["transition_iqr"]
            fmt = lambda x: f"{x:g}"
            vals = [str(stats["completed"]), f"{stats['transition_mean']:.2f}",
                    fmt(stats["transition_median"]), fmt(q1) + "--" + fmt(q3),
                    f"{100 * stats['mean_coverage_all_cases']:.1f}"]
            require(compact(name + "&" + "&".join(vals) + r"\\") in document,
                    f"Table 2 mismatch: {method}")
            bars = "&".join(r"\diagbar{" + str(counts[k]) + "}" for k in FIELDS[:3])
            require(compact(name + "&" + bars) in document, f"Figure 2 mismatch: {method}")
    by = {(r["method"], r["budget_ratio"], r["exposed"]): r for r in diagnosis["strata"]}
    for ratio, exposed in ((1.05, True), (1.4, True), (1.4, False)):
        a, b = [by[(m, ratio, exposed)] for m in ("gain_per_cost", "receding_horizon_3")]
        n = sum(a[k] for k in FIELDS)
        require(n == sum(b[k] for k in FIELDS), "Table 3 denominator")
        row = [f"{ratio:.2f}", "Yes" if exposed else "No", str(n)]
        row += [str(r[k]) for r in (a, b) for k in FIELDS[:3]]
        require(compact("&".join(row) + r"\\") in document, "Table 3 mismatch")
    for r in summary["leave_one_family_out"]:
        pairs = r["paired_gain_per_cost_vs_horizon_3"]
        row = [str(int(r["omitted_family"].split("_")[-1])), str(r["n"])]
        row += [str(pairs[k]) for k in ("both", "left_only", "right_only", "neither")]
        row += [f"{r['difference_in_completion_pp']:+.1f}"]
        require(compact("&".join(row) + r"\\") in document, "Family omission table mismatch")
    row = ["All", "", str(summary["n_feasible"])]
    row += [str(diagnosis["counts"][m][k]) for m in
            ("gain_per_cost", "receding_horizon_3") for k in FIELDS[:3]]
    require(compact("&".join(row) + r"\\") in document, "Budget table totals mismatch")
    rules = (
        (r"$A_f=\emptyset$", "Infeasible mission"),
        ("Recorded completion", "Completed feasible mission"),
        ("Attempted sequence empty", "No first action"),
        (r"First index $a\notin A_0$", "Illegal first attempt"),
        (r"First index $a\in A_0\setminus A_f$", "Legal dead-end first action"),
        (r"First index $a\in A_f$", "Failure after a viable first action"),
    )
    for condition, label in rules:
        require(compact(condition + "&" + label + r"\\") in document,
                "Classification rule mismatch: " + label)
    require(summary["n_cases"] == 192 and summary["n_feasible"] == 84 and
            summary["n_families"] == 8, "Unexpected benchmark population")
    keys = set(re.findall(r"\\bibitem\{([^}]+)\}", source))
    cites = {k.strip() for group in re.findall(r"\\cite\{([^}]+)\}", source)
             for k in group.split(",")}
    require(keys == cites and len(keys) == 8, "Bibliography mismatch")
    print("PASS: quantitative tables, classification, Figure 2 and 8 reference keys", flush=True)


def check_v150_tables(prefix, metrics, sensitivity):
    source = (ROOT / SOURCE).read_text()
    compact = lambda x: re.sub(r"\s+", "", x)
    document = compact(source)

    def row(values, label):
        require(compact("&".join(map(str, values)) + r"\\") in document,
                "v1.5.0 table mismatch: " + label)

    fmt = lambda x: f"{x:.2f}"
    method_names = [(n.replace("Budget-adaptive weight", "Adaptive weight"), m)
                    for n, m in METHOD_NAMES]
    for name, method in method_names:
        c = prefix["methods"][method]["categories"]
        require(sum(c.values()) == 84, "Feasible denominator")
        v = sensitivity["coverage_vs_regret"][method]["all"]
        row([name, *(c.get(k, 0) for k in ("completed", "flf_1", "flf_later", "stopped_viable")),
             fmt(100*v["coverage"]["mean"]), fmt(100*v["regret"]["mean"]),
             fmt(100*v["regret"]["median"]), fmt(100*v["regret"]["q3"])], name)
    for name, method in method_names[5:]:
        v = metrics["effort_checks"][method]
        row([name, fmt(v["all"]["mean"]), fmt(v["completed"]["median"]),
             fmt(v["completed"]["q1"]) + "--" + fmt(v["completed"]["q3"]),
             fmt(v["failed"]["median"]), fmt(v["failed"]["q1"]) + "--" + fmt(v["failed"]["q3"])],
            name + " effort")
    for k in ("1.05", "1.4", "all"):
        g = metrics["baseline"][k]
        row(["Both" if k == "all" else fmt(float(k)), g["gain_per_cost"]["n"],
             fmt(100*g["gain_per_cost"]["random_all_case_rate"]),
             *(fmt(100*g[m]["observed_all_case_rate"]) for _, m in method_names[5:])],
            k + " baseline")
    for n, m in (("GPC", "gain_per_cost"), ("H2", "receding_horizon_2"), ("H3", "receding_horizon_3")):
        v = sensitivity["first_choice_by_budget"][m]
        row([n, v["same_first"], v["low_dead_end"], v["same_first_and_viable_high"],
             v["high_completed_among_low_dead_end"]], n + " budget")
    for n, k in (("GPC--H3", "gain_per_cost__receding_horizon_3"),
                 ("H2--H3", "receding_horizon_2__receding_horizon_3")):
        v, e = metrics["paired"][k], sensitivity["comparisons"][k]["exact"]
        for label, x, y, z in (("Completion", "completion_difference_pp", "completion", "completion_95_pp"),
                               ("First loss", "first_dead_end_difference_pp", "first_dead_end", "first_dead_end_95_pp")):
            interval = lambda xs: "[" + ", ".join(map(fmt, xs)) + "]"
            row([n, label, fmt(v["all"][x]), interval(v["bootstrap"][y]["percentile_95_pp"]),
                 interval(e[z])], n + " " + label)
    abstract = source.split(r"\begin{abstract}", 1)[1].split(r"\keywords", 1)[0].strip().replace(r"\%", "%")
    require(len(abstract) <= 700 and abstract, "Abstract character limit")
    title = "When Do Simple Heuristics Suffice? An Exact-Oracle Analysis of Planning Failures in Robotic Visual Inspection"
    displayed_title = re.search(r"\\title\{([^}]+)\}", source).group(1)
    normalized_title = " ".join(displayed_title.replace(r"\\", " ").split())
    require(normalized_title == title and "pdftitle={" + title + "}" in source,
            "Approved title mismatch")
    keys = set(re.findall(r"\\bibitem\{([^}]+)\}", source))
    cites = {k.strip() for group in re.findall(r"\\cite\{([^}]+)\}", source)
             for k in group.split(",")}
    require(keys == cites and len(keys) == 11, "v1.5.0 bibliography mismatch")
    keywords = re.search(r"\\keywords\{([^}]+)\}", source).group(1)
    require(keywords == r"Robotic visual inspection \and Budget-constrained planning \and Heuristic search \and Exact feasibility oracle \and Dead-end analysis", "Keywords mismatch")
    require(source.splitlines()[0] == "% Version 1.5.1", "Version mismatch")
    require(not re.search(r"\\section\{Reproducibility\}|SHA-256|Git blob|retained manifests", source),
            "Repository-specific provenance leaked into manuscript")
    require("Python 3.12.3" in source and r"\texttt{random.Random}" in source and "seeded with 20261125" in source
            and "seed 20261207" in source, "Missing computational reproducibility parameters")
    print("PASS: v1.5.0 tables, title, abstract and 11 reference keys", flush=True)


def build(out):
    check_build_inputs(ROOT)
    build_dir = out / "build"
    build_dir.mkdir()
    for name in (SOURCE, "llncs.cls", "figures/planning-effort.pdf"):
        dest = build_dir / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, dest)
    run(["latexmk", "-pdflua", "-interaction=nonstopmode", "-halt-on-error",
         SOURCE], cwd=build_dir, log=out / "latexmk.log")
    stem = Path(SOURCE).stem
    log = (build_dir / (stem + ".log")).read_text(errors="replace")
    require(not re.search(r"Overfull \\[hv]box|undefined references|undefined citations|Citation .* undefined|Reference .* undefined", log),
            "Unresolved citation/reference or overfull box")
    pdf = build_dir / (stem + ".pdf")
    info = run(["pdfinfo", pdf], log=out / "pdfinfo.txt").decode(errors="replace")
    text = run(["pdftotext", "-layout", pdf, "-"], log=out / "pdf-text.txt").decode(errors="replace")
    require("Mizutani" in text and "24.57" in text and "452.11" in text and
            "When Do Simple Heuristics Suffice?" in info,
            "PDF content check")
    pages = text.split("\f")
    figure_pages = [i for i, page in enumerate(pages)
                    if re.search(r"Fig\.\s*1\.\s*Planning-effort distributions", page)]
    reference_pages = [i for i, page in enumerate(pages)
                       if re.search(r"(?m)^\s*References\s*$", page)]
    require(len(figure_pages) == 1 and len(reference_pages) == 1
            and figure_pages[0] <= reference_pages[0],
            "Results figure is missing or follows the bibliography")
    if figure_pages[0] == reference_pages[0]:
        page = pages[figure_pages[0]]
        require(re.search(r"Fig\.\s*1\.\s*Planning-effort distributions", page).start()
                < re.search(r"(?m)^\s*References\s*$", page).start(),
                "Results figure follows references on the same page")
    print("PASS: Results figure precedes bibliography", flush=True)
    run(["pdfdetach", "-list", pdf], log=out / "pdf-attachments.txt")
    require((out / "pdf-attachments.txt").read_text().startswith("0 embedded files"),
            "Unexpected PDF attachments")
    shutil.copyfile(pdf, out / "MSC-RVI-P01.pdf")
    committed = run(["pdftotext", "-layout", ROOT / "MSC-RVI-P01.pdf", "-"]).decode("utf-8", errors="replace")
    require(committed.split() == text.split(), "Committed PDF text differs from clean build")
    print("PASS: clean LNCS build and content checks; visual inspection still required",
          flush=True)


def check_revision_receipts(root, generated):
    """Check permanent E2/E4 manifests and byte-identical regenerated results."""
    for stage, names in (
        ("e2", ("cases.json", "prefixes.json", "summary.json")),
        ("e4", ("metrics.json",)),
        ("e4b", ("sensitivity.json",)),
    ):
        directory = root / stage
        expected = set(names) | ({"PROVENANCE.txt"} if stage != "e2" else set())
        entries = {}
        for line in (directory / "SHA256SUMS").read_text().splitlines():
            digest, name = line.split()
            require(name not in entries and name in expected, "Revision manifest entry")
            entries[name] = digest
        require(set(entries) == expected, "Revision manifest membership")
        require({p.name for p in directory.iterdir()} ==
                set(names) | {"PROVENANCE.txt", "SHA256SUMS"}, "Revision receipt membership")
        for name, digest in entries.items():
            require(sha(directory / name) == digest, "Revision receipt checksum: " + name)
        for name in names:
            require(sha(generated / name) == entries[name],
                    "Revision result differs from retained evidence: " + name)
    print("PASS: E2/E4/E4b permanent evidence and byte-identical reproduction", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--population", type=Path, default=R05_LOCAL,
                        help="Exact R05 ZIP; defaults to archived r05.zip")
    parser.add_argument("--archive", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--build", action="store_true")
    args = parser.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    check_evidence_manifest(EVIDENCE.parent)
    population = args.population.resolve(strict=True)
    archive = args.archive.resolve(strict=True) if args.archive else out / "r06-input.json"
    if not args.archive:
        archive.write_bytes(run(["git", "-C", ROOT, "show", f"{REV}:{ARCHIVE}"]))
    require(sha(population) == R05_SHA256, "R05 SHA-256 mismatch")
    print(f"Python: {sys.version}", flush=True)
    run([sys.executable, EVIDENCE / SCRIPTS[0], "--archive", archive, "--out",
         out / "r06-report.json"], log=out / "r06-test.log")
    run([sys.executable, EVIDENCE / SCRIPTS[1], "--population", population,
         "--archive", archive, "--out", out / "first-action-diagnosis.json"],
         log=out / "first-action-test.log")
    read = lambda p: json.loads(p.read_text())
    summary = read(out / "r06-report.json")
    diagnosis = read(out / "first-action-diagnosis.json")
    compare(summary, read(EVIDENCE / "r06-report.json"))
    expected = read(EVIDENCE / "first-action-diagnosis-v1.2.0.json")
    require(diagnosis["evidence_mode"] == "full_archive", "Not full archive mode")
    expected["evidence_mode"] = "full_archive"
    compare(diagnosis, expected)
    check_labels(population)
    historical = run(["git", "-C", ROOT, "show",
                      "c2b3efe8438b918659ad6908d633d4e242daaedc:manuscripts/MSC-RVI-P01/icaisc/main.tex"]).decode("utf-8")
    check_tables(summary, diagnosis, historical)
    print("PASS: raw R06 and original R05, all reference aggregates and labels", flush=True)
    run([sys.executable, EVIDENCE.parent / "revision-v1.5.0/analyze.py",
         "--population", population, "--archive", archive, "--out",
         out / "revision-v1.5.0"], log=out / "prefix-analysis.log")
    print((out / "prefix-analysis.log").read_text(), flush=True)
    run([sys.executable, EVIDENCE.parent / "revision-v1.5.0/metrics.py",
         "--population", population, "--archive", archive, "--prefix-results",
         out / "revision-v1.5.0", "--out", out / "revision-v1.5.0/metrics.json"],
        log=out / "revision-metrics.log")
    print((out / "revision-metrics.log").read_text(), flush=True)
    run([sys.executable, EVIDENCE.parent / "revision-v1.5.0/sensitivity.py",
         "--population", population, "--archive", archive, "--prefix-results",
         out / "revision-v1.5.0", "--metrics", out / "revision-v1.5.0/metrics.json",
         "--out", out / "revision-v1.5.0/sensitivity.json"], log=out / "sensitivity.log")
    print((out / "sensitivity.log").read_text(), flush=True)
    check_revision_receipts(EVIDENCE.parent / "revision-v1.5.0",
                            out / "revision-v1.5.0")
    check_v150_tables(read(out / "revision-v1.5.0/summary.json"),
                      read(out / "revision-v1.5.0/metrics.json"),
                      read(out / "revision-v1.5.0/sensitivity.json"))
    if args.build:
        build(out)
    files = [(ROOT / n, f"source/{n}") for n in INPUTS]
    files += [(EVIDENCE / n, f"evidence/{n}") for n in (*SCRIPTS, LABELS,
              "r06-report.json", "first-action-diagnosis-v1.2.0.json")]
    files += [(EVIDENCE.parent / "SHA256SUMS", "evidence/SHA256SUMS"),
              (population, "input/r05.zip"), (archive, "input/r06.json")]
    files += [(p, f"output/{p.name}") for p in sorted(out.iterdir()) if p.is_file()]
    (out / "SHA256SUMS.txt").write_text("".join(f"{sha(p)}  {n}\n" for p, n in files))
    print("PASS: verification completed; consult logs and visual check", flush=True)


if __name__ == "__main__":
    try:
        main()
    except (OSError, RuntimeError, ValueError, KeyError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        sys.exit(1)
