# Blockers

Questions I could not answer within 30 minutes. Park them here and move on; revisit at the end of the week.

Format: date | what I was doing | the exact question | answer (fill in when solved)

---

| Date | Doing | Question | Answer |
| --- | --- | --- | --- |
| 2026-12-14 | Week 0.5 Excel | `Data → Remove Duplicates` on `bronze.crm_cust_info` (18,493 rows) shows *"There isn't enough memory to complete this action."* Tried 3 devices, same dialog. | **Resolved — not hardware.** The same operation run through Excel's own engine on the same file removes 8 rows instantly. 18,493 × 7 cells is nowhere near any limit. The dialog is the broken part. Workaround: do the dedupe in **Power Query** (`Remove Duplicates` on `cst_id`), which never opens that dialog. |
| 2026-12-14 | Week 0.5 Excel | What is the real duplicate count in `bronze.crm_cust_info`? | 18,493 rows → 18,485 distinct `cst_id` (8 extra rows across 6 keys). Three rows have a blank `cst_id`; the star-schema load drops one of them, so `silver.crm_cust_info` = 18,484. |
