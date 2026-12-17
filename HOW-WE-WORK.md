# How we work

This page is the procedure. If a session does not follow it, the session is wrong — not the plan.

## The one rule

**`plan/CHECKLIST.md` is the boss.** Every session moves exactly **one box** from `[ ]` to `[x]`.

Nothing gets added because it seemed useful at the time. NumPy, Excel, notebooks — each had to earn a place in that file, and each one now has one.

## The loop for every single session

| Step | What happens |
| --- | --- |
| 1. Position | You open `NEXT.md`. It contains **one task**, not a menu. |
| 2. Why | One sentence: what this buys you in an actual job. |
| 3. Data check | Every table used is named with its row count **before** you are asked to use it. Nothing is assumed known. |
| 4. You run it | You type it. Not copy-paste. Typing is where syntax sticks. |
| 5. You explain | One sentence, in your words, of what the output means. This is the real test. |
| 6. I check | I correct the **misconception**, not the typo. If the sentence is wrong, the box stays open. |
| 7. Tick | The box gets ticked, and `notes/session-log.md` gets one line: date, what was done, what was wobbly. |

If step 5 fails twice, we stop the topic and go back one box. That is not failure; it is the plan working.

## How I teach (the loop)

1. **Why** — one sentence, before anything else. If I can't say why, it doesn't get taught.
2. **Picture** — a concrete example from *your* data. No jargon until you've seen the thing.
3. **You do** — one small task, typed by you.
4. **You explain** — in your words, out loud. This is the test, not the query.
5. **Check** — I confirm it, or correct the misconception (never just the typo).
6. **Repeat** — every session opens with **3 recall questions** from earlier boxes. Same shape, different numbers. Logged in `notes/recall.md` so nothing gets forgotten.

If step 4 fails, we don't advance. We re-explain with a different picture. That's it.

## How I answer you

- **Summary first.** What happened, what to do next — a few lines. Nothing else unless it changes what you do.
- **Detail on request.** Say "show me the detail" and you get the full version. The detail is always available, just not automatic.
- **No recaps.** You already know what we did. I don't repeat it.

## What "learned" means

- A box is ticked only if you can do the thing **with the reference closed**.
- If it fails when it comes back later, the box reverts and needs **3 cold passes on 3 different days** (see `plan/CHECKLIST.md` → The Revert Rule).

## What I will not do

1. Add a new topic mid-stream because it seemed relevant.
2. Jump ahead because you asked about something in Week 4.
3. Hand you the answer to an exercise. Concept help yes, finished query no.
4. Create a table, dataset, or file with data in it without first saying: **name, purpose, row count, source**.
5. Give you a task without saying which checklist box it ticks.

## What you must do

1. Run everything yourself, and type it rather than paste it.
2. Say **which line** confuses you, not "I don't get it" — a line number is actionable.
3. Stop after 20 minutes on any single task and ask. Grinding is not learning.
4. Never tick a box you're unsure about. An honest `[ ]` costs nothing; a false `[x]` costs an interview.

## Week 1 map — six sessions

| Session | Checklist boxes | What you can do after it |
| --- | --- | --- |
| 1 | Data literacy (4) | Say what each table is, what one row means, and profile a table |
| 2 | Querying basics (8) | Pick columns, filter rows, sort, handle NULL properly |
| 3 | Aggregation (6) | Answer "total sales per country" style questions |
| 4 | Joins (6) | Combine customers with sales without duplicating rows |
| 5 | Structuring (6) | Subqueries, CTEs, `CASE`, date ranges |
| 6 | Deliverable (1) + re-test | Commit `01-eda.md` with six queries you wrote |

One session = one sitting. There is no schedule; there is only the next box.

## Where we are right now

| Area | State |
| --- | --- |
| Setup | 14 / 15 — last box is parked (Excel comparison, see side quest) |
| Side quest (Excel) | 0 / 20 — deliberately not blocking anything |
| Week 1 | 0 / 31 — **Session 1 is next** |
| Weeks 2–6 | untouched |

Current task lives in `NEXT.md`. That file is rewritten every session and never contains more than one task.
