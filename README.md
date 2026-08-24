# Task Manager (Python CLI)

A lightweight command-line task manager that persists tasks to a local JSON file.

## Usage

```bash
python taskmanager.py add "Finish the report" --priority high
python taskmanager.py list
python taskmanager.py done 1
python taskmanager.py remove 1
```

## Run tests

```bash
python -m unittest test_taskmanager.py
```

## Features

- Add, complete, remove, and list tasks
- Priority levels (low / medium / high)
- JSON-based local persistence, no external dependencies
