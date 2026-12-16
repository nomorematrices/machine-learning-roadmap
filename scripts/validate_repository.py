"""Check required files, Python syntax, notebook JSON, links, and coverage."""

from __future__ import annotations

import argparse
import ast
import contextlib
import io
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md",
    "pyproject.toml",
    "docs/learning_path.md",
    "docs/curriculum_map.md",
    "docs/prerequisites.md",
    "docs/installation.md",
    "docs/source_notes.md",
    "docs/study_method.md",
    "docs/glossary.md",
    "docs/troubleshooting.md",
    "docs/prerequisite_graph.md",
    "progress/learning_tracker.md",
    "progress/CONTENT_COMPLETION.md",
    "assessments/module_tests/module_exams.md",
    "assessments/module_tests/module_exam_solutions.md",
    "extensions/financial_ml/README.md",
    "extensions/financial_ml/mastery.md",
    "extensions/financial_ml/lessons/lesson_01_data_and_validation.md",
    "extensions/financial_ml/lessons/lesson_02_portfolio_backtest.md",
    "extensions/financial_ml/lessons/lesson_03_uncertainty_drift.md",
    "tests/test_financial_ml.py",
]


def validate_python() -> list[str]:
    errors = []
    for path in ROOT.rglob("*.py"):
        if any(part in {".venv", ".git", "__pycache__"} for part in path.parts):
            continue
        try:
            ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        except (SyntaxError, UnicodeDecodeError) as error:
            errors.append(f"Python syntax: {path.relative_to(ROOT)}: {error}")
    return errors


def validate_notebooks() -> list[str]:
    errors = []
    for path in ROOT.rglob("*.ipynb"):
        try:
            notebook = json.loads(path.read_text(encoding="utf-8"))
            if notebook.get("nbformat") != 4 or not isinstance(
                notebook.get("cells"), list
            ):
                errors.append(f"Invalid notebook structure: {path.relative_to(ROOT)}")
            for cell in notebook.get("cells", []):
                if cell.get("cell_type") not in {"markdown", "code"}:
                    errors.append(
                        f"Unknown notebook cell type: {path.relative_to(ROOT)}"
                    )
                if not cell.get("id"):
                    errors.append(f"Notebook cell has no id: {path.relative_to(ROOT)}")
                if cell.get("cell_type") == "code":
                    source = cell.get("source", [])
                    code = "".join(source) if isinstance(source, list) else source
                    try:
                        compile(code, f"{path.relative_to(ROOT)}:cell", "exec")
                    except SyntaxError as error:
                        errors.append(
                            f"Notebook code syntax: {path.relative_to(ROOT)}: {error}"
                        )
        except (json.JSONDecodeError, OSError) as error:
            errors.append(f"Notebook: {path.relative_to(ROOT)}: {error}")
    return errors


def validate_links() -> list[str]:
    errors = []
    pattern = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    for path in ROOT.rglob("*.md"):
        if any(part in {".venv", ".git"} for part in path.parts):
            continue
        for target in pattern.findall(path.read_text(encoding="utf-8")):
            if target.startswith(("https://", "http://", "mailto:", "#")):
                continue
            relative = target.split("#", 1)[0]
            if not relative:
                continue
            resolved = (path.parent / relative).resolve()
            if not resolved.exists():
                errors.append(
                    f"Broken Markdown link in {path.relative_to(ROOT)}: {target}"
                )
    return errors


def validate_prerequisites() -> list[str]:
    """Check per-lesson dependency metadata, targets, graph index, and acyclicity."""
    errors: list[str] = []
    lessons = sorted((ROOT / "modules").glob("*/theory/*.md"))
    lessons += sorted((ROOT / "extensions/financial_ml/lessons").glob("*.md"))
    lesson_set = {path.resolve() for path in lessons}
    graph_path = ROOT / "docs/prerequisite_graph.md"
    graph_text = graph_path.read_text(encoding="utf-8") if graph_path.exists() else ""
    section = re.compile(
        r"## Điều hướng lộ trình học và prerequisite\s*(.*?)(?=\n## |\Z)",
        re.DOTALL,
    )
    link = re.compile(r"\[[^\]]+\]\(([^)]+\.md(?:#[^)]*)?)\)")
    edges: dict[Path, set[Path]] = {path.resolve(): set() for path in lessons}
    for lesson in lessons:
        resolved_lesson = lesson.resolve()
        text = lesson.read_text(encoding="utf-8")
        match = section.search(text)
        if not match:
            errors.append(
                f"Missing prerequisite navigation in {lesson.relative_to(ROOT)}"
            )
            continue
        block = match.group(1)
        required_labels = (
            "Bài học tiên quyết (Required prerequisite lessons)",
            "Khái niệm toán học liên quan (Related mathematical concepts)",
            "Khái niệm lập trình liên quan (Related programming concepts)",
            "Bài học nên học tiếp (Recommended next lessons)",
        )
        for label in required_labels:
            if f"**{label}:**" not in block:
                errors.append(f"Missing {label} in {lesson.relative_to(ROOT)}")
        required_line = re.search(
            r"\*\*Bài học tiên quyết \(Required prerequisite lessons\):\*\*(.*)",
            block,
        )
        if required_line:
            for target in link.findall(required_line.group(1)):
                target_path = (lesson.parent / target.split("#", 1)[0]).resolve()
                if target_path not in lesson_set:
                    errors.append(
                        f"Prerequisite is not a lesson in {lesson.relative_to(ROOT)}: {target}"
                    )
                else:
                    edges[resolved_lesson].add(target_path)
        relative_to_graph = Path("..") / lesson.relative_to(ROOT)
        if f"({relative_to_graph.as_posix()})" not in graph_text:
            errors.append(
                f"Lesson missing from prerequisite graph index: {lesson.relative_to(ROOT)}"
            )

    # Edges are stored lesson -> prerequisites; a cycle is a curriculum deadlock.
    visiting: set[Path] = set()
    visited: set[Path] = set()

    def visit(node: Path) -> None:
        if node in visiting:
            errors.append(f"Cycle in prerequisite graph at {node.relative_to(ROOT)}")
            return
        if node in visited:
            return
        visiting.add(node)
        for prerequisite in edges.get(node, set()):
            visit(prerequisite)
        visiting.remove(node)
        visited.add(node)

    for lesson_path in edges:
        visit(lesson_path)
    if not graph_text.startswith("# Lesson prerequisite graph"):
        errors.append("Missing or invalid docs/prerequisite_graph.md")
    return errors


def execute_notebooks() -> list[str]:
    """Execute standalone notebooks in-process, skipping declared optional stacks."""
    errors: list[str] = []
    sys.path.insert(0, str(ROOT))
    sys.path.insert(0, str(ROOT / "src"))
    os.environ.setdefault("MPLBACKEND", "Agg")
    os.environ.setdefault("MPLCONFIGDIR", "/tmp/ml-roadmap-matplotlib")
    for path in sorted(ROOT.rglob("*.ipynb")):
        if any(part in {".venv", ".git", "__pycache__"} for part in path.parts):
            continue
        try:
            notebook = json.loads(path.read_text(encoding="utf-8"))
            optional = notebook.get("metadata", {}).get("roadmap", {}).get(
                "optional_dependencies", []
            )
            if optional:
                continue
            namespace = {"__name__": "__notebook__"}
            for index, cell in enumerate(notebook.get("cells", []), start=1):
                if cell.get("cell_type") != "code":
                    continue
                source = cell.get("source", [])
                code = "".join(source) if isinstance(source, list) else source
                with contextlib.redirect_stdout(io.StringIO()):
                    exec(
                        compile(
                            code,
                            f"{path.relative_to(ROOT)}:cell {index}",
                            "exec",
                        ),
                        namespace,
                    )
        except Exception as error:  # report cell path and exception for learners
            errors.append(
                f"Notebook execution: {path.relative_to(ROOT)}: "
                f"{type(error).__name__}: {error!r}"
            )
    return errors


def validate_structure() -> list[str]:
    errors = [
        f"Missing required file: {item}"
        for item in REQUIRED
        if not (ROOT / item).is_file()
    ]
    modules = sorted((ROOT / "modules").glob("[0-9][0-9]_*"))
    if len(modules) != 12:
        errors.append(f"Expected 12 module directories; found {len(modules)}")
    for module in modules:
        required_module_content = (
            "README.md",
            "theory",
            "notebooks",
            "exercises",
            "solutions",
            "projects",
            "assessments",
            "assessments/mastery.md",
            "references.md",
        )
        for relative in required_module_content:
            if not (module / relative).exists():
                errors.append(f"Missing module content: {module.name}/{relative}")
    coverage = ROOT / "docs/curriculum_map.md"
    if coverage.exists():
        text = coverage.read_text(encoding="utf-8")
        mapped_rows = [
            line
            for line in text.splitlines()
            if line.startswith(("| PDF |", "| Requested |", "| Supplement |"))
        ]
        pdf_rows = [line for line in mapped_rows if line.startswith("| PDF |")]
        if len(pdf_rows) < 100:
            errors.append(
                "Curriculum map has fewer than 100 explicitly sourced PDF topic rows"
            )
        if not any(line.startswith("| Requested |") for line in mapped_rows):
            errors.append("Curriculum map must label topics added by the prompt")
        for row_number, row in enumerate(mapped_rows, start=1):
            cells = [cell.strip() for cell in row.strip("|").split("|")]
            if len(cells) != 6 or any(not cell for cell in cells):
                errors.append(
                    f"Coverage row {row_number} must map topic, lesson, "
                    "exercise, notebook/implementation, and assessment"
                )
                continue
            if not re.search(r"\]\(\.\./(?:modules|projects|extensions|docs|progress)/[^)]+\.md\)", cells[2]):
                errors.append(f"Coverage row {row_number} has no exact learning-location target")
            if not re.search(r"\]\(\.\./(?:modules|projects|extensions|assessments)/[^)]+\.md\)", cells[3]):
                errors.append(f"Coverage row {row_number} has no exact exercise target")
            if not re.search(r"\]\(\.\./(?:modules|projects|extensions|scripts|progress)/[^)]+\.(?:ipynb|py|md)\)", cells[4]):
                errors.append(f"Coverage row {row_number} has no exact notebook/implementation target")
            if not re.search(r"\]\(\.\./(?:modules|projects|extensions|assessments|scripts|docs|progress)/[^)]+\.md(?:#[^)]+)?\)", cells[5]):
                errors.append(f"Coverage row {row_number} has no exact assessment target")
        if "| Supplement |" not in text:
            errors.append("Curriculum map must identify supplementary topics")
    return errors


def validate_learning_content() -> list[str]:
    """Check exercise/solution pairing, learner checklists, exams, and notebooks."""
    errors: list[str] = []
    expected_levels = {"B1", "B2", "B3", "I1", "I2", "A1"}
    checklist_sections = (
        "### Bài học (Lessons)",
        "### Bài tập (Exercises)",
        "### Notebook",
        "### Đánh giá (Assessment)",
        "### Dự án (Project)",
    )
    for module in sorted((ROOT / "modules").glob("[0-9][0-9]_*")):
        number = module.name[:2]
        exercise_path = module / "exercises/exercises.md"
        solution_path = module / "solutions/solutions.md"
        exercise_text = exercise_path.read_text(encoding="utf-8")
        solution_text = solution_path.read_text(encoding="utf-8")
        groups: dict[str, set[str]] = {}
        exercise_ids: set[str] = set()
        for match in re.finditer(
            r"^\*\*((\d{2})(?:\.(\d))?-([BIA][1-3]))\b",
            exercise_text,
            re.MULTILINE,
        ):
            identifier, mod_num, lesson_num, level = match.groups()
            group = f"{mod_num}.{lesson_num or '1'}"
            groups.setdefault(group, set()).add(level)
            exercise_ids.add(identifier)
        if not groups:
            errors.append(f"No structured exercise IDs in {exercise_path.relative_to(ROOT)}")
        for group, levels in groups.items():
            if levels != expected_levels:
                errors.append(
                    f"{exercise_path.relative_to(ROOT)} lesson {group} must have "
                    f"{sorted(expected_levels)}; found {sorted(levels)}"
                )
        exercise_matches = list(
            re.finditer(
                r"^\*\*(\d{2}(?:\.\d)?-[BIA][1-3])\b",
                exercise_text,
                re.MULTILINE,
            )
        )
        exercise_fields = (
            "Bối cảnh:",
            "Đầu vào:",
            "Yêu cầu:",
            "Tiêu chí:",
            "Gợi ý:",
        )
        for index, match in enumerate(exercise_matches):
            end = (
                exercise_matches[index + 1].start()
                if index + 1 < len(exercise_matches)
                else len(exercise_text)
            )
            block = exercise_text[match.start() : end]
            for field in exercise_fields:
                if field not in block:
                    errors.append(
                        f"Exercise {match.group(1)} in {module.name} is missing {field}"
                    )
        if re.search(
            r"\b(?:TODO|TBD|lorem ipsum)\b",
            exercise_text + solution_text,
            re.I,
        ):
            errors.append(f"Placeholder content found in {module.name} exercise/solution files")
        solution_ids = set(
            re.findall(
                r"^#{2,4}\s+(\d{2}(?:\.\d)?-[BIA][1-3])\b",
                solution_text,
                re.MULTILINE,
            )
        )
        if exercise_ids != solution_ids:
            missing_solutions = sorted(exercise_ids - solution_ids)
            orphan_solutions = sorted(solution_ids - exercise_ids)
            errors.append(
                f"Exercise/solution ID mismatch in {module.name}: "
                f"missing solutions={missing_solutions}, orphan solutions={orphan_solutions}"
            )
        solution_matches = list(
            re.finditer(
                r"^#{2,4}\s+(\d{2}(?:\.\d)?-[BIA][1-3])\b",
                solution_text,
                re.MULTILINE,
            )
        )
        for index, match in enumerate(solution_matches):
            end = (
                solution_matches[index + 1].start()
                if index + 1 < len(solution_matches)
                else len(solution_text)
            )
            block = solution_text[match.start() : end]
            if len(block.split()) < 10:
                errors.append(
                    f"Solution {match.group(1)} in {module.name} needs worked reasoning"
                )

        mastery = (module / "assessments/mastery.md").read_text(encoding="utf-8")
        for heading in checklist_sections:
            if heading not in mastery:
                errors.append(f"Missing {heading} checklist in {module.name}/assessments/mastery.md")

        notebooks = sorted((module / "notebooks").glob("*.ipynb"))
        if not notebooks:
            errors.append(f"No notebooks found for {module.name}")
        for notebook_path in notebooks:
            try:
                notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
                cells = notebook.get("cells", [])
                markdown_count = sum(cell.get("cell_type") == "markdown" for cell in cells)
                has_assertion = any(
                    "assert " in "".join(cell.get("source", []))
                    for cell in cells
                    if cell.get("cell_type") == "code"
                )
                if len(cells) < 4 or markdown_count < 2 or not has_assertion:
                    errors.append(
                        f"Notebook needs teaching text and an executable check: "
                        f"{notebook_path.relative_to(ROOT)}"
                    )
            except (OSError, json.JSONDecodeError) as error:
                errors.append(f"Notebook content check {notebook_path.relative_to(ROOT)}: {error}")

    exam = (ROOT / "assessments/module_tests/module_exams.md").read_text(encoding="utf-8")
    key = (ROOT / "assessments/module_tests/module_exam_solutions.md").read_text(encoding="utf-8")
    for number in range(12):
        label = f"Module {number:02d}"
        if f"## {label}" not in exam or f"## {label}" not in key:
            errors.append(f"Missing exam or separate answer key for {label}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--run-tests", action="store_true", help="run pytest after static checks"
    )
    parser.add_argument(
        "--run-notebooks",
        action="store_true",
        help="execute standalone notebooks (optional dependency notebooks are skipped)",
    )
    args = parser.parse_args()
    errors = (
        validate_structure()
        + validate_learning_content()
        + validate_python()
        + validate_notebooks()
        + validate_links()
        + validate_prerequisites()
    )
    if args.run_notebooks:
        errors.extend(execute_notebooks())
    if errors:
        print("Repository validation failed:")
        print("\n".join(f"- {error}" for error in errors))
        return 1
    print(
        "Repository structure, Python syntax, Markdown links, notebooks, "
        "and coverage: OK"
    )
    if args.run_tests:
        result = subprocess.run([sys.executable, "-m", "pytest"], cwd=ROOT, check=False)
        return result.returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

