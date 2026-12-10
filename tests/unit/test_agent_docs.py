"""Independent negative and positive regressions for the agent document audit."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from scripts.check_agent_docs import (
    inspect_agent_structure,
    REQUIRED_RULES,
    inspect_user_text,
    inspect_links,
    inspect_nav_coverage,
    published_markdown,
    inspect_version,
)


class AgentDocsAuditTests(unittest.TestCase):
    def test_local_target_and_external_link_pass(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "docs").mkdir()
            (root / "docs" / "guide.md").write_text("Guide", encoding="utf-8")
            (root / "README.md").write_text(
                "[Guide](docs/guide.md#part) [Upstream](https://example.org/a)",
                encoding="utf-8",
            )
            self.assertEqual(inspect_links(root, ("README.md",)), [])

    def test_published_readme_alias_maps_to_canonical_source(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "index.md").write_text(
                "[Full README](project-readme.md)", encoding="utf-8"
            )
            original = root / "README.md"
            original.write_text("# Project", encoding="utf-8")
            self.assertEqual(inspect_links(root, ("index.md",)), [])
            original.unlink()
            issues = inspect_links(root, ("index.md",))
            self.assertEqual(len(issues), 1)
            self.assertIn("missing link target", issues[0])

    def test_missing_local_target_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text(
                "[Missing](docs/absent.md)", encoding="utf-8"
            )
            issues = inspect_links(root, ("README.md",))
            self.assertEqual(len(issues), 1)
            self.assertIn("missing link target", issues[0])

    def test_link_escape_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text(
                "[Outside](../outside.md)", encoding="utf-8"
            )
            issues = inspect_links(root, ("README.md",))
            self.assertEqual(len(issues), 1)
            self.assertIn("escapes repository", issues[0])

    def test_new_markdown_sources_are_audited(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            directory = root / "docs" / "g1-reference"
            directory.mkdir(parents=True)
            source = directory / "legacy-programs.md"
            source.write_text("[RoboMVP](robomvp.md)", encoding="utf-8")
            pages = published_markdown(root)
            self.assertIn("docs/g1-reference/legacy-programs.md", pages)
            issues = inspect_links(root, pages)
            self.assertTrue(any("robomvp.md" in item for item in issues))
            (directory / "robomvp.md").write_text("# RoboMVP", encoding="utf-8")
            self.assertEqual(inspect_links(root, published_markdown(root)), [])

    def test_missing_navigation_entry_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            directory = root / "docs" / "g1-reference"
            directory.mkdir(parents=True)
            (directory / "legacy-programs.md").write_text("# Legacy", encoding="utf-8")
            (root / "website").mkdir()
            (root / "website" / "content").mkdir()
            (root / "website" / "content" / "index.md").write_text("# Home", encoding="utf-8")
            (directory / "legacy-programs.md").write_text("# Legacy", encoding="utf-8")
            (root / "website" / "public-sources.txt").write_text(
                "website/content/index.md | index.md\n"
                "docs/g1-reference/legacy-programs.md | docs/g1-reference/legacy-programs.md\n",
                encoding="utf-8",
            )
            config = root / "mkdocs.yml"
            config.write_text("nav:\n  - Home: index.md\n", encoding="utf-8")
            issues = inspect_nav_coverage(root)
            self.assertEqual(len(issues), 1)
            self.assertIn("legacy-programs.md", issues[0])
            config.write_text(
                "nav:\n  - Home: index.md\n  - Legacy: docs/g1-reference/legacy-programs.md\n",
                encoding="utf-8",
            )
            self.assertEqual(inspect_nav_coverage(root), [])

    def test_version_consistency_and_mismatch(self):
        project = '[project]\nname = "arc-rvi"\nversion = "1.22.2"\n'
        state = "repository:\n  software_version: 1.22.2\n"
        self.assertEqual(inspect_version(project, state), [])
        failures = inspect_version(
            project, state.replace("1.22.2", "1.22.0")
        )
        self.assertEqual(len(failures), 1)
        self.assertIn("differs", failures[0])

    def test_agent_contracts_accept_flexible_layout(self):
        contracts = "\n".join(f"- {rule}" for rule in REQUIRED_RULES)
        layouts = (
            contracts,
            "## Workflow\n" + contracts + "\n## Notes\n## Science\n",
            "### Krok 3. Work\n" + contracts + "\n### Krok 1. Start\n",
            contracts + "\n" + ("Additional guidance.\n" * 2500),
        )
        for content in layouts:
            with self.subTest(lines=len(content.splitlines())):
                self.assertEqual(inspect_agent_structure(content), [])

    def test_missing_essential_contract_remains_rejected(self):
        for required in REQUIRED_RULES:
            with self.subTest(contract=required):
                content = "\n".join(
                    rule for rule in REQUIRED_RULES if rule != required
                )
                self.assertEqual(
                    inspect_agent_structure(content),
                    [f"AGENTS.md: missing required contract: {required}"],
                )

    def test_empty_agent_document_is_rejected(self):
        self.assertTrue(inspect_agent_structure(""))

    def test_shared_account_comment_review_is_documented(self):
        root = Path(__file__).resolve().parents[2]
        sources = (
            "AGENTS.md",
            "docs/development/agent-workflow.md",
            "docs/development/testing.md",
            "docs/website.md",
        )
        for name in sources:
            with self.subTest(path=name):
                content = (root / name).read_text(encoding="utf-8")
                self.assertIn("COMMENTED", content)
                self.assertIn("APPROVED", content)
                self.assertIn("SHA", content)
        policy = (root / "docs/development/testing.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("TECHNICAL_REVIEW_PASS", policy)
        self.assertIn("GITHUB_APPROVED", policy)
        self.assertIn("stale SHA", policy)

    def test_user_document_rejects_typographic_dashes(self):
        self.assertEqual(inspect_user_text("Plain text - OK"), [])
        self.assertTrue(inspect_user_text("Unwanted \u2014 separator"))
        self.assertTrue(inspect_user_text("Unwanted \u2013 separator"))


if __name__ == "__main__":
    unittest.main()
