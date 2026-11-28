# Overall Project Report — Python Activity-Based Learning

**Repository Name:** `Python-Activity-Based-Learning`  
**Student Name:** `[Enter Your Full Name]`  
**Roll Number / USN:** `[Enter Your Roll Number]`  
**University / College:** `[Enter University & College Name]`  
**Department:** `[Enter Department, e.g., B.Tech CSE]`  
**Academic Year:** `[Enter Academic Year]`  
**Faculty Name:** `[Enter Faculty Name]`

---

## 1. Introduction
Activity-Based Learning (ABL) in first-year Python Programming bridges theoretical classroom concepts and practical problem solving. Rather than writing isolated syntax snippets, students analyze realistic scenarios—such as utility billing, railway reservations, attendance tracking, banking simulations, pattern printing, password validation, text compression, calendar formatting, marks matrix analysis, and inventory auditing—and build end-to-end solutions from problem formulation through tested code.

This report documents the selection, design, implementation, and verification of **10 distinct case studies** chosen from the university's 100-problem bank.

---

## 2. Objectives
1. Develop structured computational thinking before writing code by drafting formal **Problem Statements, Assumptions, Algorithms, Flowcharts, and Pseudocode** for every problem.
2. Implement clean, readable, beginner-friendly **Python 3** programs strictly within the assigned first-year syllabus.
3. Ensure every program validates user input safely without crashing, handles boundary cases accurately, and formats output clearly.
4. Verify correctness by executing **30 test cases** (3 per case study) and capturing genuine terminal outputs.
5. Package all deliverables cleanly for university evaluation and GitHub submission.

---

## 3. Scope
- **Included:** 10 self-contained Python 3 CLI case studies (`Case_Study_01` to `Case_Study_10`), complete design artifacts (algorithms, Mermaid flowcharts, pseudocode), test suites, verified terminal outputs, submission checklist, screenshot guide, and this compiled academic report (also exported as a PDF).
- **Excluded (Per Syllabus Restrictions):** Object-oriented programming (classes), external packages (NumPy, Pandas, Matplotlib, etc.), dictionaries, sets, lambda functions, recursion, exception handling (`try`/`except`), and file I/O.

---

## 4. Python Concepts Used

| Syllabus Topic | Where Applied |
| :--- | :--- |
| **Computational Thinking, Algorithms, Flowcharts, Pseudocode** | All 10 Case Studies (`Problem_Statement.md`, `Algorithm.md`, `Flowchart.md`, `Pseudocode.md`) |
| **Variables, Data Types (`int`, `float`, `str`, `bool`), Operators** | All 10 Case Studies (tariff math, percentages, flags, string formatting) |
| **Conditional Statements (`if`/`elif`/`else`)** | Progressive slabs (CS 01, CS 02), ATM rules (CS 04), policy checks (CS 06), audit checks (CS 10) |
| **Loops (`for`, `while`) & Nested Loops** | Input validation (`while`), simulation (CS 03, CS 04), pattern printing (CS 05), calendar grid (CS 08), 2D matrix traversal (CS 09) |
| **Strings & String Methods** | Numeric validation without `try`/`except`, password policy engine (CS 06), Run-Length Encoding (CS 07) |
| **Pattern Generation** | Hollow Numeric Diamond & Symmetric Palindromic Diamond (CS 05) |
| **Lists** | Monthly bills (CS 01), passenger records (CS 02), transactions (CS 04), failure reasons (CS 06), valid/invalid product lists (CS 10) |
| **Nested Lists** | 2D student-subject `marks_matrix` for row-wise and column-wise analytics (CS 09) |
| **Tuples, Tuple Operations, Tuple Unpacking** | Monthly/ticket/transaction tuples (CS 01–04), calendar metadata (CS 08), product catalogue audit with tuple membership & concatenation (CS 10) |

---

## 5. Overview of All 10 Case Studies

1. **Case Study 01 (PDF #2) — Progressive Electricity Billing:** Computes domestic electricity bills across multiple months using 4 progressive unit slabs, fixed meter charges, >300-unit surcharges, and ≤50-unit rebates, then flags month-over-month jumps above 25%.
2. **Case Study 02 (PDF #6) — Railway Fare and Reservation Calculator:** Evaluates multi-passenger fares across 3 distance slabs, 3 travel classes (SL, 3A, 2A), 4 age-based concession tiers, reservation fees, and capped cancellation penalties.
3. **Case Study 03 (PDF #12) — Attendance Recovery Computation:** Computes current attendance percentage, calculates safe missable buffer classes if eligible, or simulates recovery classes needed under 100%, 90%, and 80% future attendance scenarios.
4. **Case Study 04 (PDF #13) — ATM Transaction Sequence Simulation:** Runs a menu-driven ATM session enforcing minimum balance (₹500), ₹100 multiples, single deposit/withdrawal caps, and daily withdrawal limits while logging every attempt.
5. **Case Study 05 (PDF #27) — Advanced Numeric Pattern Generator:** Uses nested `for` loops and validated dimensions (`2–9`) to render aligned Hollow Numeric Diamonds and Symmetric Palindromic Numeric Diamonds.
6. **Case Study 06 (PDF #29) — Password Policy Validation Engine:** Audits passwords against 7 rules (length, whitespace, uppercase, lowercase, digit, special character, no triple repeats, no weak substrings) and reports every failure reason.
7. **Case Study 07 (PDF #35) — Text Compression Using Character Runs:** Implements Run-Length Encoding (`A5B3C2D1A2`) in a single string pass and compares original vs. encoded lengths to determine whether compression is beneficial or expands the text.
8. **Case Study 08 (PDF #37) — Nested Loop Calendar Generator:** Generates an aligned Monday–Sunday monthly calendar grid using a `while` week loop and `for` 7-day column loop, reporting total weeks spanned and weekend count.
9. **Case Study 09 (PDF #42) — Student Marks Matrix Analysis:** Stores scores in a 2D nested list (`students × subjects`) to compute row-wise student totals/averages/pass status, tied top performers, column-wise subject averages, and low-average subjects.
10. **Case Study 10 (PDF #49) — Tuple-Based Product Catalogue Audit:** Uses immutable tuples and tuple unpacking to detect empty fields, duplicate IDs, non-positive prices, and negative stock, compute total valid inventory valuation, and list items below reorder stock (`< 10`).

---

## 6. Learning Outcomes
Through completing these 10 case studies, the following foundational skills were achieved:
- Breaking down multi-rule word problems into modular step-by-step algorithms and clear visual flowcharts.
- Writing defensive input validation loops using basic string checks rather than crashing on bad inputs.
- Understanding when to use **lists** (mutable collections) vs. **tuples** (fixed-structure records) and **nested lists** (tabular 2D data).
- Designing and executing systematic test cases covering normal, boundary, and error-recovery paths.

---

## 7. Conclusion
All 10 selected case studies have been designed, documented, implemented in pure beginner-friendly Python 3, and verified with 30 passing test cases. The project satisfies every academic requirement, syllabus boundary, and GitHub presentation standard for the Python Activity-Based Learning evaluation.
