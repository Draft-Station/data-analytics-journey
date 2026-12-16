"""Write DATA-INVENTORY.md from whatever is actually in MySQL right now.

Nothing here is hardcoded except the plain-English descriptions.
Run:  python tools/inventory.py
"""

import pymysql

OUT = r"E:\data-analytics-journey\DATA-INVENTORY.md"

SCHEMAS = {
    "bronze": "raw CSVs, deliberately messy (dupes, wrong types, bad dates)",
    "silver": "same data after cleaning",
    "gold": "clean, arranged for reporting (star schema)",
}

# One line per table: what a single ROW means. This is the "grain".
DESCRIPTIONS = {
    ("bronze", "crm_cust_info"): "one raw customer record",
    ("bronze", "crm_prd_info"): "one raw product record",
    ("bronze", "crm_sales_details"): "one raw sales line",
    ("bronze", "erp_cust_az12"): "one customer birthdate/gender from the ERP system",
    ("bronze", "erp_loc_a101"): "one customer country from the ERP system",
    ("bronze", "erp_px_cat_g1v2"): "one product category/subcategory",
    ("silver", "crm_cust_info"): "one customer, cleaned",
    ("silver", "crm_prd_info"): "one product, cleaned",
    ("silver", "crm_sales_details"): "one sales line, cleaned",
    ("silver", "erp_cust_az12"): "one customer birthdate/gender, cleaned",
    ("silver", "erp_loc_a101"): "one customer country, cleaned",
    ("silver", "erp_px_cat_g1v2"): "one product category, cleaned",
    ("gold", "dim_customers"): "one customer (name, country, gender, birthdate)",
    ("gold", "dim_products"): "one product (name, category, cost, product line)",
    ("gold", "fact_sales"): "one order line (the sales themselves)",
    ("gold", "report_customers"): "one customer, pre-summarised (orders, spend, recency)",
    ("gold", "report_products"): "one product, pre-summarised (orders, revenue, recency)",
}


def main():
    conn = pymysql.connect(host="127.0.0.1", user="root", password="root",
                           charset="utf8mb4", autocommit=True)
    cur = conn.cursor()

    lines = [
        "# What is inside the database",
        "",
        "Generated from the live database by `tools/inventory.py` — re-run it any time",
        "data is added, so this file never drifts from reality.",
        "",
        "Database server: **MySQL 8.0.46** at `127.0.0.1:3306`, user `root`.",
        "",
        "How the data got here: `tools/load_datasets.py` read 17 CSV files from",
        "`reference/01_datasets/csv-files/` and loaded each one into a table.",
        "Nothing here was typed in by hand.",
        "",
    ]

    for schema, purpose in SCHEMAS.items():
        cur.execute(
            "SELECT table_name FROM information_schema.tables "
            "WHERE table_schema=%s ORDER BY table_name", (schema,))
        tables = [r[0] for r in cur.fetchall()]
        if not tables:
            continue

        lines += [f"## `{schema}` — {purpose}", "",
                  "| Table | One row is... | Rows | Columns |",
                  "| --- | --- | --- | --- |"]

        for t in tables:
            cur.execute(f"SELECT COUNT(*) FROM `{schema}`.`{t}`")
            count = cur.fetchone()[0]
            cur.execute(
                "SELECT column_name FROM information_schema.columns "
                "WHERE table_schema=%s AND table_name=%s ORDER BY ordinal_position",
                (schema, t))
            cols = [r[0] for r in cur.fetchall()]
            desc = DESCRIPTIONS.get((schema, t), "—")
            lines.append(
                f"| `{t}` | {desc} | {count:,} | {', '.join(cols)} |")
        lines.append("")

    lines += [
        "## Rules that apply to this data",
        "",
        "- **`bronze` is dirty on purpose.** Duplicates, blank ids, and wrong "
        "column types are the lesson, not a bug.",
        "- **Use `gold` for analysis.** It is already deduplicated and joined.",
        "- **`silver` is the middle step** — cleaned, but not yet shaped for reporting.",
        "- **Never quote an estimate.** `information_schema.tables.table_rows` is a "
        "guess; the counts above are real `COUNT(*)` results.",
    ]

    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")

    print(f"wrote {OUT}")
    conn.close()


if __name__ == "__main__":
    main()
