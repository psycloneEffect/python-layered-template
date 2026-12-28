import os
import subprocess
import sys
from pathlib import Path


def run_app(data_dir: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "project.src.run", *args],
        env={**os.environ, "APP_DATA_DIR": str(data_dir), "PYTHONUTF8": "1"},
        capture_output=True,
        encoding="utf-8",
        check=False,
    )


def test_add_then_list(tmp_path: Path) -> None:
    assert run_app(tmp_path, "add", "Buy café beans").returncode == 0

    result = run_app(tmp_path, "list")

    assert result.returncode == 0
    assert result.stdout == "- Buy café beans\n"


def test_no_arguments_shows_usage_examples(tmp_path: Path) -> None:
    result = run_app(tmp_path)

    assert result.returncode == 0
    assert "uv run app add" in result.stdout


def test_blank_title_exits_with_error(tmp_path: Path) -> None:
    result = run_app(tmp_path, "add", " ")

    assert result.returncode == 1
    assert "Title is required" in result.stderr
