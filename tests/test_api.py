import requests

URL = "https://api.practicesoftwaretesting.com/products"


def test_get_total_returns_200_and_total_greater_than_zero():
    response = requests.get(URL, timeout=10)

    assert response.status_code == 200
    total = response.json()["total"]

    assert isinstance(total, int)
    assert total > 0

    print("Status code:", response.status_code)
    print("Total:", total)

def test_pliers_products_have_name_and_price():
    response = requests.get(
        f"{URL}", params={"q": "pliers"}, timeout=10
    )

    assert response.status_code == 200

    products = response.json()["data"]
    print("Status code:", response.status_code)
    print("Pliers products found:", len(products))
    for product in products:
        print("-", product.get("name"), "| price:", product.get("price"))
    assert len(products) > 0  

    for product in products:
        assert product.get("name"), f"Product has no name: {product}"
        assert product.get("price") is not None, f"Product has no price: {product}"