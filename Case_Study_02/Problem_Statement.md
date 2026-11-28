# Case Study 02: Railway Fare and Reservation Calculator

**Original University PDF Case Study Number:** 6

---

## A. Problem Statement

Design and implement a Python program to calculate railway ticket fares for multiple passengers based on progressive distance slabs, travel class multipliers, age-based passenger concessions, fixed reservation fees, and class-specific cancellation penalties. The program must process booking and cancellation statuses for each passenger and display an itemized reservation summary.

---

## B. Objectives

1. To implement multi-tier distance slab calculations using conditional statements.
2. To apply travel class multipliers, reservation fees, and age-based concession rules accurately.
3. To handle ticket cancellations and compute capped cancellation penalties and net refunds.
4. To store passenger booking records as tuples in a list and use tuple unpacking for summary reporting.
5. To validate all user inputs (passenger count, distance, class choice, age, and cancellation flag) using beginner-friendly loops.

---

## C. Assumptions

Since exact railway tariff values are not hardcoded in the PDF, the following realistic fare policy is assumed:

1. **Base Distance Slabs (Sleeper Base Rate):**
   - First 100 km (0 – 100 km): ₹1.20 per km
   - Next 200 km (101 – 300 km): ₹1.00 per km
   - Beyond 300 km (> 300 km): ₹0.80 per km
2. **Travel Classes:**
   - **Sleeper (SL):** 1.0× base fare | Reservation Fee: ₹20 | Cancellation Penalty: ₹60
   - **AC 3-Tier (3A):** 2.2× base fare | Reservation Fee: ₹40 | Cancellation Penalty: ₹120
   - **AC 2-Tier (2A):** 3.0× base fare | Reservation Fee: ₹50 | Cancellation Penalty: ₹150
3. **Age-Based Concessions (on travel fare):**
   - Child below 5 years (`age < 5`): 100% free (₹0 fare and ₹0 reservation fee)
   - Child (`5 <= age <= 12`): 50% concession
   - Senior Citizen (`age >= 60`): 40% concession
   - Adult (`13 <= age <= 59`): 0% concession
4. **Cancellation Rule:** If a ticket is marked cancelled (`Y`), the class penalty is deducted from the total paid amount (capped at the total paid amount so refund is never negative).
