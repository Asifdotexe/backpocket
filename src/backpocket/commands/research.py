"""
Research repository and paper reproduction scaffolding helpers.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from backpocket.commands.init import ProjectScaffolder


def scaffold_research_root(
    scaffolder: ProjectScaffolder, paper_slug: str | None = None
) -> None:
    """Scaffold the root research repository layout, tooling, and shared utilities.

    :param scaffolder: Active ProjectScaffolder instance.
    :param paper_slug: Optional initial paper slug to include in optional-dependencies.
    """
    extra_name = (
        paper_slug.split("-", 1)[-1].replace("-", "_") if paper_slug else "tabnet"
    )
    extra_block = (
        f'# {extra_name} = ["torch>=2.2"]\n'
        if paper_slug
        else '# tabnet = ["torch>=2.2", "scikit-learn>=1.4"]\n'
    )

    pyproject = (
        f"[project]\n"
        f'name = "{scaffolder.package_slug}"\n'
        f'version = "0.1.0"\n'
        f'description = "Reproducible paper implementations for {scaffolder.project_name}"\n'
        f'readme = "README.md"\n'
        f'requires-python = ">=3.12"\n'
        f"dependencies = [\n"
        f'    "numpy>=1.26",\n'
        f'    "scipy>=1.12",\n'
        f'    "matplotlib>=3.8",\n'
        f"]\n\n"
        f"[project.optional-dependencies]\n"
        f"{extra_block}\n"
        f"[dependency-groups]\n"
        f"dev = [\n"
        f'    "ruff>=0.16.9",\n'
        f'    "pytest>=8.0.0",\n'
        f'    "prek>=0.2.0",\n'
        f"]\n\n"
        f"[tool.ruff]\n"
        f"line-length = 120\n"
        f'target-version = "py312"\n\n'
        f"[tool.ruff.lint]\n"
        f'select = ["E", "F", "I", "W", "UP"]\n\n'
        f"[tool.pytest.ini_options]\n"
        f'pythonpath = ["."]\n'
    )

    pre_commit = (
        "repos:\n"
        "  - repo: https://github.com/pre-commit/pre-commit-hooks\n"
        "    rev: v5.0.0\n"
        "    hooks:\n"
        "      - id: trailing-whitespace\n"
        "      - id: end-of-file-fixer\n"
        "      - id: check-yaml\n"
        "      - id: check-added-large-files\n"
        "        args: ['--maxkb=1024']\n\n"
        "  - repo: local\n"
        "    hooks:\n"
        "      - id: ruff-check\n"
        "        name: ruff check\n"
        "        entry: uv run --no-sync ruff check\n"
        "        language: system\n"
        "        types: [python]\n\n"
        "      - id: ruff-format\n"
        "        name: ruff format\n"
        "        entry: uv run --no-sync ruff format --check\n"
        "        language: system\n"
        "        types: [python]\n"
    )

    gitignore = (
        "# Environments & caches\n"
        ".venv/\n"
        "__pycache__/\n"
        "*.py[cod]\n"
        ".pytest_cache/\n"
        ".ruff_cache/\n\n"
        "# Datasets & checkpoints (zero committed datasets)\n"
        "data/\n"
        "*.pt\n"
        "*.pth\n"
        "*.ckpt\n"
        "*.safetensors\n\n"
        "# Copyright-restricted paper PDFs\n"
        "papers/*/paper/*.pdf\n"
    )

    ci_workflow = (
        "name: CI\n\n"
        "on:\n"
        "  push:\n"
        "    branches: [main, master]\n"
        "  pull_request:\n"
        "    branches: [main, master]\n\n"
        "jobs:\n"
        "  verify:\n"
        "    runs-on: ubuntu-latest\n"
        "    steps:\n"
        "      - uses: actions/checkout@v4\n"
        "      - name: Install uv\n"
        "        uses: astral-sh/setup-uv@v3\n"
        "        with:\n"
        "          enable-cache: true\n"
        "      - name: Set up Python\n"
        "        run: uv python install 3.12\n"
        "      - name: Sync dependencies\n"
        "        run: uv sync\n"
        "      - name: Run linter and formatter checks\n"
        "        run: |\n"
        "          uv run ruff check .\n"
        "          uv run ruff format --check .\n"
        "      - name: Run smoke tests\n"
        "        run: uv run pytest\n"
    )

    readme = (
        f"# {scaffolder.project_name}\n\n"
        f"Reproducible paper implementations following strict engineering and reproducibility standards.\n\n"
        f"## Environment Setup\n\n"
        f"```bash\n"
        f"# Create and sync the single root .venv via uv\n"
        f"uv sync\n\n"
        f"# Run linting and formatting checks\n"
        f"prek run --all-files\n\n"
        f"# Run smoke tests\n"
        f"uv run pytest\n"
        f"```\n\n"
        f"## Master Benchmark Index\n\n"
        f"| Paper | Year | Dataset | Reported Metric | Reproduced Metric | Status |\n"
        f"| :--- | :--- | :--- | :--- | :--- | :--- |\n"
    )

    shared_init = (
        '"""Lightweight shared primitives across all paper reproductions."""\n'
    )

    shared_seed = (
        '"""Deterministic seeding utilities for reproducible experiments."""\n\n'
        "from __future__ import annotations\n\n"
        "import os\n"
        "import random\n\n"
        "import numpy as np\n\n\n"
        "def set_all_seeds(seed: int = 42) -> None:\n"
        '    """Initialize global RNG states across Python, NumPy, and PyTorch if installed.\n\n'
        "    :param seed: Deterministic integer seed applied prior to data splits or init.\n"
        '    """\n'
        "    random.seed(seed)\n"
        '    os.environ["PYTHONHASHSEED"] = str(seed)\n'
        "    np.random.seed(seed)\n\n"
        "    try:\n"
        "        import torch\n"
        "    except ImportError:\n"
        "        return\n\n"
        "    torch.manual_seed(seed)\n"
        "    if torch.cuda.is_available():\n"
        "        torch.cuda.manual_seed_all(seed)\n"
        '    if hasattr(torch.backends, "cudnn"):\n'
        "        torch.backends.cudnn.deterministic = True\n"
        "        torch.backends.cudnn.benchmark = False\n"
    )

    scaffolder.write_safe(".gitignore", gitignore)
    scaffolder.write_safe(".pre-commit-config.yaml", pre_commit)
    scaffolder.write_safe("pyproject.toml", pyproject)
    scaffolder.write_safe("README.md", readme)
    scaffolder.write_safe(".github/workflows/ci.yml", ci_workflow)
    scaffolder.write_safe("shared/__init__.py", shared_init)
    scaffolder.write_safe("shared/seed.py", shared_seed)
    scaffolder.scaffold_data()
    scaffolder.ensure_dir("papers", keep=True)


def scaffold_research_paper(scaffolder: ProjectScaffolder, raw_slug: str) -> str:
    """Scaffold the mandatory five-artifact skeleton under papers/YYYY-short-slug/.

    :param scaffolder: Active ProjectScaffolder instance.
    :param raw_slug: Paper directory slug (e.g., 2023-dlinear).
    """
    slug = (
        re.sub(
            r"[^a-z0-9-]", "", re.sub(r"[\s_]+", "-", raw_slug.strip().lower())
        ).strip("-")
        or "0000-paper"
    )
    paper_root = Path("papers") / slug

    scaffolder.ensure_dir(paper_root / "paper", keep=True)
    scaffolder.write_safe(paper_root / "paper/.gitignore", "*.pdf\n!.gitkeep\n")

    summary_md = (
        f"# {slug}: Paper Breakdown & Unstated Assumptions\n\n"
        "## 4-Question Breakdown\n\n"
        "1. **What problem does the paper solve, and why do prior approaches fall short?**\n"
        "   - TODO\n\n"
        "2. **What is the core architectural or algorithmic mechanism?**\n"
        "   - TODO\n\n"
        "3. **What are the primary empirical claims and benchmark results?**\n"
        "   - TODO\n\n"
        "4. **What are the key limitations, failure modes, or open questions?**\n"
        "   - TODO\n\n"
        "## Unstated Assumptions Log\n\n"
        "- TODO: Document hyperparameters, initialization schemes, or preprocessing details omitted from the paper.\n"
    )

    data_py = (
        f'"""Deterministic data download and preprocessing pipeline for {slug}."""\n\n'
        "from __future__ import annotations\n\n"
        "from pathlib import Path\n\n"
        "import numpy as np\n\n"
        "from shared.seed import set_all_seeds\n\n\n"
        "def load_dataset(data_dir: Path | None = None, seed: int = 42) -> tuple[np.ndarray, np.ndarray]:\n"
        '    """Load or generate deterministic inputs and targets per Section 3 of the paper.\n\n'
        "    :param data_dir: Optional local cache directory under root data/.\n"
        "    :param seed: Deterministic RNG seed.\n"
        '    """\n'
        "    set_all_seeds(seed)\n"
        "    _ = data_dir\n"
        "    rng = np.random.default_rng(seed)\n"
        "    features = rng.standard_normal((128, 16), dtype=np.float32)\n"
        "    targets = rng.standard_normal((128, 1), dtype=np.float32)\n"
        "    return features, targets\n"
    )

    model_py = (
        f'"""Faithful baseline model architecture for {slug}."""\n\n'
        "from __future__ import annotations\n\n"
        "import numpy as np\n\n\n"
        "class BaselineModel:\n"
        f'    """Faithful baseline implementation matching {slug} (Equation 1).\n\n'
        "    :param input_dim: Number of input features.\n"
        "    :param output_dim: Number of target outputs.\n"
        '    """\n\n'
        "    def __init__(self, input_dim: int, output_dim: int) -> None:\n"
        "        self.input_dim = input_dim\n"
        "        self.output_dim = output_dim\n"
        "        self.weights = np.zeros((input_dim, output_dim), dtype=np.float32)\n\n"
        "    def forward(self, inputs: np.ndarray) -> np.ndarray:\n"
        '        """Compute forward pass per Equation 1.\n\n'
        "        :param inputs: Input tensor of shape (batch_size, input_dim).\n"
        '        """\n'
        "        return inputs @ self.weights\n"
    )

    train_py = (
        f'"""Training loop and checkpointing for {slug}."""\n\n'
        "from __future__ import annotations\n\n"
        "from shared.seed import set_all_seeds\n\n\n"
        "def train(seed: int = 42) -> None:\n"
        '    """Run deterministic baseline training.\n\n'
        "    :param seed: Global RNG seed.\n"
        '    """\n'
        "    set_all_seeds(seed)\n"
        "    # TODO: Implement training loop and checkpointing.\n"
    )

    eval_py = (
        f'"""Metric evaluation against published tables for {slug}."""\n\n'
        "from __future__ import annotations\n\n"
        "from shared.seed import set_all_seeds\n\n\n"
        "def evaluate(seed: int = 42) -> dict[str, float]:\n"
        '    """Evaluate reproduced model against published paper metrics.\n\n'
        "    :param seed: Global RNG seed.\n"
        '    """\n'
        "    set_all_seeds(seed)\n"
        "    # TODO: Implement metric computation against Table 1.\n"
        "    return {}\n"
    )

    extensions_init = (
        f'"""Ablations, CPU profiling, and baseline comparisons for {slug}.\n\n'
        "Keep architectural tweaks isolated here rather than modifying src/model.py.\n"
        '"""\n'
    )

    test_smoke = (
        f'"""Fast CPU smoke tests for {slug}."""\n\n'
        "from __future__ import annotations\n\n"
        "import importlib.util\n"
        "from pathlib import Path\n\n"
        "import numpy as np\n\n"
        "from shared.seed import set_all_seeds\n\n\n"
        "def _load_model_module():\n"
        '    """Load the paper src/model.py module without cross-paper name collisions."""\n'
        '    model_path = Path(__file__).resolve().parents[1] / "src" / "model.py"\n'
        '    spec = importlib.util.spec_from_file_location("paper_model", model_path)\n'
        "    assert spec is not None and spec.loader is not None\n"
        "    module = importlib.util.module_from_spec(spec)\n"
        "    spec.loader.exec_module(module)\n"
        "    return module\n\n\n"
        "def test_seed_reproducibility() -> None:\n"
        '    """Verify shared.seed.set_all_seeds produces deterministic NumPy draws."""\n'
        "    set_all_seeds(42)\n"
        "    first = np.random.rand(4)\n"
        "    set_all_seeds(42)\n"
        "    second = np.random.rand(4)\n"
        "    assert np.allclose(first, second)\n\n\n"
        "def test_forward_shapes_across_batch_sizes() -> None:\n"
        '    """Verify BaselineModel preserves expected output shapes across batch sizes."""\n'
        "    model_mod = _load_model_module()\n"
        "    model = model_mod.BaselineModel(input_dim=16, output_dim=4)\n"
        "    for batch_size in (1, 8, 32):\n"
        "        inputs = np.ones((batch_size, 16), dtype=np.float32)\n"
        "        outputs = model.forward(inputs)\n"
        "        assert outputs.shape == (batch_size, 4)\n"
        "        assert not np.isnan(outputs).any()\n"
    )

    paper_readme = (
        f"# {slug}\n\n"
        "## 1. Paper Metadata\n\n"
        "- **Title:** TODO\n"
        "- **Authors:** TODO\n"
        f"- **Publication Year:** {slug[:4] if slug[:4].isdigit() else 'YYYY'}\n"
        "- **arXiv / Paper URL:** TODO\n"
        "- **Target Dataset(s):** TODO\n\n"
        "## 2. Benchmark Comparison Table\n\n"
        "| Dataset | Metric | Reported | Reproduced | Delta |\n"
        "| :--- | :--- | :--- | :--- | :--- |\n"
        "| TODO | TODO | - | - | - |\n\n"
        "- **Hardware Specs:** TODO (e.g., CPU / GPU model)\n"
        "- **Training Wall-Clock Time:** TODO\n\n"
        "## 3. Unstated Details Log\n\n"
        "- TODO: Document every hyperparameter, initialization scheme, or preprocessing step omitted from the paper.\n\n"
        "## 4. Extension Takeaway\n\n"
        "- TODO: Summarize one concrete finding from `src/extensions/` "
        "(e.g., CPU latency profile, ablation, or simpler baseline comparison).\n"
    )

    scaffolder.write_safe(paper_root / "notes/summary.md", summary_md)
    scaffolder.write_safe(paper_root / "src/__init__.py", "")
    scaffolder.write_safe(paper_root / "src/data.py", data_py)
    scaffolder.write_safe(paper_root / "src/model.py", model_py)
    scaffolder.write_safe(paper_root / "src/train.py", train_py)
    scaffolder.write_safe(paper_root / "src/eval.py", eval_py)
    scaffolder.write_safe(paper_root / "src/extensions/__init__.py", extensions_init)
    scaffolder.write_safe(paper_root / "tests/__init__.py", "")
    scaffolder.write_safe(paper_root / "tests/test_smoke.py", test_smoke)
    scaffolder.write_safe(paper_root / "README.md", paper_readme)

    return slug
