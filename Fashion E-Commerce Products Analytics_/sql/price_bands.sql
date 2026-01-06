-- Price bands analysis
SELECT
    c.category_name,
    CASE
        WHEN f.price < 100000 THEN 'Low'
        WHEN f.price BETWEEN 100000 AND 300000 THEN 'Medium'
        ELSE 'High'
    END AS price_band,
    COUNT(*) AS total_products
FROM fact_products f
JOIN dim_product p ON f.product_id = p.product_id
JOIN dim_category c ON p.category_id = c.category_id
GROUP BY c.category_name, price_band
ORDER BY c.category_name;
