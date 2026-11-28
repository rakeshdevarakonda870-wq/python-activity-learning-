# Case Study 07: Text Compression Using Character Runs

**Original University PDF Case Study Number:** 35

---

## A. Problem Statement

Design and implement a Python program to encode an input string using Run-Length Encoding (RLE) by grouping consecutive identical characters into character-count pairs, and compare the original string length with the encoded string length—explicitly identifying cases where compression is beneficial, neutral, or not beneficial.

---

## B. Objectives

1. To traverse a string sequentially using `for` loops and index comparison (`text[i] == text[i - 1]`).
2. To build an encoded string using string concatenation and `str(run_count)`.
3. To validate non-empty string input using a `while` loop.
4. To evaluate compression effectiveness by comparing original vs. encoded lengths and computing percentage space savings.

---

## C. Assumptions

1. **Encoding Format:** Each maximal consecutive run of identical characters is encoded as `<character><count>` (for example, `AAA` becomes `A3` and `B` becomes `B1`).
2. **Case Sensitivity:** Uppercase and lowercase characters are treated as distinct characters (e.g., `A` and `a` are separate runs).
3. **Effectiveness Criterion:** Compression is **Beneficial** if `len(encoded) < len(original)`, **Neutral** if equal, and **Not Beneficial** if `len(encoded) > len(original)` (for instance, strings with mostly unique adjacent characters like `ABCDEF`).
