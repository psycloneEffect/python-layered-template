"""Command-line input and output."""

import argparse
import sys
from collections.abc import Sequence

from project.application.task_service import TaskService

EXAMPLES = """\
examples:
  uv run app add "Buy milk"
  uv run app list
"""


def run_cli(service: TaskService, argv: Sequence[str] | None = None) -> int:
    """Run a command and return the exit code."""
    parser = argparse.ArgumentParser(
        prog="app",
        description="Sample task manager",
        epilog=EXAMPLES,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    commands = parser.add_subparsers(dest="command")
    add = commands.add_parser("add", help="add a task")
    add.add_argument("title", help="task title")
    commands.add_parser("list", help="list all tasks")
    args = parser.parse_args(argv)

    if args.command == "add":
        try:
            task = service.add_task(args.title)
        except ValueError as error:
            print(f"Error: {error}", file=sys.stderr)
            return 1
        print(f"Added: {task.title}")
    elif args.command == "list":
        for task in service.list_tasks():
            print(f"- {task.title}")
    else:
        parser.print_help()
    return 0
