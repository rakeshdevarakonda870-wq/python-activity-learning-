# Case Study 05: Advanced Numeric Pattern Generator

**Original University PDF Case Study Number:** 27

---

## A. Problem Statement

Design and implement a Python program to generate carefully aligned symmetric numeric patterns—either a Hollow Numeric Diamond or a Symmetric Palindromic Numeric Diamond—based on user-selected dimensions, while validating invalid choices and out-of-range dimensions.

---

## B. Objectives

1. To use nested `for` loops to control row counts, leading spacing, and numeric columns.
2. To generate both hollow boundary patterns and symmetric palindromic numeric patterns.
3. To validate pattern choices and dimension bounds using `while` loops and integer checks.
4. To maintain clean horizontal and vertical alignment across all generated rows.

---

## C. Assumptions

1. **Supported Patterns:**
   - Option `1`: **Hollow Numeric Diamond** (prints the row number `row` on the left and right edges of each diamond row, with spaces inside).
   - Option `2`: **Symmetric Palindromic Numeric Diamond** (prints `1 2 ... row ... 2 1` on each row).
2. **Dimension Range:** The half-height `n` is restricted to integers from `2` to `9` so that every printed number is a single digit (`1`–`9`), ensuring crisp symmetry and alignment in standard terminal fonts.
3. **Total Rows Printed:** A diamond of half-height `n` produces `2n - 1` rows (`n` upper rows including the center row, plus `n - 1` lower rows).
