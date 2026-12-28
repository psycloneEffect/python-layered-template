"""Entry point. Wires the layers together and starts the app."""

import os
import sys
from pathlib import Path

from project.application.task_service import TaskService
from project.infrastructure.json_task_repository import JsonTaskRepository
from project.presentation.cli import run_cli

DEFAULT_DATA_DIR = Path(__file__).resolve().parents[2] / "data"


def main() -> int:
    data_dir = Path(os.environ.get("APP_DATA_DIR", DEFAULT_DATA_DIR))
    service = TaskService(JsonTaskRepository(data_dir / "tasks.json"))
    return run_cli(service)


if __name__ == "__main__":
    sys.exit(main())
