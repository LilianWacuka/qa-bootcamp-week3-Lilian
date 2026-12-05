import requests
import pytest

URL = "https://api.practicesoftwaretesting.com"
HEADERS = {"Accept": "application/json"}

@pytest.fixture
def cart_id():
    """Step 1: create the cart. Teardown (after yield) always runs, even if the test fails."""
    response = requests.post(f"{URL}/carts", headers=HEADERS, json={}, timeout=10)
    print(f"\n[1] Add cart status code: {response.status_code}")
    assert response.status_code == 201
    new_cart_id = response.json()["id"]

    yield new_cart_id

    # CLEANUP (runs after the test, pass or fail)
    check = requests.get(f"{URL}/carts/{new_cart_id}", headers=HEADERS, timeout=10)
    if check.status_code == 200:
        delete = requests.delete(f"{URL}/carts/{new_cart_id}", headers=HEADERS, timeout=10)
        print(f"\n[cleanup] Delete status code: {delete.status_code}")
    else:
        print(f"\n[cleanup] Cart already gone (GET returned {check.status_code}), nothing to delete")

    proof = requests.get(f"{URL}/carts/{new_cart_id}", headers=HEADERS, timeout=10)
    print(f"[cleanup] Proof GET status code: {proof.status_code} (expected 404)")
    assert proof.status_code == 404


@pytest.fixture
def product_id():
    "Get product ID."
    response = requests.get(f"{URL}/products", headers=HEADERS, timeout=10)
    print(f"\n[setup] Get products status code: {response.status_code}")
    assert response.status_code == 200
    return response.json()["data"][0]["id"]


@pytest.mark.parametrize("initial_qty", [1, 2, 5])
@pytest.mark.parametrize(
    "bad_payload_builder",
    [
        pytest.param(lambda pid: {"product_id": pid}, id="quantity_missing"),
        pytest.param(lambda pid: {"product_id": pid, "quantity": None}, id="quantity_null"),
    ],
)
def test_cart_flow(cart_id, product_id, initial_qty, bad_payload_builder):
    cart_url = f"{URL}/carts/{cart_id}"

    # Step 2: add product to cart
    add = requests.post(
        cart_url,
        headers=HEADERS,
        json={"product_id": product_id, "quantity": initial_qty},
        timeout=10,
    )
    print(f"[2] Add product status code: {add.status_code}")
    assert add.status_code == 200

    # Step 3: view cart with items
    view = requests.get(cart_url, headers=HEADERS, timeout=10)
    print(f"[3] View cart status code: {view.status_code}")
    assert view.status_code == 200
    items = view.json()["cart_items"]
    assert product_id in [i["product_id"] for i in items]
    item = next(i for i in items if i["product_id"] == product_id)
    assert item["quantity"] == initial_qty

    # Step 4: add to cart with the quantity missing -> should be rejected
    bad = requests.post(
        cart_url,
        headers=HEADERS,
        json=bad_payload_builder(product_id),
        timeout=10,
    )
    print(f"[4] Add without quantity status code: {bad.status_code} (expected 422)")
    print(f"[4] Response body: {bad.text}")
    assert bad.status_code == 422

    # Confirm the rejected request did not change the cart
    view = requests.get(cart_url, headers=HEADERS, timeout=10)
    print(f"[4] View cart after rejected request status code: {view.status_code}")
    assert view.status_code == 200
    item = next(i for i in view.json()["cart_items"] if i["product_id"] == product_id)
    assert item["quantity"] == initial_qty

    # Step 5: delete cart
    delete = requests.delete(cart_url, headers=HEADERS, timeout=10)
    print(f"[5] Delete cart status code: {delete.status_code}")
    assert delete.status_code == 204