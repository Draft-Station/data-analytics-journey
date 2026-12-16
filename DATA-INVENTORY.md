# What is inside the database

Generated from the live database by `tools/inventory.py` — re-run it any time
data is added, so this file never drifts from reality.

Database server: **MySQL 8.0.46** at `127.0.0.1:3306`, user `root`.

How the data got here: `tools/load_datasets.py` read 17 CSV files from
`reference/01_datasets/csv-files/` and loaded each one into a table.
Nothing here was typed in by hand.

## `bronze` — raw CSVs, deliberately messy (dupes, wrong types, bad dates)

| Table | One row is... | Rows | Columns |
| --- | --- | --- | --- |
| `crm_cust_info` | one raw customer record | 18,493 | cst_id, cst_key, cst_firstname, cst_lastname, cst_marital_status, cst_gndr, cst_create_date |
| `crm_prd_info` | one raw product record | 397 | prd_id, prd_key, prd_nm, prd_cost, prd_line, prd_start_dt, prd_end_dt |
| `crm_sales_details` | one raw sales line | 60,398 | sls_ord_num, sls_prd_key, sls_cust_id, sls_order_dt, sls_ship_dt, sls_due_dt, sls_sales, sls_quantity, sls_price |
| `erp_cust_az12` | one customer birthdate/gender from the ERP system | 18,483 | cid, bdate, gen |
| `erp_loc_a101` | one customer country from the ERP system | 18,484 | cid, cntry |
| `erp_px_cat_g1v2` | one product category/subcategory | 37 | id, cat, subcat, maintenance |

## `silver` — same data after cleaning

| Table | One row is... | Rows | Columns |
| --- | --- | --- | --- |
| `crm_cust_info` | one customer, cleaned | 18,484 | cst_id, cst_key, cst_firstname, cst_lastname, cst_marital_status, cst_gndr, cst_create_date, dwh_create_date |
| `crm_prd_info` | one product, cleaned | 397 | prd_id, cat_id, prd_key, prd_nm, prd_cost, prd_line, prd_start_dt, prd_end_dt, dwh_create_date |
| `crm_sales_details` | one sales line, cleaned | 60,398 | sls_ord_num, sls_prd_key, sls_cust_id, sls_order_dt, sls_ship_dt, sls_due_dt, sls_sales, sls_quantity, sls_price, dwh_create_date |
| `erp_cust_az12` | one customer birthdate/gender, cleaned | 18,483 | cid, bdate, gen, dwh_create_date |
| `erp_loc_a101` | one customer country, cleaned | 18,484 | cid, cntry, dwh_create_date |
| `erp_px_cat_g1v2` | one product category, cleaned | 37 | id, cat, subcat, maintenance, dwh_create_date |

## `gold` — clean, arranged for reporting (star schema)

| Table | One row is... | Rows | Columns |
| --- | --- | --- | --- |
| `dim_customers` | one customer (name, country, gender, birthdate) | 18,484 | customer_key, customer_id, customer_number, first_name, last_name, country, marital_status, gender, birthdate, create_date |
| `dim_products` | one product (name, category, cost, product line) | 295 | product_key, product_id, product_number, product_name, category_id, category, subcategory, maintenance, cost, product_line, start_date |
| `fact_sales` | one order line (the sales themselves) | 60,398 | order_number, product_key, customer_key, order_date, shipping_date, due_date, sales_amount, quantity, price |
| `report_customers` | one customer, pre-summarised (orders, spend, recency) | 18,482 | customer_key, customer_number, customer_name, age, age_group, customer_segment, last_order_date, recency, total_orders, total_sales, total_quantity, total_products, lifespan, avg_order_value, avg_monthly_spend |
| `report_products` | one product, pre-summarised (orders, revenue, recency) | 130 | product_key, product_name, category, subcategory, cost, last_sale_date, recency_in_months, product_segment, lifespan, total_orders, total_sales, total_quantity, total_customers, avg_selling_price, avg_order_revenue, avg_monthly_revenue |

## Rules that apply to this data

- **`bronze` is dirty on purpose.** Duplicates, blank ids, and wrong column types are the lesson, not a bug.
- **Use `gold` for analysis.** It is already deduplicated and joined.
- **`silver` is the middle step** — cleaned, but not yet shaped for reporting.
- **Never quote an estimate.** `information_schema.tables.table_rows` is a guess; the counts above are real `COUNT(*)` results.
