"""Task entity and its persistence interface."""

from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class Task:
    """A task.

    Raises:
        ValueError: If the title is blank.
    """

    id: str
    title: str

    def __post_init__(self) -> None:
        if not self.title.strip():
            raise ValueError("Title is required")


class TaskRepository(Protocol):
    """Task storage. Implementations belong in the infrastructure layer."""

    def add(self, task: Task) -> None: ...

    def list_all(self) -> list[Task]: ...
