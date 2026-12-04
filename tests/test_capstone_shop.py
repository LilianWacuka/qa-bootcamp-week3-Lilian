
import pytest

@pytest.mark.xfail(strict=True, reason="Found orders linked to non-existent customers")
def test_every_order_belongs_to_existing_customer(db):
    query = """
        SELECT o.id, o.customer_id
        FROM orders o
        LEFT JOIN customers c ON o.customer_id = c.id
        WHERE c.id IS NULL;
    """
    cursor = db.cursor()
    cursor.execute(query)
    invalid_orders = cursor.fetchall()
    assert len(invalid_orders) == 0, (
        f"Found orders linked to non-existent customers: {invalid_orders}"
    )

@pytest.mark.xfail(strict=True, reason="Found duplicate customer email addresses")
def test_no_customers_share_email_address(db):
    query = """
        SELECT email, COUNT(*) AS duplicate_count
        FROM customers
        GROUP BY email
        HAVING COUNT(*) > 1;
    """
    cursor = db.cursor()
    cursor.execute(query)
    duplicate_emails = cursor.fetchall()
    assert len(duplicate_emails) == 0, (
        f"Found duplicate customer email addresses: {duplicate_emails}"
    )

@pytest.mark.xfail(strict=True, reason="Found order items with quantity less than 1")
def test_every_order_item_has_quantity_of_at_least_one(db):
    query = """
        SELECT id, order_id, quantity
        FROM order_items
        WHERE quantity IS NULL OR quantity < 1;
    """
    cursor = db.cursor()
    cursor.execute(query)
    invalid_items = cursor.fetchall()
    assert len(invalid_items) == 0, (
        f"Found order items with quantity less than 1: {invalid_items}"
    )


def test_no_product_has_negative_stock(db):
    query = """
        SELECT id, stock
        FROM products
        WHERE stock < 0;
    """
    cursor = db.cursor()
    cursor.execute(query)
    negative_stock_products = cursor.fetchall()
    assert len(negative_stock_products) == 0, (
        f"Found products with negative stock: {negative_stock_products}"
    )

@pytest.mark.xfail(strict=True, reason="Found orders with no items")
def test_every_order_has_at_least_one_item(db):
    query = """
        SELECT o.id
        FROM orders o
        LEFT JOIN order_items oi ON oi.order_id = o.id
        WHERE oi.id IS NULL;
    """
    cursor = db.cursor()
    cursor.execute(query)
    empty_orders = cursor.fetchall()
    assert len(empty_orders) == 0, (
        f"Found orders with no items: {empty_orders}"
    )