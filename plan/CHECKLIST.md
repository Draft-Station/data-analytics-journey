# Data Analytics — Master Progress Checklist

**How to use this file**

| Mark | Meaning |
| --- | --- |
| `[ ]` | Pending — still to learn |
| `[x]` | Done — you can do the test without notes |
| `[-]` | Skipped — you already know it cold |

Rule: tick `[x]` only if you can do the item **without looking it up**. If you needed notes, it stays `[ ]`.
Rule: `[-]` means you proved it once, cold. Not "I think I've seen this".

Progress: `Setup 14/15 · Excel _/20 · Week 1 1/31 · Week 2 _/20 · Week 3 _/41 · Week 4 _/15 · Week 5 _/24 · Week 6 _/10 · Total 15/176`

---

## The Revert Rule

Learning decays. A tick can be **taken back**, and that is the normal state of this file — not a failure.

**When the same kind of query comes back later and you can't do it cold:**

1. Flip that box from `[x]`/`[-]` back to `[ ]` **the same day**. Don't negotiate.
2. Add one line to `notes/reverts.md`: date, item, what you were doing, what exactly stalled.
3. That item now needs **3 cold successes on 3 different days** before it can be re-ticked.

**What counts as "got it" — called 3-cold:**

| Rep | When | Pass condition |
| --- | --- | --- |
| Rep 1 | the day you relearn it | solved with the reference closed |
| Rep 2 | +2 days | solved again with no notes |
| Rep 3 | +7 days | solved again, and you can say *why* the query works |

One success proves the topic is warm, not learned. Three successes across three days proves it stuck. Until then the box stays `[ ]`.

**This loop is designed to repeat.** An item that reverted and came back three times is worth more than ten items ticked once — it is the one you will get asked in an interview.

**Never do this:** keep a box ticked because you "technically did it in week 2". The file is a record of what you can do *today*.

---

## Re-test schedule (built into the plan, not extra work)

| Checkpoint | Length | What gets re-tested |
| --- | --- | --- |
| Week 2, day 1 | 10 min | Week 1: joins, `GROUP BY` + `HAVING`, subquery in `WHERE` |
| Week 3, day 1 | 10 min | Week 1: CTEs and `CASE WHEN` (now inside pandas work) |
| Week 4, day 1 | 15 min | Week 2: `ROW_NUMBER`, `LAG`, running total |
| Week 5, day 1 | 10 min | Week 1–2: aggregation that feeds a DAX measure |
| Week 6, day 1 | 30 min | Mixed pass: 1 join, 1 window, 1 CTE chain, 1 A/B interpretation |

Each checkpoint is 3–4 questions you write yourself from the week you're re-testing. If you can't write the question, you don't know the topic — that is also a revert.

---

## Week 0 — Setup (do once, ~2 h)

- [x] Python 3.12+ installed (`python --version` → 3.14.7 on `C:\Python314`)
- [x] VS Code installed (1.149.0)
- [x] VS Code has the Python + Jupyter extensions enabled (`ms-toolsai.jupyter`)
- [x] A `.ipynb` opens in VS Code with the Python 3.14 kernel selected (kernel `data-analytics` → `C:\Python314\python.exe`; notebook executes headless, verified)
- [x] First notebook cell runs `import pandas as pd; pd.__version__` → `3.1.2` (verified: `00-environment-check.ipynb` → `(18493, 7)`, `rows_in_fact_sales: 60398`)
- [x] Git installed (`git --version` → 2.55.0)
- [x] GitHub account exists and you can log in (gh CLI authed as `Draft-Station`)
- [x] Repo `data-analytics-journey` created on GitHub (public, pushed)
- [x] Repo cloned locally, `git status` runs clean
- [x] SQL engine installed: MySQL 8.0.46, service `MySQL80` running on port 3306
- [x] You can connect to the DB and run `SELECT 1` (`root` / `root` @ 127.0.0.1:3306)
- [x] Sales database loaded from the DataWithBaraa `01_datasets` folder — 17 tables, 330,364 rows in `bronze` / `silver` / `gold`
- [x] Folder structure committed: `01-sql/ 02-solo/ 03-bi/ plan/`
- [x] `notes/blockers.md` created (park questions here after 30 min stuck)
- [x] You have made one commit and pushed it

---

## Side quest — Spreadsheet literacy (spare 45-min blocks, does not block Week 1)

**This is not a gate.** It sits here because it belongs before SQL conceptually, but it is deliberately a side quest: Week 1 proceeds in parallel. Do these in spare blocks, one group at a time. Nothing here is a prerequisite for SQL.

Placed here on purpose: **before** SQL, because interviewers assume spreadsheet fluency and it costs one day, not one week. What changes is *what* Excel is used for — consumption, not cleaning.

### Which tool — decide before you open anything

| Your situation | Tool | Why |
| --- | --- | --- |
| One answer, one time, under ~50k rows | Excel pivot / `SUMIFS` | fastest path from question to number |
| Joining a small reference table by hand | Excel `XLOOKUP` | the lookup table is 20 rows |
| The same clean-up next month | **Power Query** | one refresh, zero retyping |
| Over ~50k rows, or needs charts / tests / stats | **pandas in a notebook** | memory, speed, reproducible |
| Answer must be reviewed, versioned, or shared | **SQL in this repo** | diffable, auditable |

Rule: **if you would have to do it again, it is not an Excel job.**

> Why this block is 4 hours and not a week: `Remove Duplicates` on `bronze.crm_cust_info` (18,493 rows) throws *"There isn't enough memory to complete this action"* on three separate devices. It is not the hardware. Run through Excel's own engine on the same file, the same operation deletes 8 rows in under a second. 18,493 × 7 cells is a fraction of a percent of what Excel holds; the **dialog** is the broken part. So: Power Query for cleaning, pivots for answers. The bug is logged in `notes/blockers.md` instead of being fought.

### Structure and hygiene
- [ ] Convert a range to a real Table (`Ctrl+T`) and explain why structured references beat `$A$1:$Z999`
- [ ] `Ctrl+End` to find the last used cell — the check that catches a bloated sheet before it breaks anything
- [ ] `Text to Columns`, and `TRIM` / `CLEAN` in a helper column then paste-values back
- [ ] Data Validation dropdown on one column, and Conditional Formatting to flag a bad value

### Lookup and aggregate
- [ ] `XLOOKUP` on a single key
- [ ] `VLOOKUP` and its two hard limits (left-only, breaks when a column is inserted)
- [ ] `XLOOKUP` with `if_not_found` instead of wrapping it in `IFERROR`
- [ ] `SUMIFS` / `COUNTIFS` / `AVERAGEIFS` with two or more criteria
- [ ] `IF` / `IFS` — one level of nesting max, and know when to switch to a lookup table instead

### Pivot tables
- [ ] Build a pivot: row field, value field, filter field
- [ ] Show value as % of grand total, and group a date column into months
- [ ] Add a slicer, change the source data, and refresh without rebuilding the pivot
- [ ] Produce the **same number** twice: once with a pivot, once with `SUMIFS`. They must match.

### Power Query — the part that replaces manual cleaning
- [ ] `Data → Get Data → From Text/CSV` → change types, remove columns → `Close & Load`
- [ ] Remove duplicates on `cst_id` in Power Query — result must be **18,485 rows** (18,493 − 8)
- [ ] Merge two queries on a key
- [ ] Refresh proof: add one row to the source CSV, hit `Refresh All`, and the row count changes with no manual work

### The comparison task (the whole point)
- [ ] Clean `bronze.crm_cust_info` in Power Query: dedupe `cst_id`, trim names, normalise `cst_gndr` and `cst_marital_status`, drop the blank-`cst_id` rows. Land on **18,484 rows**.
- [ ] Time it. In Week 3, do the identical job in pandas and time that.
- [ ] 3 sentences: which one would you redo next month, and why

**Explicitly skip:** VBA and macros, financial modelling, Excel charts (Power BI does charts better), pivot charts, what-if analysis. None of it is on the 6-week critical path.

---

## Week 1 — SQL Fundamentals

Source: DataWithBaraa `01`–`06`

### Data literacy
- [x] Read a schema: list every table, its primary key, its row count (Workbench `gold`: 5 tables; `dim_customers` 18,484 · `dim_products` 295 · `fact_sales` 60,398 · `report_customers` 18,482 · `report_products` 130)
- [ ] State the **grain** of a table in one sentence ("one row = one order line")
- [ ] Spot which table is a fact and which are dimensions
- [ ] Profile a table: row count, distinct counts, min/max dates, null count per column

### Querying basics
- [ ] `SELECT` named columns instead of `*`
- [ ] Aliases with `AS` applied to columns and tables
- [ ] `DISTINCT` to list unique values of a column
- [ ] `WHERE` with `= <> > < >= <=`
- [ ] `WHERE` with `BETWEEN`, `IN`, `LIKE` (and know `%` vs `_`)
- [ ] Combine conditions with `AND`/`OR` using parentheses correctly
- [ ] `NULL` semantics: `NULL = NULL` is not true; use `IS NULL` / `IS NOT NULL`
- [ ] `ORDER BY` one and multiple columns, `ASC`/`DESC`

### Aggregation
- [ ] `COUNT(*)` vs `COUNT(column)` — know the difference and why it matters
- [ ] `SUM`, `AVG`, `MIN`, `MAX`, `ROUND`
- [ ] `GROUP BY` on one column
- [ ] `GROUP BY` on two or more columns
- [ ] `HAVING` vs `WHERE` — know which runs before grouping
- [ ] `COUNT(DISTINCT x)` for unique customers/products

### Joins
- [ ] `INNER JOIN` two tables on one key
- [ ] `LEFT JOIN` and using it to find **unmatched** rows (anti-join pattern)
- [ ] `RIGHT JOIN` and `FULL OUTER JOIN` — know when each is right
- [ ] Join three or more tables in one query
- [ ] Join on a composite key (two conditions in `ON`)
- [ ] Detect join fan-out (duplicated rows) and fix it

### Structuring queries
- [ ] Subquery in `WHERE` using `IN` and `EXISTS`
- [ ] Subquery in `FROM` (derived table)
- [ ] One CTE with `WITH`
- [ ] Two chained CTEs (each builds on the last)
- [ ] `CASE WHEN` to bucket values into groups
- [ ] Date filtering with a range, and extracting year/month

### Deliverable
- [ ] `01-sql/01-eda.md` committed: 6 queries you wrote yourself + 5 sentences on what the data contains

---

## Week 2 — SQL Advanced & Reporting

Source: DataWithBaraa `07`–`13`

### Window functions
- [ ] Anatomy of `OVER (PARTITION BY ... ORDER BY ...)` — explain each clause
- [ ] `ROW_NUMBER` vs `RANK` vs `DENSE_RANK` — know when each differs
- [ ] Top-N per group using `ROW_NUMBER` in a CTE
- [ ] Deduplicate a table with `ROW_NUMBER` + filter
- [ ] `LAG` / `LEAD` to compare a row to the previous one

### Business metrics
- [ ] Month-over-month change (% and absolute)
- [ ] Year-over-year comparison on the same month
- [ ] Running total (cumulative sum) with a window
- [ ] Moving average over a fixed window (e.g. 3-month)
- [ ] Part-to-whole: each row's share of the total using a window `SUM`
- [ ] `NTILE` or percentile bucketing to rank customers
- [ ] Segment customers into value tiers
- [ ] Rank products/customers by revenue with ties handled
- [ ] Pivot with conditional aggregation (`SUM(CASE WHEN ...)`)
- [ ] Cohort grouping by first-purchase month

### Reading performance
- [ ] Read an execution plan / `EXPLAIN` and name the slowest step
- [ ] Know what an index does and when a scan beats a seek

### Deliverable
- [ ] `01-sql/02-reports.sql` committed: customer report + product report
- [ ] Each report has a short findings write-up (3 bullets each)
- [ ] Queries readable: named CTEs, consistent formatting, no `SELECT *`

---

## Week 3 — Solo Project + A/B Testing

### Statistics
- [ ] Define a metric precisely (numerator, denominator, unit of analysis)
- [ ] State a null and alternative hypothesis for an experiment
- [ ] Run a two-proportion z-test (by hand or library) and get a p-value
- [ ] Explain what a p-value is **not** (not the probability the hypothesis is true)
- [ ] Interpret α = 0.05 and what "significant" does and doesn't mean
- [ ] Build a confidence interval for a difference between two rates
- [ ] Explain why sample size and power matter before you run a test
- [ ] Name the multiple-comparisons trap and one way to handle it
- [ ] Distinguish statistical significance from practical effect size
- [ ] Define a guardrail metric and why it can veto a "winning" test
- [ ] Write an honest **inconclusive** recommendation

### NumPy (do this before pandas — ~3 h)

pandas is a wrapper around NumPy, so the two things that confuse everyone in pandas (`axis=`, and "why is there a loop in my code?") are NumPy concepts. Learn the subset below, not the library.

- [ ] Create arrays: `np.array`, `np.zeros`, `np.ones`, `np.arange`, `np.linspace`; check `.shape` and `.dtype`
- [ ] 2D arrays: `reshape`, slice rows vs columns, and state which `axis=` a column-wise sum uses
- [ ] Vectorised arithmetic on a whole array instead of a `for` loop, and know why it's faster
- [ ] Boolean masking: `arr[arr > x]`, combine conditions with `&` / `|`, and explain why `and` / `or` fail here
- [ ] `np.where` for if/else across an array — recognise it as the same idea as SQL `CASE WHEN`
- [ ] Aggregations with `axis`: `sum`, `mean`, `median`, `std`, `min`, `max`
- [ ] `np.nan`, `np.isnan`, and why plain `mean()` returns `nan` while `np.nanmean()` doesn't
- [ ] Broadcasting: subtract a column's mean from that column in one line, no loop
- [ ] `np.percentile(arr, [25, 50, 75])` — an IQR in one call, no manual sorting
- [ ] `np.random.default_rng()` + `normal` / `choice` to simulate an A/B test where you already know the true lift
- [ ] Know when to leave pandas for NumPy: `df.to_numpy()`, a custom stat function, or something pandas has no method for

**Skip:** `einsum`, structured arrays, FFT, linear algebra decompositions, writing C extensions, `np.matrix`. None of it appears in analyst work.

### pandas
- [ ] Load a CSV and inspect `shape`, `dtypes`, `head`
- [ ] Detect missing values per column and decide per column: drop, fill, or keep
- [ ] `dropna` and `fillna` with a justified choice
- [ ] Convert dtypes (`astype`, `pd.to_datetime`)
- [ ] Find and remove duplicate rows
- [ ] `groupby().agg()` producing multiple metrics at once
- [ ] `merge()` and verify row count before/after to catch fan-out
- [ ] `pivot_table()` for a two-dimension summary
- [ ] Extract period (month/week) from a date and resample
- [ ] Detect outliers with IQR or z-score and state what you did about them
- [ ] Read `describe()` and explain skew from it

### Charts
- [ ] Bar chart for a comparison
- [ ] Line chart for a trend over time
- [ ] Histogram for a distribution
- [ ] Box plot to compare distributions across groups
- [ ] A chart that stands alone: title states the finding, axes labelled, units shown

### Deliverable
- [ ] `02-solo/01-ab-test/` committed with notebook + README
- [ ] README has: question, dataset, method, 3 findings, 1 chart, 1 limitation
- [ ] Recommendation section says clearly: ship / don't ship / inconclusive

---

## Week 4 — Case Drills (Amazon + Uber)

Source: TheKashanArchive/Big-Tech-Data-Analytics-Case-Studies

### Skill under time pressure
- [ ] Read an unfamiliar schema and write your first query within 10 minutes
- [ ] Restate a vague business ask as a precise, answerable question
- [ ] Solve a medium SQL question in 20 minutes without help
- [ ] Build a multi-step CTE pipeline end-to-end (5+ steps)
- [ ] Self-join to show an employee/manager hierarchy
- [ ] Gap analysis: days between a customer's consecutive purchases
- [ ] Time-series metrics: daily/weekly active counts and growth
- [ ] Funnel step conversion in SQL (count at each stage, then ratios)
- [ ] Build a risk flag with `CASE` + joins (e.g. restock risk)
- [ ] Rank sellers/vendors and explain the tie-breaking rule you chose
- [ ] Segment high-value customers and justify the threshold
- [ ] Compare your solution to the reference and write down every difference
- [ ] Explain one query two different ways (window vs join) and pick the better

### Deliverable
- [ ] `02-solo/drills/` committed with your solution per case
- [ ] `diff-notes.md`: what the reference did differently and which is better

---

## Week 5 — Power BI

### Data prep
- [ ] Import a CSV and connect to a database
- [ ] Power Query: rename columns, change types, remove unneeded columns
- [ ] Split a column and unpivot where appropriate
- [ ] Append vs merge queries — know which one you need
- [ ] Design a star schema: one fact, several dimensions
- [ ] Create relationships and set correct cardinality (1:*)
- [ ] Know single-direction vs both-direction filtering and why you avoid the latter
- [ ] Build/mark a proper date table

### DAX
- [ ] Measure vs calculated column — state the rule for choosing
- [ ] `SUM`, `AVERAGE`, `COUNTROWS`
- [ ] `DIVIDE` instead of `/` to handle zero
- [ ] `CALCULATE` to change filter context
- [ ] `FILTER` inside `CALCULATE`
- [ ] `SUMX` and explain row context vs filter context
- [ ] Time intelligence: `TOTALYTD`, `SAMEPERIODLASTYEAR`, YoY %
- [ ] A measure that would be wrong as a calculated column (and why)

### Presentation
- [ ] Pick the right visual for the question (comparison / trend / share / distribution)
- [ ] Layout with max ~5 visuals: KPI cards + trend + one breakdown
- [ ] Slicers that filter the page, and know which interactions to disable
- [ ] Drill-down or drill-through configured
- [ ] Titles state the finding, units shown, no chartjunk
- [ ] Publish to Power BI Service, or export clean screenshots

### Deliverable
- [ ] `03-bi/` committed: dashboard file + 3 screenshots
- [ ] `metric-definitions.md`: every KPI defined in one line

---

## Week 6 — Portfolio & Interview Readiness

- [ ] Repo README works as a landing page: who you are, what the repo proves, 3 links
- [ ] Three project cards, each with a one-line result
- [ ] Every project has the 6-part write-up (question, data, method, findings, chart, limitation)
- [ ] Reproducibility: someone else can run it from your README alone
- [ ] No absolute paths, no committed secrets, no `.env` in git
- [ ] Images render on GitHub (relative paths correct)
- [ ] One CV bullet per project: action + tool + result
- [ ] Self-review written: what breaks if real data replaces this sample
- [ ] Git history has meaningful commit messages
- [ ] Repo pinned on your GitHub profile

---

## Explicitly out of scope (do not start these yet)

- Machine learning, deep learning, scikit-learn
- Spark, Databricks, cloud data engineering
- dbt, Airflow, streaming
- Certifications
- Kaggle competitions

Revisit these only after Week 6 is fully ticked.
