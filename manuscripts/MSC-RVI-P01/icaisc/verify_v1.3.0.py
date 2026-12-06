#!/usr/bin/env python3
"""Verify the frozen R05/R06 data, manuscript tables and optional LNCS build.

Read-only with respect to the repository. No scene generation or policy replay.
Outputs, logs and optional controlled-delivery ZIP are written outside the repo.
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

ROOT = Path(__file__).resolve().parent
VERSION = "1.3.0"
SOURCE = f"MSC-RVI-P01_draft_v{VERSION}.tex"
REV = "f2278a3d98b3788772fde7071f3ad6ccd873a060"
ARCHIVE = "research/evidence/p01/rvi-r03-r06/rvi_r06_results.json"
LABELS = "oracle-first-action-labels-v1.3.0.tsv"
LABEL_HASH = "5f92006f883777f8f50b6920bbe4aee1126cf0d508c20866d83d7cb5b9d27e0c"
SCRIPTS = ("test_rvi_r06_v1.0.0.py", "audit_first_actions_v1.2.0.py")
INPUTS = (SOURCE, "llncs.cls", "LNCS-LICENSE.md",
          "figures/planning-effort-v1.2.0.pdf", "r06-report.json",
          "first-action-diagnosis-v1.2.0.json", LABELS, *SCRIPTS,
          "verify_v1.3.0.py")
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
    snapshot = ROOT / LABELS
    require(sha(snapshot) == LABEL_HASH and snapshot.read_bytes() == labels.encode("ascii"),
            "Frozen first-action snapshot differs from verified R05")


def check_tables(summary, diagnosis):
    source = (ROOT / SOURCE).read_text()
    sections = re.findall(r"\\begin\{tabular\}\{[^}]*\}(.*?)\\end\{tabular\}",
                          source, re.S)
    # The figure uses @{} column specifiers; inspect figure rows separately.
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
    require("Internal review draft" not in source and "pdfauthor={Anonymous}" in source,
            "Visible revision or author metadata")
    keys = set(re.findall(r"\\bibitem\{([^}]+)\}", source))
    cites = {k.strip() for group in re.findall(r"\\cite\{([^}]+)\}", source)
             for k in group.split(",")}
    require(keys == cites and len(keys) == 8, "Bibliography mismatch")
    print("PASS: tables 1-3, Figure 2 and 8 reference keys", flush=True)


def build(out):
    build_dir = out / "build"
    build_dir.mkdir()
    for name in (SOURCE, "llncs.cls", "figures/planning-effort-v1.2.0.pdf"):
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
    require(re.search(r"(?m)^Author:\s+Anonymous\s*$", info) is not None,
            "Unexpected PDF author")
    for needle in ("MatPomGit", "msc-rvi", "Internal review draft", "v1.3.0",
                   "Affiliation withheld for review"):
        require(needle.casefold() not in (info + text).casefold(), f"PDF identity marker: {needle}")
    require("Mizutani" in text and "24.57" in text and "452.11" in text,
            "PDF content check")
    run(["pdfdetach", "-list", pdf], log=out / "pdf-attachments.txt")
    require((out / "pdf-attachments.txt").read_text().startswith("0 embedded files"),
            "Unexpected PDF attachments")
    shutil.copyfile(pdf, out / pdf.name)
    print("PASS: clean LNCS build and direct identifier checks; visual inspection still required",
          flush=True)


def controlled_package(out, population, archive):
    # This package contains exact provenance and is INTERNAL, not anonymous.
    name = out / "MSC-RVI-P01-v1.3.0-INTERNAL-verification.zip"
    members = [(ROOT / p, p) for p in INPUTS]
    members += [(population, "inputs/r05.zip"), (archive, "inputs/r06.json")]
    manifest = "".join(f"{sha(p)}  {n}\n" for p, n in members)
    readme = ("INTERNAL VERIFICATION PACKAGE; NOT FOR ANONYMOUS DISTRIBUTION.\n"
              "Run: python3 verify_v1.3.0.py --population inputs/r05.zip "
              "--archive inputs/r06.json --out /tmp/rvi-verification --build\n"
              "Python 3.11+ standard library; optional latexmk, LuaLaTeX, Poppler.\n"
              "No new simulations. The originals are hash-checked. Keep this archive private.\n")
    with zipfile.ZipFile(name, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for path, dest in members:
            z.write(path, dest)
        z.writestr("SHA256SUMS", manifest)
        z.writestr("README-INTERNAL.txt", readme)
    print("PASS: internal verification ZIP created; external anonymous delivery NOT authorized",
          flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--population", type=Path, required=True)
    parser.add_argument("--archive", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--build", action="store_true")
    parser.add_argument("--pack", action="store_true")
    args = parser.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    population = args.population.resolve(strict=True)
    archive = args.archive.resolve(strict=True) if args.archive else out / "r06-input.json"
    if not args.archive:
        archive.write_bytes(run(["git", "-C", ROOT, "show", f"{REV}:{ARCHIVE}"]))
    print(f"Python: {sys.version}", flush=True)
    run([sys.executable, ROOT / SCRIPTS[0], "--archive", archive, "--out",
         out / "r06-report.json"], log=out / "r06-test.log")
    run([sys.executable, ROOT / SCRIPTS[1], "--population", population,
         "--archive", archive, "--out", out / "first-action-diagnosis.json"],
         log=out / "first-action-test.log")
    read = lambda p: json.loads(p.read_text())
    summary = read(out / "r06-report.json")
    diagnosis = read(out / "first-action-diagnosis.json")
    compare(summary, read(ROOT / "r06-report.json"))
    expected = read(ROOT / "first-action-diagnosis-v1.2.0.json")
    require(diagnosis["evidence_mode"] == "full_archive", "Not full archive mode")
    expected["evidence_mode"] = "full_archive"
    compare(diagnosis, expected)
    check_labels(population)
    check_tables(summary, diagnosis)
    print("PASS: raw R06 and original R05, all reference aggregates and labels", flush=True)
    if args.build:
        build(out)
    if args.pack:
        controlled_package(out, population, archive)
    files = [(ROOT / n, f"source/{n}") for n in INPUTS]
    files += [(population, "input/r05.zip"), (archive, "input/r06.json")]
    files += [(p, f"output/{p.name}") for p in sorted(out.iterdir()) if p.is_file()]
    (out / "SHA256SUMS.txt").write_text("".join(f"{sha(p)}  {n}\n" for p, n in files))
    print("PASS: verification completed; consult logs and visual/author gates", flush=True)


if __name__ == "__main__":
    try:
        main()
    except (OSError, RuntimeError, ValueError, KeyError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        sys.exit(1)
