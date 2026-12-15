# Week 1 — First EDA (write these yourself)

Database: MySQL `127.0.0.1:3306`, user `root` / pass `root`.
Three schemas: `bronze` (raw), `silver` (cleaned), `gold` (star schema, use this one).

Rule: no answer goes in this file until you typed it cold. If you needed docs, it stays blank.

## Schema reference

**gold** — the star schema, start here

| Table | Grain |
| --- | --- |
| `gold.fact_sales` | one row per order line |
| `gold.dim_customers` | one row per customer |
| `gold.dim_products` | one row per product |
| `gold.report_customers` | one row per customer, pre-aggregated (RFM-style) |
| `gold.report_products` | one row per product, pre-aggregated |

```
gold.fact_sales      order_number, product_key, customer_key, order_date,
                     shipping_date, due_date, sales_amount, quantity, price
gold.dim_customers   customer_key, customer_id, customer_number, first_name,
                     last_name, country, marital_status, gender, birthdate, create_date
gold.dim_products    product_key, product_id, product_number, product_name,
                     category_id, category, subcategory, maintenance, cost,
                     product_line, start_date
```

**bronze** — raw, deliberately dirty (nulls, wrong types, duplicates)

```
bronze.crm_cust_info    cst_id, cst_key, cst_firstname, cst_lastname,
                        cst_marital_status, cst_gndr, cst_create_date
bronze.crm_prd_info     prd_id, prd_key, prd_nm, prd_cost, prd_line,
                        prd_start_dt, prd_end_dt
bronze.crm_sales_details sls_ord_num, sls_prd_key, sls_cust_id, sls_order_dt,
                        sls_ship_dt, sls_due_dt, sls_sales, sls_quantity, sls_price
bronze.erp_cust_az12    cid, bdate, gen
bronze.erp_loc_a101     cid, cntry
bronze.erp_px_cat_g1v2  id, cat, subcat, maintenance
```

`silver.*` = same columns as `bronze.*`, cleaned, plus `dwh_create_date`.

Row counts: `fact_sales` 60,398 · `dim_customers` 18,484 · `dim_products` 295 · `bronze.crm_cust_info` 18,493 (9 more than silver: 8 duplicate `cst_id` rows + 1 blank-`cst_id` row that gets dropped).

## The six queries

Write each one in a ` ```sql ` block under its heading, then one sentence on what it told you.

### 1. Row count of every table in `gold`
Hint: `information_schema.tables` has `table_rows`, but it's an estimate. Count for real.

```sql

```

### 2. Grain check
Prove `gold.fact_sales` is one row per order line and not one row per order. How many distinct orders vs rows?

```sql

```

### 3. Date range + nulls
Min/max `order_date` in `fact_sales`, and how many rows have a NULL in `customer_key`, `sales_amount`, or `price`.

```sql

```

### 4. Cardinality
How many distinct countries, product categories, and product lines exist? One query, three columns.

```sql

```

### 5. Distribution
Revenue by product category, highest first. Include order count and average order line value.

```sql

```

### 6. Sanity check
Does `fact_sales` add up? Compare `SUM(sales_amount)` to `SUM(quantity * price)`. If they differ, count how many rows disagree.

```sql

```

## Wrap-up (5 sentences, plain English)

What does this data contain, over what period, and what is already broken in it?

