# Superstore Sales Analysis: Where Is Profit Being Lost?

An analysis of 9,994 order lines (2014–2017) using Python, MySQL and Power BI.

![Dashboard](dashboard.png)

## Business question
Where is the store losing money, and how is discounting related to it?

## Tools
- **Python (pandas):** data cleaning and a new shipping-days column
- **MySQL:** storage and analysis, including a window function
- **Power BI:** interactive dashboard with DAX measures and a region slicer

## Key findings
- Total sales were 2.30M and profit 286K, a 12.47% margin.
- Order lines discounted above 20% lost about 135K.
- Tables lost the most of any sub-category (about 17.7K), mostly in the East (about 11K).
- Furniture lost money in the Central region (about 2.9K).
- Combined across four years, sales were highest in September, November and December.

## Recommendations
- Review discounts above 20% and require approval for them.
- Check pricing and discounting on Tables, starting with the East region.

These are associations in the data. They do not prove that discounts alone cause the losses.

## How to run
1. Download the [Superstore dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final) and place the CSV in this folder.
2. Install the packages: `pip install pandas sqlalchemy pymysql cryptography`
3. Run `python clean.py`
4. In MySQL, run `CREATE DATABASE superstore;`
5. Run `python load.py`, then the queries in `queries.sql`
6. Open `sales_dashboard.pbix` in Power BI Desktop
