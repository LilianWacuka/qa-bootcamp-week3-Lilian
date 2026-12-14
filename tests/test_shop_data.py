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

    invalid_orders = [tuple(r) for r in cursor.fetchall()]

    assert len(invalid_orders) == 0, (
        f"Found orders linked to non-existent customers: {invalid_orders}"
    )

@pytest.mark.xfail(strict=True, reason="Found duplicate customer email addresses")
def test_no_customers_share_email_address(db):
    query = """
        SELECT c.id, c.email, d.duplicate_count
        FROM customers c
        JOIN (
            SELECT email, COUNT(*) AS duplicate_count
            FROM customers
            GROUP BY email
            HAVING COUNT(*) > 1
        ) d ON c.email = d.email
        ORDER BY c.email, c.id;
    """

    cursor = db.cursor()
    cursor.execute(query)

    duplicates = cursor.fetchall()

    details = "\n".join(
        f"  customer id={row[0]}, email={row[1]}, shared by {row[2]} customers"
        for row in duplicates
    )

    assert len(duplicates) == 0, (
        f"Found {len(duplicates)} customers sharing an email address:\n{details}"
    )
