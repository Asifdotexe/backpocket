"""Unit tests for the --research and --paper flags in backpocket init."""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from backpocket.cli import main


class TestResearchInit(unittest.TestCase):
    """Verify research repository and paper skeleton scaffolding."""

    def _run_cli(self, cwd: Path, argv: list[str]) -> int:
        prev_cwd = Path.cwd()
        os.chdir(cwd)
        try:
            return main(argv)
        finally:
            os.chdir(prev_cwd)

    def test_research_root_scaffold(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            code = self._run_cli(root, ["init", "proof-of-paper", "--research"])
            self.assertEqual(code, 0)

            self.assertTrue((root / "pyproject.toml").is_file())
            self.assertTrue((root / ".pre-commit-config.yaml").is_file())
            self.assertTrue((root / ".gitignore").is_file())
            self.assertTrue((root / "shared" / "seed.py").is_file())
            self.assertTrue((root / "data" / ".gitignore").is_file())
            self.assertTrue((root / "papers" / ".gitkeep").is_file())
            self.assertFalse((root / "src").exists())

            pyproject_text = (root / "pyproject.toml").read_text(encoding="utf-8")
            self.assertIn("line-length = 120", pyproject_text)
            self.assertIn("[project.optional-dependencies]", pyproject_text)
            self.assertIn("numpy", pyproject_text)

            readme_text = (root / "README.md").read_text(encoding="utf-8")
            self.assertIn("## Master Benchmark Index", readme_text)

    def test_research_with_paper_flag(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            code = self._run_cli(
                root, ["init", "--research", "--paper", "2023-dlinear"]
            )
            self.assertEqual(code, 0)

            paper_dir = root / "papers" / "2023-dlinear"
            expected_files = [
                paper_dir / "paper" / ".gitkeep",
                paper_dir / "paper" / ".gitignore",
                paper_dir / "notes" / "summary.md",
                paper_dir / "src" / "data.py",
                paper_dir / "src" / "model.py",
                paper_dir / "src" / "train.py",
                paper_dir / "src" / "eval.py",
                paper_dir / "src" / "extensions" / "__init__.py",
                paper_dir / "tests" / "test_smoke.py",
                paper_dir / "README.md",
            ]
            for path in expected_files:
                self.assertTrue(path.is_file(), f"Missing expected artifact: {path}")

            paper_readme = (paper_dir / "README.md").read_text(encoding="utf-8")
            for heading in (
                "## 1. Paper Metadata",
                "## 2. Benchmark Comparison Table",
                "## 3. Unstated Details Log",
                "## 4. Extension Takeaway",
            ):
                self.assertIn(heading, paper_readme)

            ruff_exe = Path(sys.executable).parent / "ruff.exe"
            if not ruff_exe.exists():
                ruff_exe = Path(sys.executable).parent / "ruff"
            if ruff_exe.exists():
                check = subprocess.run(
                    [str(ruff_exe), "check", "."],
                    cwd=root,
                    capture_output=True,
                    text=True,
                    check=False,
                )
                self.assertEqual(check.returncode, 0, check.stdout + check.stderr)
                fmt = subprocess.run(
                    [str(ruff_exe), "format", "--check", "."],
                    cwd=root,
                    capture_output=True,
                    text=True,
                    check=False,
                )
                self.assertEqual(fmt.returncode, 0, fmt.stdout + fmt.stderr)

    def test_positional_year_slug_detection_and_additive_safety(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text(
                "# Custom Existing README\n", encoding="utf-8"
            )

            code = self._run_cli(root, ["init", "2021-tabnet", "--research"])
            self.assertEqual(code, 0)
            self.assertTrue(
                (root / "papers" / "2021-tabnet" / "src" / "model.py").is_file()
            )
            self.assertEqual(
                (root / "README.md").read_text(encoding="utf-8"),
                "# Custom Existing README\n",
            )


if __name__ == "__main__":
    unittest.main()
