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
