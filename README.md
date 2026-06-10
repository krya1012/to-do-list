# To-Do List (Python)

A command-line to-do list application built as part of the Hyperskill
["To-Do List (Python)"](https://hyperskill.org/projects/105) project.

## Stages

| Stage | Status |
| --- | --- |
| 1. Plan it | Done |
| 2. Accumulate it | Done |
| 3. Deadlines are scary, aren't they | Not started |
| 4. Bye-bye, completed tasks | Not started |

The current implementation lives in
`To-Do List (Python)/task/todolist/todolist.py`. It stores tasks in a local
SQLite database (`todo.db`) using SQLAlchemy and offers a menu-driven
interface:

```
1) Today's tasks
2) Add a task
0) Exit
```

## Setup

```bash
pip install -r requirements.txt
```

## Run

```bash
python "To-Do List (Python)/task/todolist/todolist.py"
```

## Run tests

```bash
python "To-Do List (Python)/task/tests.py"
```
