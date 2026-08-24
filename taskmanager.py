#!/usr/bin/env python3
"""
Task Manager CLI
A simple command-line task manager with JSON persistence.
"""

import argparse
import json
import os
import sys
from datetime import datetime
from dataclasses import dataclass, asdict, field
from typing import List, Optional

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tasks.json")


@dataclass
class Task:
    id: int
    title: str
    done: bool = False
    priority: str = "medium"
    created_at: str = field(default_factory=lambda: datetime.now().isoformat(timespec="seconds"))


class TaskManager:
    def __init__(self, data_file: str = DATA_FILE):
        self.data_file = data_file
        self.tasks: List[Task] = self._load()

    def _load(self) -> List[Task]:
        if not os.path.exists(self.data_file):
            return []
        with open(self.data_file, "r", encoding="utf-8") as f:
            raw = json.load(f)
        return [Task(**item) for item in raw]

    def _save(self) -> None:
        with open(self.data_file, "w", encoding="utf-8") as f:
            json.dump([asdict(t) for t in self.tasks], f, indent=2)

    def _next_id(self) -> int:
        return max((t.id for t in self.tasks), default=0) + 1

    def add(self, title: str, priority: str = "medium") -> Task:
        task = Task(id=self._next_id(), title=title, priority=priority)
        self.tasks.append(task)
        self._save()
        return task

    def complete(self, task_id: int) -> Optional[Task]:
        for t in self.tasks:
            if t.id == task_id:
                t.done = True
                self._save()
                return t
        return None

    def remove(self, task_id: int) -> bool:
        before = len(self.tasks)
        self.tasks = [t for t in self.tasks if t.id != task_id]
        self._save()
        return len(self.tasks) < before

    def list(self, show_done: bool = True) -> List[Task]:
        if show_done:
            return self.tasks
        return [t for t in self.tasks if not t.done]


def format_task(t: Task) -> str:
    box = "x" if t.done else " "
    return f"[{box}] #{t.id} ({t.priority}) {t.title}"


def main() -> None:
    parser = argparse.ArgumentParser(description="A simple CLI task manager")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="Add a new task")
    p_add.add_argument("title", type=str, help="Task title")
    p_add.add_argument("--priority", choices=["low", "medium", "high"], default="medium")

    p_done = sub.add_parser("done", help="Mark a task as complete")
    p_done.add_argument("id", type=int)

    p_rm = sub.add_parser("remove", help="Delete a task")
    p_rm.add_argument("id", type=int)

    p_list = sub.add_parser("list", help="List tasks")
    p_list.add_argument("--pending-only", action="store_true")

    args = parser.parse_args()
    manager = TaskManager()

    if args.command == "add":
        task = manager.add(args.title, args.priority)
        print(f"Added: {format_task(task)}")
    elif args.command == "done":
        task = manager.complete(args.id)
        print(f"Completed: {format_task(task)}" if task else f"No task with id {args.id}")
    elif args.command == "remove":
        ok = manager.remove(args.id)
        print("Removed." if ok else f"No task with id {args.id}")
    elif args.command == "list":
        tasks = manager.list(show_done=not args.pending_only)
        if not tasks:
            print("No tasks found.")
        for t in tasks:
            print(format_task(t))


if __name__ == "__main__":
    sys.exit(main())
