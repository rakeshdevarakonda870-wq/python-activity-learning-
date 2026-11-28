# Case Study 08: Nested Loop Calendar Generator

**Original University PDF Case Study Number:** 37

---

## A. Problem Statement

Design and implement a Python program using nested loops to generate a formatted monthly calendar grid from a user-provided month label, starting weekday, and number of days in the month. The program must validate weekday and month-length bounds, align dates cleanly under Monday-to-Sunday columns, and summarize the total weeks spanned and weekend days.

---

## B. Objectives

1. To represent weekday names and valid month lengths using immutable tuples.
2. To validate starting weekday (`1` to `7`) and month length (`28`, `29`, `30`, or `31`) using loops and tuple membership checks.
3. To align a 7-column weekly grid cleanly using nested loops (`while` outer week loop and `for` inner 7-day column loop).
4. To compute summary metrics including total weeks spanned and number of weekend days (Saturdays and Sundays).

---

## C. Assumptions

1. **Weekday Indexing:** Weeks run from Monday to Sunday with numeric codes: `1 = Mon`, `2 = Tue`, `3 = Wed`, `4 = Thu`, `5 = Fri`, `6 = Sat`, `7 = Sun`.
2. **Valid Month Lengths:** Only standard calendar month lengths `(28, 29, 30, 31)` are accepted.
3. **Weekend Definition:** Columns `6` (`Sat`) and `7` (`Sun`) are counted as weekend days.
