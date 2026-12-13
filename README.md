# QA Bootcamp: Week 3

This project contains Python practice exercises, pytest checks, API testing, SQLite data-quality queries, profile validation examples, chatbot experiments, and support-agent tests.

## Project structure

| File or folder | Purpose |
|---|---|
| `python_basics/` | Python basics practice scripts. |
| `tests/basics/` | Basic pytest examples. |
| `tests/conftest.py` | Shared pytest fixtures for API and database tests. |
| `tests/test_cart.py` | Shopping cart API tests. |
| `tests/profile_validator.py` | Profile notification validator. |
| `tests/test_profile_validator.py` | Profile validator tests. |
| `tests/test_shop_data.py` | Shop database data-quality tests. |
| `tests/test_capstone_api.py` | Detailed cart API lifecycle tests. |
| `tests/test_capstone_shop.py` | Shop database capstone tests. |
| `tests/test_agent.py` | Support-agent tests. |
| `experiments/test_chatbot_rules.py` | Chatbot rule and similarity experiments. |
| `sql/data-quality.sql` | SQL data-quality queries. |
| `src/profile_validator.py` | Profile notification validator source. |
| `data/shop.db` | SQLite database containing customers, products, orders, and order items. |
| `requirements.txt` | Required Python packages. |
| `pytest.ini` | Pytest configuration. |

## 1. Python basics

The `python_basics/` folder is intended for beginner Python practice files.

Example files can include:

- `variables.py`
- `loops.py`
- `functions.py`

The `tests/basics/` folder contains pytest examples:

- `sum_test.py` defines `add(a, b)` and `division(a, b)`. Division by zero raises a `ValueError`.
- `weather_test.py` defines `get_weather(temp)`, which returns `"hot"` above 20 and `"cold"` otherwise.
- `test_pytest_basics.py` checks addition and division, including the division-by-zero error. Its weather test is currently commented out.

Run the tests:

```bash
pytest tests/basics/test_pytest_basics.py
```

## 2. Cart API tests

The cart API tests use the Practice Software Testing API:

`https://api.practicesoftwaretesting.com`

There is no separate `cart.py` in this project. Cart creation and cleanup are implemented through the `cart` fixture in `tests/conftest.py`.

- `tests/conftest.py` defines shared pytest fixtures.
- The `cart` fixture creates a cart through the API, yields its ID to the test, and deletes the cart during cleanup.
- The `db` fixture opens the local SQLite database in read-only mode.
- `tests/test_cart.py` checks adding a product to a cart and verifies that a request without a quantity is rejected.

Run the cart tests:

```bash
pytest tests/test_cart.py
```

These tests require an internet connection and an available API.

## 3. Profile validator

The profile validator checks whether a user's notification settings are enabled.

The function `is_notified(user)`:

- Returns `True` when `settings.notifications` is `True`.
- Returns `False` when settings are missing.
- Returns `False` when the notifications field is missing or `False`.

The project contains:

- `src/profile_validator.py` – defines the validator and three sample users.
- `tests/profile_validator.py` – contains the example implementation.
- `tests/test_profile_validator.py` – uses pytest parameterization to test users whose notifications are on, off, or unspecified.

Run the tests:

```bash
pytest tests/test_profile_validator.py
```

Run the example script:

```bash
python src/profile_validator.py
```

## 4. Shop database tests

The shop database tests use `data/shop.db`, a SQLite database containing:

- Customers
- Products
- Orders
- Order items

`tests/test_shop_data.py` runs SQL checks to verify:

- Every order belongs to an existing customer.
- Customer email addresses are unique.

The `db` fixture in `tests/conftest.py` provides a read-only SQLite connection and closes it after each test.

Run the tests:

```bash
pytest tests/test_shop_data.py
```

## 5. SQL data-quality checks

The file `sql/data-quality.sql` contains read-only SQL queries that check for:

1. Orders whose customer ID does not belong to an existing customer.
2. Duplicate customer email addresses.
3. Order items whose quantity is zero or `NULL`.
4. Products whose stock is negative or `NULL`.
5. Orders that do not have an order item.

Run the SQL checks using SQLite:

```bash
sqlite3 data/shop.db < sql/data-quality.sql
```

An empty result for a query means no records violated that particular check.

The SQL file can also be opened using a SQLite GUI or VS Code SQLite extension.

## 6. Chatbot experiment

The file `experiments/test_chatbot_rules.py` checks the mock returns-policy chatbot in `src/chatbot`.

The tests cover:

- `LABELS` contains the expected result for each of the 20 answer variants.
- `test_every_answer_has_a_label` checks that every answer ID has an entry in `LABELS`.
- `test_rule_check_matches_label` applies a keyword-based rule check to every answer and compares the result with its label.
- `test_similarity_agrees_with_label` compares each answer with a reference answer, including numbers, disallowed statements, and similarity thresholds.
- `test_question_2_pass_at_k` asks the chatbot the cordless-drill return question 10 times. At least 8 answers must pass the rule check.

Since the chatbot chooses answers randomly, results can vary between runs.

To run the chatbot tests:

```bash
pytest experiments/test_chatbot_rules.py
```

To run one test:

```bash
pytest experiments/test_chatbot_rules.py -k similarity
```

To display the chatbot answers, use the following command from the appropriate source directory with the virtual environment active:

```bash
python -c "from chatbot import all_answers; print(*all_answers(), sep=chr(10))"
```

## 7. Support-agent tests

The file `tests/test_agent.py` checks the mock support agent exposed by `run_agent()` in `src/agent`.

The four cases cover:

- Cancelling a pending order.
- Requesting a refund.
- Attempting to cancel an order that is not pending.
- Checking an order's status.

The tests check:

- Which tools the agent called and whether it avoided forbidden tools.
- The exact arguments passed to those tools.
- Order statuses after the request.
- Whether the number of tool calls stayed within the case's step limit.

The `result` fixture runs each case. Pytest gives each case an ID, such as `cancel_1001`.

Run the tests:

```bash
pytest tests/test_agent.py
```

Run one test function:

```bash
pytest tests/test_agent.py -k correct_tools
```

## 8. Capstone API tests

The file `tests/test_capstone_api.py` covers the live cart API with multiple cart quantities and invalid payloads.

It checks:

- Creating a cart.
- Adding a product.
- Verifying the saved quantity.
- Rejecting missing quantities.
- Rejecting `null` quantities.
- Confirming the cart remains unchanged after invalid requests.
- Deleting the cart.
- Verifying cleanup by requesting the deleted cart again.

This file is separate from `tests/test_cart.py` and provides a more detailed cart lifecycle exercise.

Run the tests:

```bash
pytest tests/test_capstone_api.py
```

## 9. Capstone shop database tests

The file `tests/test_capstone_shop.py` checks the quality of the shop database.

The following checks are expected to fail for known data defects:

- `test_every_order_belongs_to_existing_customer`
- `test_no_customers_share_email_address`
- `test_every_order_item_has_quantity_of_at_least_one`
- `test_every_order_has_at_least_one_item`

`test_no_product_has_negative_stock` is not marked `xfail` and is expected to pass.

Run the tests:

```bash
pytest tests/test_capstone_shop.py
```

## 10. Understanding xfail(strict=True)

When a test is marked with `xfail(strict=True)`, pytest expects the test to fail because a known defect exists.

- **XFAIL:** The test failed as expected.
- **XPASS:** The test passed unexpectedly.
- **Strict XPASS:** Pytest treats the unexpected pass as a test-suite failure.

For a known defect, an unexpected pass can indicate that the bug has been fixed and the test's expected-failure marker should be reviewed.

### Expected failures in `tests/test_agent.py`

Known defects include:

- `cancel_2002` calls `issue_refund` on an already-delivered order instead of only calling `get_order`.
- `cancel_2002` changes order 2002 to `refunded` instead of leaving it delivered.
- `check_1003` calls `cancel_order` in addition to `get_order`.
- `refund_2001` passes the refund amount as the string `"80"` instead of the number `80.0`.

These produce 9 parameterized XFAIL results across tool, argument, status, and step-count checks.

### Expected failures in `tests/test_shop_data.py`

Known data defects include:

- Orders that do not belong to existing customers.
- Customers sharing duplicate email addresses.

### Expected failures in `tests/test_capstone_shop.py`

Known data defects include:

- Orders without existing customers.
- Duplicate customer email addresses.
- Order items with quantities below one.
- Orders without any order items.

## 11. Setup and running tests

### Prerequisites

- Python 3.9 or newer.
- pip.
- SQLite 3 command-line tool (optional).

Check your Python version:

```bash
python3 --version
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

On Windows Command Prompt:

```bat
venv\Scripts\activate.bat
```

On Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Run all discovered tests

```bash
pytest
```

Run tests with a short summary of expected failures:

```bash
pytest -r
```

The repository's `pytest.ini` sets `tests/` as the default test discovery directory and adds `src/` to Python's import path.

The chatbot experiment is under `experiments/`, so it must be run explicitly.

### Current pytest result

At the time of writing, a run with `venv/bin/pytest -r` reports:

```text
28 passed, 15 xfailed
```

The 15 XFAIL results consist of:

- 9 agent-check cases.
- 2 data-quality cases in `test_shop_data.py`.
- 4 data-quality cases in `test_capstone_shop.py`.

This count does not include Playwright tests or explicitly run experiment tests.

**Note:** The failures represent known product and data-quality defects, including duplicate customer email addresses, orders without valid customers, orders without items, and order items with invalid quantities.
