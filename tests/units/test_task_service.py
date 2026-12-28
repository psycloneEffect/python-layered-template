import pytest

from project.application.task_service import TaskService
from project.domain.task import Task


class InMemoryTaskRepository:
    def __init__(self) -> None:
        self.tasks: list[Task] = []

    def add(self, task: Task) -> None:
        self.tasks.append(task)

    def list_all(self) -> list[Task]:
        return list(self.tasks)


def test_added_task_is_listed() -> None:
    service = TaskService(InMemoryTaskRepository())

    task = service.add_task("Buy milk")

    assert service.list_tasks() == [task]


@pytest.mark.parametrize("title", ["", "  "])
def test_blank_title_is_rejected_and_not_saved(title: str) -> None:
    repository = InMemoryTaskRepository()

    with pytest.raises(ValueError, match="Title"):
        TaskService(repository).add_task(title)

    assert repository.tasks == []
