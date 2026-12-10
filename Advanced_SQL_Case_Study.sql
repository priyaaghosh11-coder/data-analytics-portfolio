CREATE DATABASE IF NOT EXISTS
business_analytics_advanced;

USE business_analytics_advanced;

CREATE TABLE customers(
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(50),
    city VARCHAR(50),
    country VARCHAR(50),
    signup_date DATE
);

CREATE TABLE orders(
    order_id INT PRIMARY KEY,
    customer_id INT,
    order_date DATE,
    order_status VARCHAR(30),
    FOREIGN KEY(customer_id)
    REFERENCES customers(customer_id)
);

CREATE TABLE products(
    product_id INT PRIMARY KEY,
    product_name VARCHAR(100),
    category VARCHAR(50),
    price DECIMAL(10,2),
    cost_price DECIMAL(10,2)
); 


CREATE TABLE order_items(
    order_item_id INT PRIMARY KEY,
    order_id INT,
    product_id INT,
    quantity INT,
    unit_price DECIMAL(10,2),

    FOREIGN KEY (order_id)
    REFERENCES orders(order_id),

    FOREIGN KEY (product_id)
    REFERENCES products(product_id)
);

INSERT INTO customers
(customer_id, customer_name, city, country, signup_date)
VALUES
(1, 'Aarav Sharma', 'Mumbai', 'India', '2025-01-15'),
(2, 'Emma Wilson', 'New York', 'USA', '2025-02-10'),
(3, 'Oliver Brown', 'London', 'UK', '2025-02-18'),
(4, 'Ananya Roy', 'Kolkata', 'India', '2025-03-05'),
(5, 'Sophia Miller', 'Toronto', 'Canada', '2025-03-20'),
(6, 'Liam Davis', 'Sydney', 'Australia', '2025-04-02'),
(7, 'Ishita Sen', 'Delhi', 'India', '2025-04-15'),
(8, 'Noah Taylor', 'Chicago', 'USA', '2025-05-01'),
(9, 'Mia Anderson', 'London', 'UK', '2025-05-12'),
(10, 'Rohan Das', 'Kolkata', 'India', '2025-06-08');

INSERT INTO orders
(order_id, customer_id, order_date, order_status)
VALUES
(101, 1, '2025-07-01', 'Completed'),
(102, 2, '2025-07-03', 'Completed'),
(103, 3, '2025-07-05', 'Completed'),
(104, 4, '2025-07-08', 'Pending'),
(105, 5, '2025-07-10', 'Completed'),
(106, 1, '2025-07-12', 'Completed'),
(107, 6, '2025-07-15', 'Cancelled'),
(108, 7, '2025-07-18', 'Completed'),
(109, 8, '2025-07-20', 'Completed'),
(110, 9, '2025-07-22', 'Completed'),
(111, 10, '2025-07-25', 'Completed'),
(112, 2, '2025-07-28', 'Completed'),
(113, 4, '2025-08-02', 'Completed'),
(114, 5, '2025-08-05', 'Pending'),
(115, 1, '2025-08-08', 'Completed'),
(116, 7, '2025-08-12', 'Completed'),
(117, 3, '2025-08-15', 'Completed'),
(118, 8, '2025-08-20', 'Cancelled'),
(119, 10, '2025-08-23', 'Completed'),
(120, 6, '2025-08-27', 'Completed');

INSERT INTO products
(product_id, product_name, category, price, cost_price)
VALUES
(201, 'Laptop', 'Electronics', 75000, 60000),
(202, 'Smartphone', 'Electronics', 35000, 27000),
(203, 'Headphones', 'Electronics', 3000, 1800),
(204, 'Office Chair', 'Furniture', 8500, 6000),
(205, 'Desk', 'Furniture', 12000, 8500),
(206, 'Running Shoes', 'Fashion', 4500, 2800),
(207, 'Backpack', 'Fashion', 2500, 1400),
(208, 'Wrist Watch', 'Accessories', 6000, 3500),
(209, 'Water Bottle', 'Accessories', 800, 350),
(210, 'Tablet', 'Electronics', 28000, 22000);

INSERT INTO order_items
(order_item_id, order_id, product_id, quantity, unit_price)
VALUES
(1, 101, 201, 1, 75000),
(2, 101, 203, 2, 3000),
(3, 102, 202, 1, 35000),
(4, 102, 208, 1, 6000),
(5, 103, 206, 2, 4500),
(6, 104, 204, 1, 8500),
(7, 105, 205, 1, 12000),
(8, 105, 207, 2, 2500),
(9, 106, 210, 1, 28000),
(10, 106, 203, 1, 3000),
(11, 107, 201, 1, 75000),
(12, 108, 206, 1, 4500),
(13, 108, 209, 3, 800),
(14, 109, 202, 2, 35000),
(15, 110, 208, 2, 6000),
(16, 111, 204, 2, 8500),
(17, 112, 203, 3, 3000),
(18, 113, 205, 2, 12000),
(19, 114, 207, 1, 2500),
(20, 115, 201, 1, 75000),
(21, 116, 210, 2, 28000),
(22, 117, 206, 1, 4500),
(23, 118, 202, 1, 35000),
(24, 119, 209, 5, 800),
(25, 120, 208, 1, 6000);


SELECT DATABASE();
SHOW TABLES;
SELECT COUNT(*) FROM customers;
SELECT COUNT(*) FROM orders;
SELECT COUNT(*) FROM products;
SELECT COUNT(*) FROM order_items;

SELECT 
c.customer_name,
o.order_id,
o.order_date,
p.product_name,
oi.quantity,
oi.unit_price,
oi.quantity*oi.unit_price AS item_revenue
FROM customers c
INNER JOIN orders o 
ON c.customer_id=o.customer_id
INNER JOIN order_items oi
ON o.order_id=oi.order_id
INNER JOIN products p
ON oi.product_id=p.product_id
WHERE o.order_status='Completed';

SELECT
    c.customer_name,
    SUM(oi.quantity * oi.unit_price) AS total_revenue
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
JOIN order_items oi
    ON o.order_id = oi.order_id
WHERE o.order_status = 'Completed'
GROUP BY c.customer_id, c.customer_name
ORDER BY total_revenue DESC;

SELECT
    p.product_name,
    SUM(oi.quantity) AS units_sold,
    SUM(oi.quantity * oi.unit_price) AS revenue
FROM products p
JOIN order_items oi ON p.product_id = oi.product_id
JOIN orders o ON oi.order_id = o.order_id
WHERE o.order_status = 'Completed'
GROUP BY p.product_id, p.product_name
ORDER BY units_sold DESC;

SELECT
    p.category,
    SUM(oi.quantity * (oi.unit_price - p.cost_price)) AS total_profit
FROM products p
JOIN order_items oi ON p.product_id = oi.product_id
JOIN orders o ON oi.order_id = o.order_id
WHERE o.order_status = 'Completed'
GROUP BY p.category
ORDER BY total_profit DESC;

#SELECT DATE_FORMAT(o.order_date,'%Y-%m')

SELECT
    DATE_FORMAT(o.order_date, '%Y-%m') AS sales_month,
    SUM(oi.quantity * oi.unit_price) AS monthly_revenue
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.order_status = 'Completed'
GROUP BY DATE_FORMAT(o.order_date, '%Y-%m')
ORDER BY sales_month;

WITH customer_revenue AS (
    SELECT
        c.customer_name,
        SUM(oi.quantity * oi.unit_price) AS revenue
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    JOIN order_items oi ON o.order_id = oi.order_id
    WHERE o.order_status = 'Completed'
    GROUP BY c.customer_id, c.customer_name
),
ranked_customers AS (
    SELECT
        customer_name,
        revenue,
        DENSE_RANK() OVER (ORDER BY revenue DESC) AS customer_rank
    FROM customer_revenue
)
SELECT *
FROM ranked_customers
WHERE customer_rank <= 5;

SELECT
    COUNT(DISTINCT o.order_id) AS completed_orders,
    COUNT(DISTINCT o.customer_id) AS active_customers,
    SUM(oi.quantity * oi.unit_price) AS total_revenue,
    SUM(oi.quantity * (oi.unit_price - p.cost_price)) AS total_profit,
    SUM(oi.quantity) AS total_units_sold
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id
WHERE o.order_status = 'Completed';


