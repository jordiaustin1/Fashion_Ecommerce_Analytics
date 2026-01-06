-- Price statistics per category

SELECT
    c.category_name,
    MIN(f.price) AS min_price,
    MAX(f.price) AS max_price,
    AVG(f.price) AS avg_price
FROM fact_products f
JOIN dim_product p ON f.product_id = p.product_id
JOIN dim_category c ON p.category_id = c.category_id
GROUP BY c.category_name
ORDER BY avg_price DESC;


