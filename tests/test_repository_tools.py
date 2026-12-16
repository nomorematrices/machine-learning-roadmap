import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_all_module_readmes_and_notebooks_exist() -> None:
    modules = sorted((ROOT / "modules").glob("[0-9][0-9]_*"))
    assert len(modules) == 12
    for module in modules:
        assert (module / "README.md").is_file()
        notebooks = list((module / "notebooks").glob("*.ipynb"))
        assert notebooks
        for path in notebooks:
            notebook = json.loads(path.read_text(encoding="utf-8"))
            assert notebook["nbformat"] == 4
            assert notebook["cells"]


def test_coverage_map_has_pdf_rows_for_all_modules() -> None:
    text = (ROOT / "docs" / "curriculum_map.md").read_text(encoding="utf-8")
    assert "| PDF |" in text
    for module_number in range(12):
        assert f"modules/{module_number:02d}_" in text


def test_validator_passes() -> None:
    result = subprocess.run(
        [sys.executable, "scripts/validate_repository.py"],
        cwd=ROOT,
        check=False,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr

