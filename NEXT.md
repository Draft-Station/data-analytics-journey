# NEXT — one task only

**Session 1, task 1 of 4. Ticks: `Read a schema: list every table, its primary key, its row count`.**

## Why this exists

Before you can ask a database anything, you need to know what's in it. Guessing what a table means is how analyses turn out wrong while looking fine. This is the skill that stops that.

## Do this

Open **Command Prompt** and paste this line, then Enter:

```
"C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe" -u root -proot gold
```

Then type this and press Enter:

```
SHOW TABLES;
```

Then this:

```
SELECT * FROM dim_customers LIMIT 5;
```

`exit` when done.

## Then answer, in plain words

1. How many tables are in `gold`?
2. Looking at the 5 rows: what does **one row** represent? (Say it as "one row = one ___".)
3. Which column is the unique id for a customer?

That's it. Three answers. Not a query, not a file — just what you saw.

## Reference

Full table list with row counts: [`DATA-INVENTORY.md`](DATA-INVENTORY.md). Check your answer against it, but look at your own screen first.

## Rules for this task

- Type the commands, don't paste them.
- 20 minutes maximum. If you're stuck, tell me which line.
- Do not read ahead into `01-sql/01-eda.md`. It is the Week 1 deliverable and it comes after all 31 boxes, not now.
