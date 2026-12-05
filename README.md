# QA Bootcamp: Week 3

This project contains small Python examples and pytest checks for basic functions, a user profile helper, an online shopping cart API, and a local shop database.

## 1. Basics

The `tests/basics/` folder contains simple examples for learning pytest:

- `sum_test.py` defines `add(a, b)` and `division(a, b)`. Division by zero raises a `ValueError`.
- `weather_test.py` defines `get_weather(temp)`, which returns `"hot"` above 20 and `"cold"` otherwise.
- `test_pytest_basics.py` checks addition and division, including the division-by-zero error. Its weather test is currently commented out.

Run these tests from the project root:

```bash
pytest tests/basics/test_pytest_basics.py
```

## 2. Cart API tests: `conftest.py`, `test_cart.py`, and cart setup

There is no separate `cart.py` in this project. Cart creation and cleanup are implemented as the `cart` fixture in `tests/conftest.py`.

- `tests/conftest.py` defines shared pytest fixtures. `cart` creates a cart through the Practice Software Testing API, yields its ID to a test, then deletes the cart during cleanup. The `db` fixture opens the local SQLite database in read-only mode; it is used by the shop data tests in section 4.
- `tests/test_cart.py` checks adding a product to a cart and verifies that a request without a quantity is rejected.

The cart tests call the live API at `https://api.practicesoftwaretesting.com`, so they need an internet connection and the API to be available. Run them from the project root with:

```bash
pytest tests/test_cart.py
```

## 3. Profile validator: `profile_validator.py` and `test_profile_validator.py`

- `tests/profile_validator.py` defines `is_notified(user)`. It reads `user["settings"]["notifications"]` when present, and returns `False` when settings or the notifications field is missing. It also prints three example results when run directly.
- `tests/test_profile_validator.py` uses pytest parameterization to check users whose notifications are on, off, or unspecified.

Run the tests:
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

[`src/profile_validator.py`](src/profile_validator.py) defines three sample users and an `is_notified(user)` function.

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
pytest tests/test_profile_validator.py
```

To run the example script directly:

```bash
python tests/profile_validator.py
```

## 4. Shop data: `test_shop_data.py`

`tests/test_shop_data.py` runs SQL checks against `data/shop.db`. It verifies that every order refers to an existing customer and that customer email addresses are unique. The `db` fixture in `tests/conftest.py` supplies a read-only SQLite connection and closes it after each test.

Run these checks from the project root:

```bash
pytest tests/test_shop_data.py
```

## Setup and running tests

Use Python 3.9 or newer. From the project root, create and activate a virtual environment, then install dependencies:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

On Windows, activate the environment with `venv\\Scripts\\activate` instead of the `source` command.

Run all discovered tests with:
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

`pytest.ini` sets `tests/` as the test directory and adds `src/` to Python's import path. The cart tests make live HTTP requests; the other tests described above use local Python code or the bundled database.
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

# Experiment and agent tests

This guide explains the chatbot experiment in `experiments/test_chatbot_rules.py` and the support-agent tests in `tests/test_agent.py`. The commands below run each file on its own.

## Chatbot experiment

`experiments/test_chatbot_rules.py` checks the mock returns-policy chatbot in `src/chatbot`.

- `LABELS` contains the expected result for each of the 20 answer variants: `True` means the answer is correct for its question, and `False` means it is incorrect.
- `test_every_answer_has_a_label` checks that every answer ID returned by `all_answers()` has an entry in `LABELS`.
- `test_rule_check_matches_label` applies a keyword-based rule check to every answer and compares the result with its label.
- `test_similarity_agrees_with_label` compares each answer with a reference answer. It also checks that the numbers and whether the answer says something is disallowed match, then applies a similarity threshold.
- `test_question_2_pass_at_k` asks the chatbot the cordless-drill return question 10 times. At least 8 answers must pass the rule check. Since the chatbot chooses answers randomly, this check can produce different results on different runs.

## chatbot answers
open a terminal in the src folder, with your virtual environment active, and run: src/chatbot/ 
```python -c "from chatbot import all_answers; print(*all_answers(), sep=chr(10))" ``

From the project root, run:

```bash
pytest experiments/test_chatbot_rules.py
```

To run only one test from that file, add `-k` and a test name, for example:

```bash
pytest experiments/test_chatbot_rules.py -k similarity
```

## Support-agent tests

`tests/test_agent.py` checks the mock support agent exposed by `run_agent()` in `src/agent`. Each test case sends a request and inspects the agent's returned record of tool calls and order statuses.

The four cases cover cancelling a pending order, requesting a refund, trying to cancel an order that is not pending, and asking for an order's status. The tests check:

- which tools the agent called and whether it avoided forbidden tools;
- the exact arguments passed to those tools;
- order statuses after the request; and
- whether the number of tool calls stayed within the case's step limit.

The `result` fixture runs each case. Pytest gives each case an ID, such as `cancel_1001`, so failures identify the relevant request.

From the project root, run:

```bash
pytest tests/test_agent.py
```

To run one test function, use `-k` with part of its name, for example:

```bash
pytest tests/test_agent.py -k correct_tools
```


The repository's `pytest.ini` sets `tests/` as the default discovery directory. Naming a file explicitly lets pytest collect that file even though the chatbot experiment is under `experiments/`.


## Running tests

With the virtual environment active:

```bash
pytest
```

The setup test verifies:

- Python 3.9 or newer is installed.
- `data/shop.db` exists.
- The database contains `customers`, `products`, `orders`, and `order_items`.
## Explanation of strict=true,
When you mark a test with xfail(strict=True) and the test start to pass. The Xpass is treated as a suite failure.For a known defect, it shows that a bug or the issue has been fixed.
## Tests expected to fail

The repository intentionally marks known defects with pytest `xfail`.
Strict `xfail` markers mean that an unexpected pass is treated as a failure:
the test suite is intentionally checking that the defect is still present.

### `tests/test_agent.py`

Expected failures cover the following defects:

- `cancel_2002` calls `issue_refund` on an already-delivered order instead of
  only calling `get_order`.
- `cancel_2002` changes order 2002 to `refunded` and takes two steps instead
  of leaving it delivered and stopping after one step.
- `check_1003` calls `cancel_order` in addition to `get_order`, cancels order
  1003, and takes two steps instead of one.
- `refund_2001` passes the refund amount as the string `"80"` rather than
  the number `80.0`.

These produce 9 parameterized `xfail` results across tool, argument, status,
and step-count checks.

### `tests/test_shop_data.py`

The following checks are expected to fail when the sample database contains
their known defects:

- `test_every_order_belongs_to_existing_customer`
- `test_no_customers_share_email_address`

### `tests/test_capstone_api.py`

Covers the live cart API with multiple cart quantities and invalid payloads.
It creates a cart, adds a product, verifies the saved quantity, rejects
both missing and `null` quantities, confirms the cart is unchanged, and
deletes the cart. The fixture verifies cleanup by requesting the deleted
cart again.

This file is separate from `tests/test_cart.py` and provides a more detailed
cart lifecycle exercise.

### `tests/test_capstone_shop.py`

The following checks are expected to fail for known data defects:

- `test_every_order_belongs_to_existing_customer`
- `test_no_customers_share_email_address`
- `test_every_order_item_has_quantity_of_at_least_one`
- `test_every_order_has_at_least_one_item`

`test_no_product_has_negative_stock` is not marked `xfail`; it is expected to
pass.

## Running tests
`pytest -r`

## Current pytest result

At the time of writing, a run with `venv/bin/pytest` `pytest -r` reports:

```text
28 passed, 15 xfailed
```

The 15 `xfail` results are made up of 9 agent-check cases and 6 data-quality
cases (2 in `test_shop_data.py` and 4 in `test_capstone_shop.py`). This count
does not include Playwright tests or explicitly run experiment tests.

The failures are product failures. The database queries shows found duplicate custmer address, no item in an order, order that belongs to an existing customer, order items with no quantity.
