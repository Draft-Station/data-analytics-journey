# START HERE

Read this before any other file in this repo. It assumes you know nothing about databases. No previous knowledge needed.

## 1. What you already have on this computer

There is a program called **MySQL** running on your laptop right now. Think of it as a **filing cabinet** that never closes.

Inside the cabinet are three folders, called **schemas**:

| Folder | What's inside |
| --- | --- |
| `bronze` | raw data, deliberately messy |
| `silver` | the same data, cleaned |
| `gold` | clean data arranged for reporting |

Inside `gold` are five **tables**. A table is a spreadsheet that lives inside the cabinet instead of in a file.

Inside a table:
- a **row** is one thing — one customer, one product, one sale
- a **column** is one detail about that thing — first name, price, date

That's the whole structure. Folders hold tables, tables hold rows, rows hold values.

**The full list of what exists — every table, every column, real row counts — is in [`DATA-INVENTORY.md`](DATA-INVENTORY.md).** If you ever wonder "does this table exist?", that file is the answer, not the chat.

The five tables in `gold` that matter first:

| Table | One row is... |
| --- | --- |
| `dim_customers` | one customer (name, country, gender, birthdate) |
| `dim_products` | one product (name, category, cost, product line) |
| `fact_sales` | one order line (the sales themselves) |
| `report_customers` | one customer, pre-summarised (orders, spend, recency) |
| `report_products` | one product, pre-summarised (orders, revenue, recency) |

## 2. What SQL is

**SQL is a language for asking the cabinet questions.**

Each question you write is called a **query**. You write it, press Enter, and get a small answer table back.

That's it. You are not programming an app. You are asking questions and reading answers.

## 3. The only three words you need today

| Word | Means |
| --- | --- |
| `SELECT` | which columns do you want to see |
| `FROM` | which table are they in |
| `WHERE` | which rows do you care about (optional) |

## 4. Session 1 — look at the data with your own eyes (15 min)

Open Command Prompt and paste this whole line, then press Enter:

```
"C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe" -u root -proot gold
```

Two things happen: `-u root` says "I am the user root", `-proot` is the password, `gold` says "open the gold folder". You now have a `mysql>` prompt.

Now type this and press Enter:

```
SELECT * FROM dim_customers LIMIT 5;
```

- `SELECT *` = show me all the columns
- `FROM dim_customers` = from the customer table
- `LIMIT 5` = only the first 5 rows
- `;` = "run it"

You will see 5 real customers: an id, a name, a country, a gender, a birthdate. **That is the entire point of this week** — data you can look at and reason about.

To leave: type `exit` and press Enter.

## 5. Session 2 — choose your columns (10 min)

Same prompt, but replace `*` with the columns you want:

```
SELECT customer_id, first_name, last_name FROM dim_customers LIMIT 10;
```

`*` means "everything". Naming the columns means less noise and a faster answer. This is the single most common habit difference between a beginner and someone who looks like they know what they're doing.

## 6. Session 3 — filter rows with WHERE (10 min)

```
SELECT first_name, last_name, country FROM dim_customers WHERE country = 'Australia' LIMIT 10;
```

- Text goes in **single quotes**: `'Australia'`
- Numbers do **not**: `WHERE customer_id = 11000`

Now change the country to `'Germany'`, then `'United States'`. Just watch what changes.

## 7. Session 4 — count rows (10 min)

```
SELECT COUNT(*) FROM dim_customers;
```

`COUNT(*)` means "how many rows". You should get **18484**.

Remember this number. You will use it to catch yourself being wrong later.

## 8. Session 5 — why a count matters (5 min)

Earlier, MySQL answered the same question with **18534** instead of 18484, because it was guessing from a summary instead of counting.

Fifty customers that don't exist. In a report, that is a real error.

**Lesson:** if you are going to quote a number, count it. Never trust a summary you didn't verify.

## 9. House rules for the next 3 days
1. Ignore `plan/CHECKLIST.md` and `01-sql/01-eda.md` for now. They are for later, and looking at them now will only make you feel behind. You are not behind.
2. For every command: run it, then say out loud in one sentence what the output means. If you can't, that's the thing to ask about.
3. If something takes more than 15 minutes and isn't the exercise itself, stop and ask. Do not grind.
4. Nothing here is broken. A wrong number or an error message is information, not failure.
5. Before a new table or dataset is created, you get told its **name, purpose, and row count first**, and it gets added to `DATA-INVENTORY.md`. If it isn't in that file, it doesn't exist.

## 10. What comes after the five sessions

Then, and only then, we open `01-sql/01-eda.md` and do query 1 together — building the count query yourself, one line at a time.

If any single line above is still unclear, say which line number and I will explain only that line. Do not read ahead.
