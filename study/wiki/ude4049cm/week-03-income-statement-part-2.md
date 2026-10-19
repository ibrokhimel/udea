---
title: "Week 3 (Part 2): Income Statement: Depreciation, Inventories, Bad Debts, Seminar Answers"
module: ude4049cm
week: 3
type: week
sources:
  - raw/ude4049cm/04-week-3.-income-statement/6-week-3-0.pdf.md
  - raw/ude4049cm/04-week-3.-income-statement/qd-week3-income-statement-lecture-from-textbook.pptx.md
  - raw/ude4049cm/04-week-3.-income-statement/1-1-week-3-0-2.pptx.md
  - raw/ude4049cm/04-week-3.-income-statement/income-statement-seminar-worksheet-with-answers.docx.md
  - raw/ude4049cm/04-week-3.-income-statement/income-statement-seminar-worksheet-without-answers.docx.md
---

# Week 3 (Part 2): Depreciation, Inventories, Bad Debts, Seminar Answers

Back to **[ude4049cm/week-03-income-statement](week-03-income-statement.md)** · Next: [ude4049cm/week-04-cash-flow-and-limited-companies](week-04-cash-flow-and-limited-companies.md)
*(`raw/.../` = `raw/ude4049cm/04-week-3.-income-statement/`.)*

## 8. Depreciation
- Non-current assets are "used up" by **wear and tear**, **obsolescence** or **passage of time** (e.g. a patent). Depreciation measures the portion of cost (or fair value) used up in generating the period's revenue. For intangibles it is **amortisation** (6-week-3-0.pdf p.75).
- Four things are needed: **(1) cost or fair value, (2) useful life (economic, not physical), (3) residual value, (4) method** (qd slide 20).
- **Cost** includes everything needed to get the asset where it is needed and ready for use, plus improvements; running costs are excluded. Lecture Activity 3 (DataCore server invoice): **include** server 9,500 + delivery 150 + installation 400 + RAM upgrade 650 = **£10,700 to depreciate**; **exclude** 3-year maintenance contract 900 (running cost/prepayment) and first-month electricity 60 (qd slides 21–22). Textbook Activity 3.10 (BMW car): delivery and number plates are included; petrol and road licence are running costs.
- **Residual (disposal) value** is deducted: **depreciable amount = cost − residual value**.

### Methods
**Straight-line**: equal charge each year.
**Annual depreciation = (Cost − Residual value) ÷ Useful life**

**Reducing-balance**: a fixed % of the **carrying amount** each year (high early, low later). Formula for the rate: P = (1 − ⁿ√(R/C)) × 100%, where n = life, R = residual value, C = cost (the rate is given in the book's questions).

#### Example 3.7: machine cost £78,124, residual £2,000, life 4 years
- Straight-line: (78,124 − 2,000) ÷ 4 = **£19,031 a year**. End of year 2: cost 78,124 − accumulated depreciation 38,062 = **carrying amount 40,062**.
- Reducing-balance at 60%:

| Year | Depreciation | Carrying amount |
|---|---|---|
| 1 | 46,874 (60% of 78,124) | 31,250 |
| 2 | 18,750 | 12,500 |
| 3 | 7,500 | 5,000 |
| 4 | 3,000 | 2,000 (= residual) |

- Activity 3.11, profit before depreciation £40,000 each year: straight-line profit 20,969 every year; reducing-balance profits (6,874) loss, 21,250, 32,500, 37,000. **Total profit over 4 years is the same (£83,876)** because total depreciation is the same (£76,124); only the timing differs.
(6-week-3-0.pdf pp.77–80)

Lecture version (qd slides 23–24): server £16,000, residual £1,000, 4 years → straight-line (16,000 − 1,000) ÷ 4 = **£3,750**; reducing-balance at 50%: 8,000 → 4,000 → 2,000 → 1,000 (carrying amounts). With profit before depreciation £10,000 a year, total profit over 4 years = **£25,000 under both methods**. Simple examples: £1,200 laptop over 3 years = £400 a year; £3,000 server over 3 years = £1,000 a year (Sam lecture slides 13, 19).

**Choosing a method:** match the pattern of benefits: even use → straight-line (most UK firms, e.g. Mothercare); heavy early use → reducing-balance.

**Depreciation myths** (qd slide 25; Exercise 3.1):
- It does **not** show what the asset is worth: "**allocation, not valuation**". Carrying amount ≠ market value (except at disposal, when it should equal residual value).
- It does **not** provide cash to replace the asset; no cash is set aside, it just reduces profit.
- A building rising in value is still depreciated because it is still being used up.
- Lufthansa (2014): stretched aircraft lives from 12 to 20 years and cut residual values from 15% to 5% → depreciation fell by €351m, turning a profit fall into a €255m increase. Lesson: read the notes.

## 9. Costing inventories: FIFO, LIFO, AVCO
These are **costing assumptions** and need not match physical flow.
- **FIFO (first in, first out)**: the earliest inventories are treated as sold first.
- **LIFO (last in, first out)**: the latest are treated as sold first.
- **AVCO (weighted average cost)**: all units pooled at the average cost.

### Textbook Example 3.8 / Activity 3.13 (oil)
Buy 10,000 t @ £10 (2 May), 20,000 t @ £13 (10 May); sell 9,000 t @ £15.
AVCO cost = (100,000 + 260,000) ÷ 30,000 = £12 per tonne.

| £000 | FIFO | LIFO | AVCO |
|---|---|---|---|
| Sales revenue (9,000 @ £15) | 135 | 135 | 135 |
| Cost of sales | (90) | (117) | (108) |
| **Gross profit** | **45** | **18** | **27** |
| Closing inventories | 270 | 243 | 252 |

### Lecture Activity 4: RenderRack GPUs (official answer, qd slides 26–28)
Buy 10 @ £300 (1 Mar), 20 @ £390 (10 Mar); sell 9 @ £450 (18 Mar). Total cost £10,800 for 30 units; AVCO £360.

| £ | FIFO | LIFO | AVCO |
|---|---|---|---|
| Sales revenue | 4,050 | 4,050 | 4,050 |
| Cost of sales | (2,700) = 9×300 | (3,510) = 9×390 | (3,240) = 9×360 |
| Gross profit | 1,350 | 540 | 810 |
| Closing inventories (21) | 8,100 | 7,290 | 7,560 |
Check: cost of sales + closing inventory = £10,800 in every column.

**Rules:**
- **Rising prices:** FIFO gives the **highest profit and highest closing inventory**; LIFO the lowest; AVCO in between. **Falling prices:** FIFO and LIFO swap.
- Over the life of the business, total profit is the same.
- **IFRS: LIFO is not allowed for external reporting** (FIFO or AVCO only; LIFO may be used internally).
- **Lower of cost and NRV** (NRV = estimated selling price less further completion, selling and distribution costs). Example: last-gen GPUs cost £390 but now sell for £250 → value at £250.
- **Consistency convention**: once a method is chosen, apply it consistently over time so periods can be compared. In practice Sainsbury's, M&S and Diageo use AVCO; Premier Foods uses FIFO.
(6-week-3-0.pdf pp.84–87; qd slide 29)

## 10. Irrecoverable (bad) debts
Where it is reasonably certain a credit customer will not pay, the debt is **irrecoverable** and is **written off**: reduce trade receivables and create an expense "**irrecoverable debts written off**" ("bad debts written off") **in the same period as the sale** (matching). Don't just cancel the sale; showing the expense helps assess credit management. Ignoring it overstates receivables (assets) and profit. A debt later recovered is shown as income ("irrecoverable debt recovered") in the later period. Judgement affects profit per period, not total lifetime profit. European businesses wrote off 2.31% of revenue in 2019 (1.69% the year before).
Lecture example: £4,000 website for a start-up that went bust → reduce receivables by £4,000 and record £4,000 irrecoverable debt expense (6-week-3-0.pdf pp.88–89; qd slide 30).

## 11. Uses of the income statement
1. **How effective the business has been in generating wealth** (profit for the period / bottom line; also gross and operating profit).
2. **How profit was derived** (level of sales revenue and the nature and amount of expenses).
(6-week-3-0.pdf p.90)

**How to read one** (Sam lecture slide 20): (1) is there a profit at the bottom? (2) how much of each £1 of sales is gross profit (gross profit ÷ revenue)? (3) which expense is biggest? Compare with last year.

### Worked example: Sam's Tech Shop (lecture)
| Year ended 31 Dec 2025 | £ |
|---|---|
| Revenue (repairs + accessories) | 50,000 |
| Cost of sales | (20,000) |
| **Gross profit** | **30,000** |
| Rent (9,000), Wages (6,000), Advertising (1,200), Internet & software (1,000), Depreciation (800) | (18,000) |
| **Operating profit** | **12,000** |
| Interest on loan | (2,000) |
| **Profit for the year** | **10,000** |
Gross margin 30,000 ÷ 50,000 = **60%** (60p of every £1). Biggest expense: rent (raw/.../1-1-week-3-0-2.pptx.md slides 15–20).
Other lecture answers: PixelFix gross profit 25,000, operating profit 4,000, profit 3,500 (cash £8,000 excluded); ByteBox gross 72,000, operating 17,000, profit 16,000 (COGS 20,000 + 118,000 − 30,000 = 108,000); CodeCraft cost of sales 6,000 + 58,000 − 9,000 = 55,000, gross 40,000, operating 15,500, profit 14,800 (bank balance and laptops excluded).

## 12. Seminar worksheet: official answers (Dr Karahodjaeva)
Source: raw/.../income-statement-seminar-worksheet-with-answers.docx.md. **Three steps:** Revenue − Cost of sales = Gross profit; − Operating (running) expenses = Operating profit; + Interest received − Interest paid = Profit for the year.

**Part A MCQ:** 1 B (profit or loss over a period) · 2 C (statement of profit or loss) · 3 B (fees for client websites) · 4 C (AWS bill) · 5 C (£7,000 profit) · 6 B (£3,500 loss) · 7 A (revenue − cost of sales) · 8 D (£15) · 9 B (shop rent) · 10 C (£7,500) · 11 C (£600 = 2,400 ÷ 4) · 12 B (take away) · 13 A (December, when work done) · 14 B (cash in the bank) · 15 B (profit ≠ cash) · 16 C (60%).

**Part B Revenue/Expense:** 1 R; 2 E-Op; 3 R; 4 E-Op; 5 R; 6 E-Op; 7 R (added after operating profit); 8 E-Int; 9 R; 10 E-CoS; 11 R; 12 E-Op.

**Part C fill the gaps:**
| Business | Rev | CoS | GP | Running | OP | Int | Profit |
|---|---|---|---|---|---|---|---|
| AppNest | 60,000 | 20,000 | 40,000 | 25,000 | 15,000 | 3,000 | 12,000 |
| ByteFix | 35,000 | 14,000 | 21,000 | 15,000 | 6,000 | 1,000 | 5,000 |
| CloudDesk | 40,000 | 10,000 | 30,000 | 18,000 | 12,000 | 2,000 | 10,000 |
| GameGrid | 25,000 | 12,000 | 13,000 | 16,000 | (3,000) | 500 | **(3,500) loss** |
GameGrid's running costs exceed gross profit; fix by cutting costs, raising prices or selling more.

**Part D CodeCafé** (year to 31 Aug 2026): revenue 72,000 + 8,000 = 80,000; cost of sales (3,000); gross profit 77,000; wages (26,000), rent (18,000), depreciation (7,500), electricity & internet (6,500), licences (4,000), advertising (1,500); **operating profit 13,500**; loan interest (2,000); **profit 11,500**. Excluded: cash in bank £5,000 (asset) and new PCs £30,000 (asset; only depreciation is an expense). Biggest expense: wages.

**Part E StreamLine Apps mistakes:** (1) laptops at full cost, so show depreciation 6,000 ÷ 3 = 2,000; (2) cash in bank shown as an expense, so remove it; (3) loan interest among running costs, so move it below operating profit; (4) interest received deducted, so add it. Corrected: 60,000 − running costs 40,000 (25,000 + 10,000 + 2,000 + 3,000) = OP 20,000 + 500 − 1,000 = **£19,500**.

**Part F Dragons' Den:** QuickCode gross margin 110,000 ÷ 120,000 = **91.7%**, profit % 10,000 ÷ 120,000 = **8.3%**, biggest cost running costs; TechTrend gross 45,000 ÷ 150,000 = **30%**, profit % 18,000 ÷ 150,000 = **12%**, biggest cost = cost of sales. TechTrend made more profit this year; QuickCode likely to grow profit faster if sales double (extra sales add little cost); QuickCode could still run out of cash (late customers, loan repayments, equipment spending). No single right pitch.

## Key terms (Ch.3)
profit, revenue, expense, cost of sales, gross profit, operating profit, profit for the period, matching convention, accrued expense, prepaid expense, materiality convention, accruals convention, accruals accounting, amortisation, residual value, straight-line method, carrying amount, reducing-balance method, FIFO, LIFO, AVCO, consistency convention, irrecoverable debt (6-week-3-0.pdf p.92).

## Exercises in this week
- Seminar worksheet Parts A–F (answers above).
- Lecture activities: Sam/PixelFix, CodeCraft, TechBuild revenue timing, accrual/prepayment Q1–Q2, server cost, RenderRack FIFO/LIFO/AVCO, true/false quiz (answers: F, F, F, T, F, T for: accrued expense relates to next year; depreciation provides cash; revenue recognised on cash receipt; FIFO higher profit when prices rise; profit = increase in cash; LIFO banned under IFRS).
- Textbook: Activities 3.1–3.18; Self-assessment 3.1 **TT and Co.** (solution pp.446–447); Critical review 3.1–3.4; Exercises 3.1 (critique statements), 3.2 (Singh Enterprises depreciation extracts), 3.3 (fill in accruals/prepayments table a–f), 3.4 (TT and Co. 2020), 3.5 (WW Associates).
- Practice at home: textbook pp.62–68; Activity 3.3 (H&S Retailers).

## Likely test points
- The three profit levels and their formulas; place interest **below** operating profit; interest received is added.
- Spot items that do **not** belong in the income statement (cash, bank balance, purchase cost of equipment, drawings): they are SFP items.
- Cost of sales = opening inventory + purchases − closing inventory.
- Revenue recognition when control passes (not cash); accrual vs prepayment calculations.
- Straight-line depreciation calculation; depreciation is allocation, not valuation, and not a cash fund.
- FIFO/LIFO/AVCO calculation and effect under rising prices; LIFO not allowed by IFRS.
- Inventory at lower of cost and NRV; writing off bad debts.
- Gross profit margin % = gross profit ÷ revenue × 100.
