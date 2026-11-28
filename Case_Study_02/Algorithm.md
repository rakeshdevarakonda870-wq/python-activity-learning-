# Algorithm — Case Study 02: Railway Fare and Reservation Calculator (PDF #6)

1. **Start** the program.
2. Read and validate `num_passengers` (integer between `1` and `10`).
3. Read and validate `distance` (positive number `> 0`).
4. Display travel class options (`1` = SL, `2` = 3A, `3` = 2A) and validate `class_choice`, setting `multiplier`, `res_fee_rate`, and `cancel_penalty_rate`.
5. Calculate `slab_fare` from `distance`:
   - If `distance <= 100`: `slab_fare = distance * 1.20`
   - Else if `distance <= 300`: `slab_fare = 120.0 + (distance - 100) * 1.00`
   - Else: `slab_fare = 320.0 + (distance - 300) * 0.80`
6. Compute `full_class_fare = slab_fare * multiplier`.
7. Initialize an empty list `passenger_tickets`.
8. Repeat for each passenger from `1` to `num_passengers`:
   - Validate non-empty `name`, integer `age` (`1` to `120`), and cancellation flag `cancel_ans` (`Y` or `N`).
   - Apply age concession:
     - `age < 5`: `passenger_fare = 0`, `res_fee = 0`
     - `age <= 12`: `passenger_fare = full_class_fare * 0.50`, `res_fee = res_fee_rate`
     - `age >= 60`: `passenger_fare = full_class_fare * 0.60`, `res_fee = res_fee_rate`
     - Otherwise: `passenger_fare = full_class_fare`, `res_fee = res_fee_rate`
   - Set `total_paid = passenger_fare + res_fee`.
   - If `cancel_ans == "Y"`, set `status = "Cancelled"`, `penalty = min(total_paid, cancel_penalty_rate)`, and `refund = total_paid - penalty`; otherwise `status = "Confirmed"`, `penalty = 0.0`, `refund = 0.0`.
   - Append the passenger ticket tuple to `passenger_tickets`.
9. Unpack each tuple in `passenger_tickets`, display the itemized table, and accumulate grand totals (`grand_paid`, `grand_penalty`, `grand_refund`, `net_revenue`).
10. Print the final financial totals.
11. **Stop** the program.
