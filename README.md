# QA Bootcamp: Week 3

This repository contains Python basics exercises, SQLite data-quality queries, profile validation examples, and setup tests for QA Bootcamp Week 3.

## Repository contents

| Path | Description |
|---|---|
| `python_basics/` | Directory for Python basics practice files. It currently contains only `.gitkeep` because no exercises have been added yet. |
| `sql/data-quality.sql` | SQL queries that check the `data/shop.db` database for data-quality issues. |
| `src/profile_validator.py` | Python example that safely checks notification settings for sample user profiles. |
| `data/shop.db` | SQLite database containing the `customers`, `products`, `orders`, and `order_items` tables. |
| `tests/test_setup.py` | Pytest setup test for the Python version and database structure. |
| `requirements.txt` | Python package dependencies: `pytest` and `requests`. |
| `pytest.ini` | Pytest configuration that makes `src/` importable and uses `tests/` as the test directory. |

## Python basics folder

Add individual practice scripts to `python_basics/`. For example:

```text
python_basics/
  variables.py
  loops.py
  functions.py
```

The scripts can be run directly with Python. The folder does not require its own virtual environment or package configuration.

## SQL file

[`sql/data-quality.sql`](/home/lilian/qa-bootcamp-week3-Lilian/sql/data-quality.sql) contains checks for:

- Orders that refer to a missing customer
- Duplicate customer email addresses
- Order items with a quantity less than one or `NULL`
- Products with negative or `NULL` stock
- Orders that contain no order items

Each query is a read-only `SELECT` and can be run against `data/shop.db`.

## Profile validator

[`src/profile_validator.py`](/home/lilian/qa-bootcamp-week3-Lilian/src/profile_validator.py) defines three example user dictionaries:

- `user1` has notifications enabled.
- `user2` has no settings, so notifications default to `False`.
- `user3` has notifications disabled.

The `isnotified(user)` function retrieves the notification setting using dictionary `.get()` calls. It returns `False` when settings or the notification value are missing.

Running the script prints:

```text
True
False
False
```

## Prerequisites

- Python 3.9 or newer
- `pip`
- SQLite 3 command-line tool, optional

Check the Python version:

```bash
python3 --version
```

On Windows, use:

```bash
python --version
```

## Setup

Open a terminal in the repository root, then create a virtual environment:

```bash
python3 -m venv venv
```

Activate it on macOS or Linux:

```bash
source venv/bin/activate
```

Activate it on Windows Command Prompt:

```bat
venv\Scripts\activate.bat
```

Activate it on Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run Python basics scripts

Place a script in `python_basics/`, then run it from the repository root.

For example, if the file is `python_basics/variables.py`:

```bash
python python_basics/variables.py
```

On Linux or macOS, if `python` is not available, use:

```bash
python3 python_basics/variables.py
```

Replace `variables.py` with the name of the file you want to run.

## Run profile_validator.py

Run the profile validator from the repository root:

```bash
python src/profile_validator.py
```

Or:

```bash
python3 src/profile_validator.py
```

## Run the SQL file

With the SQLite command-line tool installed, run:

```bash
sqlite3 data/shop.db < sql/data-quality.sql
```

The terminal prints matching records for each check. No output for an individual query means that the database has no matching records for that check.

You can also open `data/shop.db` in a SQLite GUI or VS Code SQLite extension and execute [`sql/data-quality.sql`](/home/lilian/qa-bootcamp-week3-Lilian/sql/data-quality.sql) directly.

## Run the tests

Activate the virtual environment and run:

```bash
pytest
```

The setup test verifies:

- Python 3.9 or newer is installed
- `data/shop.db` exists
- The database contains `customers`, `products`, `orders`, and `order_items`
