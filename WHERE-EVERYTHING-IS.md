# Where everything is, and what each tool opens

Read this once. It explains why you never "open a table" and why the paste command works.

## The 30-second map

There are three layers. Most confusion comes from mixing them up.

| Layer | What it is | Example on your machine |
| --- | --- | --- |
| 1. A file | text on disk, you own it, any program can open it | `reference\01_datasets\csv-files\gold.dim_customers.csv` |
| 2. The server | a background program that stores tables and answers questions | MySQL 8.0.46, service `MySQL80`, port 3306 |
| 3. A client | a window that talks to the server | `mysql.exe`, Workbench, DataGrip |

A **table is not a file you open**. A table lives inside the server. Clients are just different windows onto that server.

## Layer 1 — the files you can double-click

```
E:\data-analytics-journey\reference\01_datasets\csv-files\
    bronze.crm_cust_info.csv
    gold.dim_customers.csv
    ... 17 files in total
```

A `.csv` is plain text: one line per row, commas between columns. Excel opens these. Nothing else needed.

These files are a **copy of the source material**. The server has its own copy, so the tables still exist if these files move.

## Layer 2 — the server

MySQL copied each CSV into its own storage when I ran `tools/load_datasets.py`:

```
C:\ProgramData\MySQL\MySQL Server 8.0\Data\          <- server's private storage
    bronze\
    silver\
    gold\
        dim_customers.ibd        <- the customers table, in MySQL's format
        fact_sales.ibd
        ...
```

- That folder is **admin-protected and must never be edited by hand.** Opening a `.ibd` in Excel corrupts the table. If you want to see the data, use a client. That is the entire reason clients exist.
- The server runs as the Windows service `MySQL80`. It answers on `127.0.0.1:3306`.
- Your credentials: user `root`, password `root`.

## Layer 3 — three clients, same data

All three connect to the same server. Pick whichever you enjoy.

### A. Command line (`mysql.exe`)

```
"C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe" -u root -proot gold
```

Word by word:

| Part | Meaning |
| --- | --- |
| `"...\mysql.exe"` | run this program |
| `-u root` | user = root |
| `-proot` | password = root (no space after `-p`) |
| `gold` | start with the `gold` folder selected, so you can write `dim_customers` instead of `gold.dim_customers` |

Black screen, no mouse, everything typed. Good for learning, because nothing is hidden from you.

### B. MySQL Workbench (installed)

`C:\Program Files\MySQL\MySQL Workbench 8.0\MySQLWorkbench.exe`

1. Open it → the home screen shows a box "MySQL Connections" → click the `+` next to it.
2. Connection Name: `local`
3. Hostname: `127.0.0.1` Port: `3306`
4. Username: `root`
5. Click **Store in Vault** → type `root` → OK
6. Double-click `local`.
7. Left panel = **SCHEMAS**: expand `gold` → `Tables` → double-click `dim_customers`.
8. Top toolbar has a **query tab** (the icon with `SQL+`). Type SQL there, press the lightning bolt to run.

Workbench is the friendliest of the three: you can click a table and see rows without typing anything.

#### The three errors you will hit in Workbench

| Error | What you typed | Why it fails | Fix |
| --- | --- | --- | --- |
| `1046 No database selected` | `SELECT * FROM dim_customers;` | Workbench doesn't know which schema to look in | double-click `gold` in the left panel until it is **bold**, or type `USE gold;` first |
| `1049 Unknown database 'dim_customers'` | `use dim_customers` | `USE` takes a **schema** (folder), not a table | `USE gold;` |
| `1064 syntax error` | `use table dim_customers` | there is no `USE TABLE` in SQL | `USE gold;` then `SELECT * FROM dim_customers;` |

Rule: **`USE` picks a folder. `SELECT` reads a table.** Two different things.

#### Fastest way, no typing

1. Double-click `gold` in the left panel — it turns bold.
2. Right-click `dim_customers` → **Select Rows – Limit 1000**.
3. Workbench writes `SELECT * FROM gold.dim_customers LIMIT 0, 1000` for you and runs it.

That is the efficient path. Use it to explore, then type the query yourself to learn it.

### C. DataGrip (installed, 2026.2.3)

1. Open DataGrip → **File → New → Data Source → MySQL**.
2. Host `127.0.0.1`, Port `3306`, User `root`, Password `root`.
3. If it complains about a missing driver, click **Download** in the same dialog (one-time).
4. **Test Connection** → **OK**.
5. Expand the data source → `gold` → `dim_customers` → double-click to see rows.
6. `Ctrl+Enter` runs the query in the editor. DataGrip also autocompletes table and column names as you type — useful once you know the basics.

### D. Excel

Excel opens **files**, not databases. Two different actions:

- **To look at the CSV**: open the file. `File → Open`, paste `E:\data-analytics-journey\reference\01_datasets\csv-files\gold.dim_customers.csv`. This is layer 1, disconnected from the server. Changes you make here do **not** touch the database.
- **To pull from MySQL into Excel**: `Data → Get Data → From Database → From MySQL Database`, server `127.0.0.1`, database `gold`. This needs the MySQL connector installed; if it's missing, Excel offers a download link. This is layer 3, and Refresh re-reads the server.

## Why `SELECT * FROM dim_customers LIMIT 5;` works

You are not opening a file. You are sending a sentence to the server:

| Piece | Meaning |
| --- | --- |
| `SELECT` | give me |
| `*` | all columns |
| `FROM dim_customers` | from the table named dim_customers (in `gold`, because that's the schema you connected to) |
| `LIMIT 5` | only the first 5 rows |
| `;` | end of sentence, run it |

The server looks up `gold.dim_customers`, reads rows, sends 5 back. That's it. No file was opened, no spreadsheet was involved.

## Which tool for what

| Job | Tool |
| --- | --- |
| Learning SQL, seeing exactly what is sent | command line |
| Clicking around, eyeballing data, small edits | Workbench |
| Writing long queries with autocomplete | DataGrip |
| Numbers, pivots, quick charts on an export | Excel |
| Anything over ~50k rows or that must be re-run | SQL, not Excel |

## The one-sentence version

Files are copied **into** the server once; after that the server owns the data, and Workbench, DataGrip, the command line and Excel are all just different windows looking at it.
