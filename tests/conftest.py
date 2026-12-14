import pytest
import sqlite3
from pathlib import Path
import requests

BASE_URL = "https://api.practicesoftwaretesting.com"
HEADERS = {"Accept": "application/json"}


@pytest.fixture(scope="module")
def cart():
    # SETUP: Create cart
    response = requests.post(
        f"{BASE_URL}/carts",
        headers=HEADERS,
        timeout=10
    )

    assert response.status_code == 201

    cart_id = response.json()["id"]
    print("Created cart:", cart_id)

    # Give cart ID to the test
    yield cart_id

    # TEARDOWN: Always attempt to delete cart
    print("Starting cleanup for:", cart_id)

    delete_response = requests.delete(
        f"{BASE_URL}/carts/{cart_id}",
        headers=HEADERS,
        timeout=10
    )

    print("Delete status:", delete_response.status_code)

    assert delete_response.status_code == 204




DB_PATH = Path(__file__).resolve().parent.parent / "data" / "shop.db"

@pytest.fixture
def db():
    conn = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()