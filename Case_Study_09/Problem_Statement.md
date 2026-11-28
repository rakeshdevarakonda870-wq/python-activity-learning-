# Case Study 09: Student Marks Matrix Analysis

**Original University PDF Case Study Number:** 42

---

## A. Problem Statement

Design and implement a Python program that stores student marks across multiple subjects in a two-dimensional nested list (`marks_matrix`), computes row-wise statistics (student total, average, highest, lowest, pass/fail status) and column-wise statistics (subject class average, highest, lowest, pass count), identifies the top performer(s) including ties, and detects subjects with low average performance.

---

## B. Objectives

1. To represent a 2D student-subject dataset using nested lists (`marks_matrix[i][j]`).
2. To perform row-wise traversal (per student) and column-wise traversal (per subject) using nested `for` loops.
3. To identify top-performing student(s) while properly handling tied highest totals.
4. To flag subjects falling below a class average performance benchmark.
5. To validate student counts, subject counts, names, and mark bounds (`0` to `100`).

---

## C. Assumptions

1. **Matrix Bounds:** Number of students is between `1` and `20`; number of subjects is between `1` and `10`; marks per subject range from `0.0` to `100.0`.
2. **Individual Subject Pass Criterion:** A student must score at least `40.0` in every subject to receive an overall `PASS` result.
3. **Low Subject Average Threshold:** Any subject whose class average is strictly below `50.0` is flagged as a low-average subject requiring academic attention.
