#!/usr/bin/env python3
"""Verify the v1.3.1 editorial patch using the unchanged v1.3.0 verifier."""
import importlib.util
import json
from pathlib import Path
import sys
import zipfile

ROOT = Path(__file__).resolve().parent
OLD = "Shuffle the eight indices once per family using the same generator; the first six form the nested six-view set."
NEW = ("Shuffle the eight indices once per family using the same generator; "
       "for a candidate count $n$, retain the indices $j<n$ in their shuffled order. "
       "Thus the six-view set contains the six originally generated radial views "
       "in the relative order inherited from the eight-view permutation.")


def main():
    spec = importlib.util.spec_from_file_location("verify_base", ROOT / "verify_v1.3.0.py")
    base = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(base)
    old_source = ROOT / base.SOURCE
    base.VERSION = "1.3.1"
    base.SOURCE = f"MSC-RVI-P01_draft_v{base.VERSION}.tex"
    expected = old_source.read_text().replace(
        "% Version 1.3.0; internal source revision only.",
        "% Version 1.3.1; internal source revision only.").replace(OLD, NEW)
    base.require(OLD in old_source.read_text() and
                 expected == (ROOT / base.SOURCE).read_text(),
                 "Unexpected v1.3.1 source changes")
    base.INPUTS = (base.SOURCE, *base.INPUTS[1:], "verify_v1.3.1.py")
    original_build = base.build
    original_labels = base.check_labels

    def labels(population):
        original_labels(population)
        with zipfile.ZipFile(population) as archive:
            rows = json.loads(archive.read("decision-population.json"))["rows"]
        groups = {}
        for row in rows:
            key = (row["family"], row["fov_deg"], row["central_obstacle"])
            groups.setdefault(key, {})[row["candidate_count"]] = row["cases"][0]["scene"]["route"]
        base.require(len(groups) == 32, "Expected 32 nested pairs")
        for group in groups.values():
            six, eight = group[6], group[8]
            base.require(len(six) == 6 and len(eight) == 8 and
                         [pose for pose in eight if pose in six] == six and
                         six != eight[:6], "Incorrect nested candidate ordering")
        print("PASS: 32 nested candidate pairs and exact editorial patch", flush=True)

    def build(out):
        original_build(out)
        info = (out / "pdfinfo.txt").read_text()
        text = (out / "pdf-text.txt").read_text()
        base.require("v1.3.1" not in info + text and "Pages:           13" in info,
                     "Visible revision or unexpected page count")

    base.check_labels = labels
    base.build = build
    if "--pack" in sys.argv:
        raise ValueError("Private packages are separate; use this verifier without --pack")
    base.main()


if __name__ == "__main__":
    try:
        main()
    except (OSError, RuntimeError, ValueError, KeyError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        sys.exit(1)
