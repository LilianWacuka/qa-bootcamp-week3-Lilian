# QA Bootcamp Week 3

This project provides Python practice exercises, SQLite data-quality queries, profile validation examples, and environment setup checks.

## Project structure

| File or folder             | Purpose                                                                  |
| -------------------------- | ------------------------------------------------------------------------ |
| `python_basics/`           | Python basics practice scripts.                                          |
| `sql/data-quality.sql`     | SQL queries that validate data in `data/shop.db`.                        |
| `src/profile_validator.py` | Example profile notification validator.                                  |
| `data/shop.db`             | SQLite database containing customers, products, orders, and order items. |
| `tests/test_setup.py`      | Pytest environment and database setup check.                             |
| `requirements.txt`         | Required Python packages.                                                |
| `pytest.ini`               | Pytest configuration for the source and test directories.                |

## Python basics

The `python_basics/` folder is intended for beginner Python practice files. It does not contain any exercise scripts yet.

Example files can include:

- `python_basics/variables.py`
- `python_basics/loops.py`
- `python_basics/functions.py`

Each Python file can be run independently from the repository root.

## SQL data-quality file

[`sql/data-quality.sql`](sql/data-quality.sql) runs read-only checks against `data/shop.db`:

1. Finds orders whose customer ID does not belong to a customer.
2. Finds duplicate customer email addresses.
3. Finds order items whose quantity is zero or `NULL`.
4. Finds products whose stock is negative or `NULL`.
5. Finds orders that do not have an order item.

## Profile validator

[`src/profile_validator.py`](src/profile_validator.py) defines three sample users and an `isnotified(user)` function.

The function:

- Returns `True` when `settings.notifications` is `True`.
- Returns `False` when settings are missing.
- Returns `False` when `notifications` is missing or `False`.

The script prints:

```text
True
False
False
```

## Setup

### Prerequisites

- Python 3.9 or newer
- `pip`
- SQLite 3 command-line tool, optional

Check the Python version:

```bash
python3 --version
```

On Windows:

```bash
python --version
```

### Create a virtual environment

From the repository root:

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

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Running Python basics files

Run a file inside `python_basics/` from the repository root:

```bash
python python_basics/variables.py
```

Use `python3` if required:

```bash
python3 python_basics/variables.py
```

Replace `variables.py` with the name of the Python file you want to run.

## Running profile_validator.py

From the repository root:

```bash
python src/profile_validator.py
```

Or:

```bash
python3 src/profile_validator.py
```

## Running SQL checks

If SQLite's command-line tool is installed:

```bash
sqlite3 data/shop.db < sql/data-quality.sql
```

An empty result for a query means no records violated that check.

The SQL file can also be opened in a SQLite GUI or VS Code SQLite extension and run against `data/shop.db`.

## Running tests

With the virtual environment active:

```bash
pytest
```

The setup test verifies:

- Python 3.9 or newer is installed.
- `data/shop.db` exists.
- The database contains `customers`, `products`, `orders`, and `order_items`.
