"""Regression checks for the canonical ICAISC evidence verifier."""
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
MANUSCRIPT = ROOT / "manuscripts/MSC-RVI-P01/icaisc"
EVIDENCE = ROOT / "research/evidence/p01/icaisc"
SPEC = importlib.util.spec_from_file_location("icaisc_verify", MANUSCRIPT / "scripts/verify.py")
verify = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(verify)


class ICAISCVerificationTests(unittest.TestCase):
    def setUp(self):
        revision = EVIDENCE / "revision-v1.5.0"
        self.prefix = json.loads((revision / "e2/summary.json").read_text())
        self.metrics = json.loads((revision / "e4/metrics.json").read_text())
        self.sensitivity = json.loads((revision / "e4b/sensitivity.json").read_text())

    def test_reference_tables(self):
        verify.check_v150_tables(self.prefix, self.metrics, self.sensitivity)

    def test_changed_aggregate_rejected(self):
        changed = copy.deepcopy(self.metrics)
        changed["effort_checks"]["gain_per_cost"]["all"]["mean"] += 1
        with self.assertRaisesRegex(ValueError, "v1.5.0 table mismatch"):
            verify.check_v150_tables(self.prefix, changed, self.sensitivity)

    def test_changed_table_rejected(self):
        source = (MANUSCRIPT / "main.tex").read_text()
        changed = source.replace("24.57", "99.99")
        self.assertNotEqual(source, changed)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "main.tex").write_text(changed)
            with patch.object(verify, "ROOT", root):
                with self.assertRaisesRegex(ValueError, "v1.5.0 table mismatch"):
                    verify.check_v150_tables(self.prefix, self.metrics, self.sensitivity)

    def test_missing_figure_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ("main.tex", "llncs.cls"):
                (root / name).write_text("nonempty")
            with self.assertRaisesRegex(ValueError, "Missing build input: figures"):
                verify.check_build_inputs(root)

    def test_reference_manifest(self):
        verify.check_evidence_manifest(EVIDENCE)

    def test_changed_evidence_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            history = root / "history"
            history.mkdir()
            rows = []
            for i in range(25):
                name = f"history/{i}.txt"
                (root / name).write_bytes(b"original")
                rows.append(f"{hashlib.sha256(b'original').hexdigest()}  {name}\n")
            (root / "SHA256SUMS").write_text("".join(rows))
            verify.check_evidence_manifest(root)
            (history / "0.txt").write_bytes(b"modified")
            with self.assertRaisesRegex(ValueError, "Evidence SHA-256 mismatch"):
                verify.check_evidence_manifest(root)
            (history / "0.txt").unlink()
            with self.assertRaisesRegex(ValueError, "membership mismatch"):
                verify.check_evidence_manifest(root)


if __name__ == "__main__":
    unittest.main()
