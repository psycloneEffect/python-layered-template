"""TaskRepository implementation backed by a JSON file."""

import json
from dataclasses import asdict
from pathlib import Path

from project.domain.task import Task


class JsonTaskRepository:
    def __init__(self, path: Path) -> None:
        self._path = path

    def add(self, task: Task) -> None:
        tasks = [*self.list_all(), task]
        self._path.parent.mkdir(parents=True, exist_ok=True)
        self._path.write_text(
            json.dumps([asdict(t) for t in tasks], ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def list_all(self) -> list[Task]:
        if not self._path.exists():
            return []
        return [Task(**item) for item in json.loads(self._path.read_text(encoding="utf-8"))]
