import requests
BASE_URL = "https://api.practicesoftwaretesting.com"

def get_product_id():
    response = requests.get(f"{BASE_URL}/products", timeout=10)
    assert response.status_code == 200
    return response.json()["data"][0]["id"]


def test_add_product_to_cart(cart):
    product_id = get_product_id()

    add_response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={"product_id": product_id, "quantity": 2},
        timeout=10,
    )
    print("Add status code:", add_response.status_code)
    assert add_response.status_code == 203

    cart_response = requests.get(f"{BASE_URL}/carts/{cart}", timeout=10)
    print("Cart:", cart_response.text)
    assert cart_response.status_code == 200

    items = cart_response.json()["cart_items"]
    product_ids = [item["product_id"] for item in items]
    assert product_id in product_ids
    print("Product added to cart successfully.")


def test_missing_quantity_is_rejected(cart):
    product_id = get_product_id()

    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={"product_id": product_id}, 
        headers={"Accept": "application/json"},
        timeout=10,
    )

    assert response.status_code == 422
    assert "quantity" in response.text.lower()