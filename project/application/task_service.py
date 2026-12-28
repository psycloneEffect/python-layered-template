"""Use cases for tasks."""

from uuid import uuid4

from project.domain.task import Task, TaskRepository


class TaskService:
    def __init__(self, repository: TaskRepository) -> None:
        self._repository = repository

    def add_task(self, title: str) -> Task:
        task = Task(id=str(uuid4()), title=title)
        self._repository.add(task)
        return task

    def list_tasks(self) -> list[Task]:
        return self._repository.list_all()
