# NEXT — one task only

**Session 1, task 2 of 4. Ticks: `State the grain of a table in one sentence` + `Spot which table is a fact and which are dimensions`.**

## Why this exists

The grain is the answer to **"one row = one what?"**. If you get it wrong, every total is wrong while looking right. Example: if one row in `fact_sales` were one *order*, then counting rows would count orders. If it's one *order line*, counting rows counts lines, and one order with 3 products counts 3 times. Same data, different question — and only the grain tells you which question you're answering.

## Do this — in Workbench, `gold` selected

Type and run (`Ctrl+Enter`):

```sql
SELECT COUNT(*) AS rows_, COUNT(DISTINCT order_number) AS orders_
FROM fact_sales;
```

```sql
SELECT order_number, COUNT(*) AS lines_
FROM fact_sales
GROUP BY order_number
ORDER BY lines_ DESC
LIMIT 3;
```

```sql
SELECT COUNT(*) AS rows_, COUNT(DISTINCT product_key) AS products_sold
FROM fact_sales;
```

## Then answer

1. **`fact_sales`: one row = one ___**? (Rows vs distinct orders tells you.)
2. **`dim_products`: one row = one ___?** (Look at it: click it in the left panel.)
3. **Which of the five `gold` tables is the fact, and which are dimensions?**
4. **Why are `dim_products` and `fact_sales`'s product count different numbers?** (295 vs 130 — what does that mean?)

Short answers, your words. Point 4 is the interesting one.

No syntax hints from me this time on purpose: the three queries above are complete, so you only have to run them and read the output.
