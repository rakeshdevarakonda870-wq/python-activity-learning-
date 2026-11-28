# Case Study 06: Password Policy Validation Engine

**Original University PDF Case Study Number:** 29

---

## A. Problem Statement

Design and implement a Python program to evaluate sample password strings against a multi-rule security policy covering minimum length, whitespace prohibition, character categories (uppercase, lowercase, digit, special character), consecutive character repetition, and prohibited weak substrings. For each password, the program must report whether it is valid or explain every failed condition.

---

## B. Objectives

1. To process password strings character-by-character using loops and built-in string methods (`isupper()`, `islower()`, `isdigit()`).
2. To detect consecutive repeated characters using string indexing (`pwd[i]`, `pwd[i+1]`, `pwd[i+2]`).
3. To perform case-insensitive substring checking against a tuple of prohibited weak words.
4. To collect all failed policy explanations in a list instead of stopping at the first failure.
5. To generate a structured validation report across multiple password inputs.

---

## C. Assumptions

1. **Minimum Length & Whitespace:** Passwords must contain at least `8` characters and zero space (`" "`) characters.
2. **Required Character Categories:** At least one uppercase letter (`A–Z`), one lowercase letter (`a–z`), one digit (`0–9`), and one special character from `!@#$%^&*()-_=+[]{}|;:,.<>?/`.
3. **Repetition Rule:** Any sequence of `3` or more consecutive identical characters (e.g., `aaa`, `111`) is disallowed.
4. **Prohibited Substrings:** The case-insensitive substrings `("password", "admin", "1234", "qwerty", "welcome")` are disallowed.
5. **Batch Size:** Between `1` and `10` sample passwords can be tested in one run.
