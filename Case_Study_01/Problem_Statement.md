# Case Study 01: Progressive Electricity Billing

**Original University PDF Case Study Number:** 2

---

## A. Problem Statement

Design and implement a Python program to calculate household electricity bills across multiple months using progressive consumption slabs, a fixed monthly meter charge, conditional surcharges for high consumption, and conditional rebates for low consumption. After calculating each month's bill, the system must compare consecutive monthly bills to detect and flag unusual increases and display a formatted multi-month summary report.

---

## B. Objectives

1. To apply conditional statements (`if`/`elif`/`else`) for progressive slab-based tariff calculation.
2. To validate user inputs (month count and electricity units) using `while` loops and basic string checks.
3. To store monthly billing records as tuples inside a list and unpack them for reporting.
4. To compute aggregate statistics including total expenditure, average monthly bill, and highest billing month.
5. To compare consecutive monthly bills using list indexing and identify unusual percentage increases.

---

## C. Assumptions

Since the university PDF specifies the billing logic without fixed numeric tariff constants, the following realistic domestic tariff structure is assumed:

1. **Progressive Consumption Slabs:**
   - First 100 units (0 – 100): ₹2.00 per unit
   - Next 100 units (101 – 200): ₹3.50 per unit
   - Next 100 units (201 – 300): ₹5.00 per unit
   - Above 300 units (> 300): ₹6.50 per unit
2. **Fixed Monthly Meter Charge:** ₹50.00 per month regardless of usage.
3. **High-Consumption Surcharge:** 5% of the energy charge when monthly consumption exceeds 300 units.
4. **Low-Usage Rebate:** Flat ₹25.00 discount when monthly consumption is 50 units or fewer (minimum final bill is ₹0.00).
5. **Unusual Increase Threshold:** An increase greater than **25%** from Month `i - 1` to Month `i` (where Month `i - 1` bill > 0) is flagged as an unusual increase.
