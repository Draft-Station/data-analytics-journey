# Lesson 1 â€” The job, the table, and the one-row idea

Read this slowly. Nothing assumed before it.

## 1. What data analytics actually is

Every company keeps records: what was sold, to whom, when, for how much.

Managers have questions:
- "Which product makes the most money?"
- "Which city buys the most?"
- "Are customers coming back?"

A **data analyst** does five things:

| Step | Plain meaning |
| --- | --- |
| 1. Question | Turn a vague worry into a precise question |
| 2. Data | Find which records can answer it |
| 3. Clean | Check the records are trustworthy |
| 4. Analyse | Calculate the answer (SQL, Excel, Python) |
| 5. Explain | State the finding + what to do about it |

That's the whole job. You don't build apps. You answer questions with data, honestly.

**Tools, one line each:**
- **SQL** â€” the language for asking a database questions.
- **Excel** â€” quick looks and small calculations.
- **Python (pandas)** â€” big cleaning, statistics, charts.
- **Power BI** â€” dashboards managers can click.

The weekly job interview always comes back to step 1 and step 5: *can the person think in questions and answer them honestly?*

## 2. How data is stored: the table

A **table** is a register â€” like a shopkeeper's sales book.

```
Date    | Customer | Item      | Qty | Price
--------+----------+-----------+-----+------
12-01   | Ravi     | Pen       | 1   | 10
12-01   | Ravi     | Notebook  | 2   | 40
12-01   | Meena    | Pen       | 1   | 10
```

- A **row** is one line of the book.
- A **column** is one piece of information written on every line (Date, Customer, Item, Qty, Price).
- A **database** is a cabinet of such books.

## 3. The most important idea: "one row = one what?"

This question is called the **grain** of the table.

Look at the sweet shop book again.
- Ravi bought 2 items (a Pen and a Notebook) on one visit.
- How many rows? **2**.
- How many visits (bills)? **1**.

So: **one row = one item bought**, not one bill.

The warehouse word for "one item on one bill" is **order line**.

> **One row in `fact_sales` = one order line** = one product on one order.

That was the answer I kept asking for. Now you have it.

## 4. Same idea in your real data

`fact_sales` is the shopkeeper's register for your data.

| Fact from your data | What it means |
| --- | --- |
| 60,398 rows | 60,398 items sold |
| 27,659 distinct order numbers | 27,659 bills |
| Order `SO70714` appears 8 times | that bill had 8 items â†’ 8 rows |

So if someone says "60,398 orders", it's wrong. It's **60,398 items sold in 27,659 orders**.

That single sentence is a data-analyst answer.

## 5. Why it matters for the interview

Every question about a table starts with "what does one row mean?"
Get the grain wrong and every number after it is wrong while looking right.
Say the grain right and interviewers instantly trust you more.

## 6. What we learn, in order

1. **Week 1** â€” tables, rows, keys, then SQL: pick, filter, sort, count, group, join
2. **Week 2** â€” window functions, business reports
3. **Week 3** â€” statistics, A/B tests, pandas
4. **Week 4** â€” real company case studies, timed
5. **Week 5** â€” Power BI dashboards
6. **Week 6** â€” portfolio + interview practice

That's the 6-week plan. Each lesson will follow the same pattern:
**plain explanation â†’ everyday example â†’ your data â†’ one small check.**

## One small check (not a test)

Using YOUR OWN example â€” your phone's call list, a grocery bill, a cricket scorecard, anything â€”
finish this sentence:

> "One row is one ___"

Then draw (or type) one tiny table with 2 rows and 2 columns from that example.
That's it for today.
