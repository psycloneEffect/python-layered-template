from pathlib import Path

from project.domain.task import Task
from project.infrastructure.json_task_repository import JsonTaskRepository


def test_tasks_survive_reopening_the_file(tmp_path: Path) -> None:
    path = tmp_path / "nested" / "tasks.json"
    first, second = Task(id="1", title="Buy café beans"), Task(id="2", title="Clean the room")

    JsonTaskRepository(path).add(first)
    JsonTaskRepository(path).add(second)

    assert JsonTaskRepository(path).list_all() == [first, second]


def test_missing_file_is_treated_as_empty(tmp_path: Path) -> None:
    assert JsonTaskRepository(tmp_path / "none.json").list_all() == []
