# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project overview

This is a JetBrains Academy / Hyperskill educational project ("To-Do List (Python)", project 105). It is structured
as a series of stages, each adding requirements on top of the previous one. The code to write lives in a single file:

```
To-Do List (Python)/task/todolist/todolist.py
```

This is the only file that should normally be edited; it currently implements through stage 4
("Bye-bye, completed tasks"), the final stage.

## Stages

The four stages (in `To-Do List (Python)/<stage name>/task.html`) describe the cumulative requirements, in order:

1. **Plan it** — print a hardcoded list of 4 tasks under "Today:" exactly matching the example output.
2. **Accumulate it** — persist tasks in a SQLite database (`todo.db`) using SQLAlchemy. Create a `task` table with
   columns `id` (int, primary key), `task` (string), and `deadline` (date, defaults to `datetime.today()`). Implement
   a menu: `1) Today's tasks`, `2) Add a task`, `0) Exit`.
3. **Deadlines are scary, aren't they** — add `Week's tasks` and `All tasks` menu items, ask for a deadline
   (`YYYY-MM-DD`) when adding a task, and print today's date when showing today's tasks. Use SQLAlchemy
   `filter()`/`order_by()` for date-based queries.
4. **Bye-bye, completed tasks** — add `Missed tasks` (tasks with deadline before today, ordered by deadline) and
   `Delete a task` menu items. Use `session.delete(row)` / `session.query(...).delete()` plus `session.commit()`.

Each stage's `task.html` contains the exact expected console output format (including capitalization, punctuation,
and blank lines) — match it precisely, since the automated tests check exact output.

## Running tests

Tests use the `hstest` framework (installed from
`https://github.com/hyperskill/hs-test-python/archive/release.tar.gz`, see `requirements.txt`).

```bash
pip install -r requirements.txt
cd "To-Do List (Python)/task"
python tests.py
```

`tests.py` (`To-Do List (Python)/task/tests.py`) imports the stage's `ToDoList` test from `test/tests.py` and runs it
against `todolist.todolist`. `test/tests.py` is regenerated/replaced per stage by the Hyperskill IDE plugin to match
the current stage's checks — when working on a given stage, the relevant checks are the ones described in that
stage's `task.html` example output.

## Environment

- Python 3.10
- Dependencies: `SQLAlchemy>=2.0.36`, `hstest` (from the GitHub release tarball above)
- Database file: `todo.db` (SQLite), created via `create_engine('sqlite:///todo.db?check_same_thread=False')`
