# Algorithm — Case Study 01: Progressive Electricity Billing (PDF #2)

1. **Start** the program.
2. Prompt the user to enter `months_count` and validate that it is an integer between `1` and `12`. Repeat until valid.
3. Initialize an empty list `monthly_records` and set `fixed_charge = 50.00`.
4. Loop `month` from `1` to `months_count`:
   - Read and validate `units` as a non-negative number (`>= 0`). Repeat until valid.
   - Compute `energy_charge` using progressive slabs:
     - If `units <= 100`: `energy_charge = units * 2.00`
     - Else if `units <= 200`: `energy_charge = 200.0 + (units - 100) * 3.50`
     - Else if `units <= 300`: `energy_charge = 550.0 + (units - 200) * 5.00`
     - Else: `energy_charge = 1050.0 + (units - 300) * 6.50`
   - If `units > 300`, set `surcharge = energy_charge * 0.05`; otherwise set `surcharge = 0.00`.
   - If `units <= 50`, set `rebate = 25.00`; otherwise set `rebate = 0.00`.
   - Calculate `total_bill = energy_charge + fixed_charge + surcharge - rebate` (clamped at `0.00` minimum).
   - Pack `(month, units, energy_charge, surcharge, rebate, total_bill)` into a tuple and append it to `monthly_records`.
5. Initialize `total_all_bills = 0.0`, `highest_bill = -1.0`, and `highest_month = 0`.
6. Traverse `monthly_records`, unpack each tuple, print the formatted row, add `total_bill` to `total_all_bills`, and update `highest_bill` and `highest_month` when a higher bill is found.
7. Compute `average_bill = total_all_bills / months_count` and display total, average, and highest month details.
8. If `months_count == 1`, display that multi-month comparison is not applicable.
9. Otherwise, loop `i` from `1` to `len(monthly_records) - 1`:
   - Extract `prev_bill` and `curr_bill` from consecutive tuples.
   - If `prev_bill > 0`, compute `pct_change = ((curr_bill - prev_bill) / prev_bill) * 100`.
   - If `pct_change > 25.0`, print an unusual increase alert and set `unusual_found = True`.
10. If no unusual increases were found, display a confirmation message.
11. **Stop** the program.
