# Case Study 04: ATM Transaction Sequence Simulation

**Original University PDF Case Study Number:** 13

---

## A. Problem Statement

Design and implement a Python program that simulates an ATM banking session processing a sequence of deposits, withdrawals, and balance inquiries. The program must maintain the live account balance, enforce minimum balance and withdrawal limits, reject invalid transactions with clear reasons, record every attempt, and print a complete transaction summary upon exit.

---

## B. Objectives

1. To implement an interactive menu-driven loop using `while True` and `break`.
2. To enforce banking rules such as minimum balance, denomination multiples, single-transaction caps, and daily withdrawal limits using conditional statements.
3. To validate numeric amounts safely without exception handling, using string checks.
4. To log both accepted and rejected transactions as immutable tuples in a list.
5. To unpack transaction tuples at the end of the session to produce an itemized statement.

---

## C. Assumptions

1. **Minimum Account Balance:** ₹500.00 (initial balance must be ≥ ₹500.00, and withdrawals cannot drop the balance below ₹500.00).
2. **Maximum Single Deposit Limit:** ₹50,000.00 (deposit must be > ₹0).
3. **Withdrawal Rules:**
   - Amount must be > ₹0 and a multiple of ₹100.
   - Maximum single withdrawal: ₹20,000.00.
   - Maximum cumulative daily withdrawal: ₹40,000.00.
4. **Transaction Logging:** Every deposit and withdrawal attempt (accepted or rejected) is recorded with a sequential transaction number, type, amount, status, remark, and resulting balance.
