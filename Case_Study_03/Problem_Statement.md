# Case Study 03: Attendance Recovery Computation

**Original University PDF Case Study Number:** 12

---

## A. Problem Statement

Design and implement a Python program to calculate a student's current attendance percentage from the total classes conducted and attended so far, evaluate eligibility against a required threshold, and determine the minimum number of future classes needed under multiple attendance scenarios (100%, 90%, and 80% future attendance) to recover eligibility.

---

## B. Objectives

1. To compute current attendance percentages accurately using arithmetic operators.
2. To validate attendance inputs so attended classes never exceed total classes conducted.
3. To determine both current eligibility buffer (classes safely missable) and shortfall recovery counts.
4. To simulate future attendance recovery class-by-class using `while` loops across different attendance scenarios represented by tuples.
5. To detect mathematically impossible recovery targets (e.g., reaching 100% after missing classes).

---

## C. Assumptions

1. **Valid Input Bounds:** Total classes conducted must be at least `1`; attended classes must be between `0` and `total_classes`; required eligibility percentage is between `1%` and `100%` (commonly `75%` in universities).
2. **Future Attendance Scenarios Evaluated:**
   - **Scenario 1 (100%):** Attending every consecutive future class (1 of 1).
   - **Scenario 2 (90%):** Attending 9 out of every 10 future classes (attending first 9, missing the 10th in each cycle).
   - **Scenario 3 (80%):** Attending 4 out of every 5 future classes (attending first 4, missing the 5th in each cycle).
3. **Mathematical Feasibility Rule:** If the student is currently below `target_pct`, a future scenario whose rate is less than or equal to `target_pct` cannot raise the cumulative average to `target_pct` and is reported as mathematically impossible.
