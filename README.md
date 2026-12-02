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

```bash
pytest
```

`pytest.ini` sets `tests/` as the test directory and adds `src/` to Python's import path. The cart tests make live HTTP requests; the other tests described above use local Python code or the bundled database.
