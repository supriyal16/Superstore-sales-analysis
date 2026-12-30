USE superstore;

-- 1. Which sub-categories lose money?
SELECT sub_category, ROUND(SUM(sales)) AS sales, ROUND(SUM(profit)) AS profit
FROM sales
GROUP BY sub_category
ORDER BY profit;

-- 2. Do discounts affect profit?
SELECT CASE WHEN discount = 0 THEN '1. No discount'
            WHEN discount <= 0.2 THEN '2. Up to 20%'
            ELSE '3. Above 20%' END AS discount_band,
       COUNT(*) AS order_lines,
       ROUND(SUM(sales)) AS sales,
       ROUND(SUM(profit)) AS profit
FROM sales
GROUP BY discount_band
ORDER BY discount_band;

-- 3. Three worst sub-categories in each region (window function)
SELECT * FROM (
    SELECT region, sub_category, ROUND(SUM(profit)) AS profit,
           RANK() OVER (PARTITION BY region ORDER BY SUM(profit)) AS worst_rank
    FROM sales
    GROUP BY region, sub_category
) t
WHERE worst_rank <= 3;