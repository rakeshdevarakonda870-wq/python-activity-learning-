# Case Study 10: Tuple-Based Product Catalogue Audit

**Original University PDF Case Study Number:** 49

---

## A. Problem Statement

Design and implement a Python program to store product catalogue records—comprising product identifier, product name, unit price, and stock quantity—as immutable tuples inside a list. The program must audit the catalogue to detect invalid records (empty identifiers/names, duplicate IDs, non-positive prices, negative stock), calculate total inventory valuation across valid items, and flag valid products requiring replenishment.

---

## B. Objectives

1. To represent structured product records using immutable Python tuples `(pid, pname, unit_price, stock_qty)`.
2. To apply tuple operations including indexing, membership testing (`pid in seen_ids`), and tuple concatenation (`seen_ids = seen_ids + (pid,)`).
3. To demonstrate tuple unpacking in loops during auditing and report generation.
4. To detect data quality anomalies (missing fields, duplicates, invalid prices/quantities) without crashing.
5. To compute item-level and total inventory values and identify low-stock items below a reorder threshold.

---

## C. Assumptions

1. **Record Structure:** Each catalogue item is stored as a 4-element tuple `(product_id, product_name, unit_price, stock_qty)`.
2. **Record Validation Rules:** A record is flagged invalid if any of the following hold:
   - `product_id` is empty or duplicated earlier in the catalogue.
   - `product_name` is empty.
   - `unit_price <= 0`.
   - `stock_qty < 0`.
3. **Replenishment Threshold:** Any valid product with `stock_qty < 10` is flagged as `REORDER`, showing how many units are needed to reach the threshold of `10`.
4. **Catalogue Size:** Between `1` and `15` product records are audited per run.
