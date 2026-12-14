"""Load the DataWithBaraa sales CSVs into MySQL.

Creates three databases (bronze, silver, gold) so course queries like
`SELECT * FROM bronze.crm_cust_info` work unchanged.

Types are inferred per column: INT / DECIMAL(18,4) / DATE / VARCHAR(255).
Empty strings become NULL.

Run:  python tools/load_datasets.py
Needs: pip install pymysql
"""

import csv
import os
import re
import sys
from collections import Counter

import pymysql

ROOT = r"E:\data-analytics-journey\reference\01_datasets\csv-files"

TABLES = [
    "bronze.crm_cust_info",
    "bronze.crm_prd_info",
    "bronze.crm_sales_details",
    "bronze.erp_cust_az12",
    "bronze.erp_loc_a101",
    "bronze.erp_px_cat_g1v2",
    "silver.crm_cust_info",
    "silver.crm_prd_info",
    "silver.crm_sales_details",
    "silver.erp_cust_az12",
    "silver.erp_loc_a101",
    "silver.erp_px_cat_g1v2",
    "gold.dim_customers",
    "gold.dim_products",
    "gold.fact_sales",
    "gold.report_customers",
    "gold.report_products",
]

INT_RE = re.compile(r"^-?\d+$")
DEC_RE = re.compile(r"^-?\d+\.\d+$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def infer(col_values):
    vals = [v.strip() for v in col_values if v and v.strip()]
    if not vals:
        return "VARCHAR(255)"
    if all(INT_RE.match(v) for v in vals):
        return "BIGINT"
    if all(INT_RE.match(v) or DEC_RE.match(v) for v in vals):
        return "DECIMAL(18,4)"
    if all(DATE_RE.match(v) for v in vals):
        return "DATE"
    return "VARCHAR(255)"


def clean(value, sql_type):
    v = value.strip() if value is not None else ""
    if v == "":
        return None
    if sql_type == "DATE":
        return v if DATE_RE.match(v) else None
    return v


def main():
    conn = pymysql.connect(host="127.0.0.1", user="root", password="root",
                           charset="utf8mb4", autocommit=True)
    cur = conn.cursor()

    for schema in {"bronze", "silver", "gold"}:
        cur.execute(f"CREATE DATABASE IF NOT EXISTS `{schema}` "
                    "CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci")

    total = 0
    for full in TABLES:
        schema, table = full.split(".", 1)
        path = os.path.join(ROOT, full + ".csv")

        with open(path, newline="", encoding="utf-8-sig") as fh:
            reader = csv.reader(fh)
            header = next(reader)
            rows = [r for r in reader if r]

        cols = [h.strip() for h in header]
        types = [infer([r[i] for r in rows if i < len(r)]) for i in range(len(cols))]

        ddl_cols = ",\n  ".join(f"`{c}` {t}" for c, t in zip(cols, types))
        cur.execute(f"DROP TABLE IF EXISTS `{schema}`.`{table}`")
        cur.execute(f"CREATE TABLE `{schema}`.`{table}` (\n  {ddl_cols}\n) "
                    "ENGINE=InnoDB DEFAULT CHARSET=utf8mb4")

        placeholders = ",".join(["%s"] * len(cols))
        sql = (f"INSERT INTO `{schema}`.`{table}` "
               f"({','.join('`' + c + '`' for c in cols)}) VALUES ({placeholders})")
        data = [[clean(r[i] if i < len(r) else "", types[i]) for i in range(len(cols))]
                for r in rows]

        for start in range(0, len(data), 1000):
            cur.executemany(sql, data[start:start + 1000])

        total += len(data)
        print(f"OK    {full:<28} {len(data):>7} rows   "
              f"({Counter(types).most_common(3)})")

    print(f"\nImported {len(TABLES)} tables, {total} rows total.")
    conn.close()


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # noqa: BLE001
        print(f"FAILED: {type(exc).__name__}: {exc}", file=sys.stderr)
        sys.exit(1)
