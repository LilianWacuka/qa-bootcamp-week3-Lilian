-- // checks that every order belongs to a customer

SELECT o.id, o.customer_id
FROM orders o
LEFT JOIN customers c ON o.customer_id = c.id
WHERE c.id IS NULL;

-- // checks that no 2 customers shares an email

SELECT
    c.id,
    c.email,
    d.duplicate_count
FROM customers c
JOIN (
    SELECT email, COUNT(*) AS duplicate_count
    FROM customers
    GROUP BY email
    HAVING COUNT(*) > 1
) d ON c.email = d.email
ORDER BY c.email, c.id;

-- // checks every order item has a quantity of one

SELECT *
FROM order_items
WHERE quantity < 1 OR quantity IS NULL;

-- // checks that no product has a negative stock
SELECT 
FROM products
WHERE stock < 0 OR stock IS NULL;
SELECT COUNT(*) FROM products;

-- Check that every order has at least one item
SELECT o.id AS order_id
FROM orders o
LEFT JOIN order_items oi ON o.id = oi.order_id
WHERE oi.order_id IS NULL;