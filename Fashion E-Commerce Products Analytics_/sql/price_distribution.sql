
--Price Distribution by Colour

SELECT
    col.colour_name,
    AVG(f.price) AS avg_price
FROM fact_products f
JOIN dim_colour col ON f.colour_id = col.colour_id
GROUP BY col.colour_name;