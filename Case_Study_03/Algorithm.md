# Algorithm — Case Study 03: Attendance Recovery Computation (PDF #12)

1. **Start** the program.
2. Read and validate `total_classes` (integer `> 0`).
3. Read and validate `attended_classes` (integer between `0` and `total_classes`).
4. Read and validate `target_pct` (float between `1.0` and `100.0`).
5. Compute `current_pct = (attended_classes / total_classes) * 100.0` and display current statistics.
6. Check if `current_pct >= target_pct`:
   - If **Yes**:
     - Display `"ELIGIBLE"`.
     - Simulate adding missed classes (`sim_total += 1`) in a `while` loop while `(attended_classes / (sim_total + 1)) * 100.0 >= target_pct` to find `missable` buffer classes.
     - Print `missable` and stop.
   - If **No**:
     - Display `"NOT ELIGIBLE"` and the percentage shortfall.
     - Define a list of scenario tuples: `(label, attend_per_cycle, cycle_len, scenario_pct)`.
     - For each scenario tuple:
       - Unpack `label, attend_per_cycle, cycle_len, scenario_pct`.
       - If `scenario_pct <= target_pct`, print that recovery is mathematically impossible under this scenario.
       - Otherwise, initialize `sim_attended = attended_classes`, `sim_total = total_classes`, `extra_classes = 0`, `extra_attended = 0`.
       - Loop while `(sim_attended / sim_total) * 100.0 < target_pct`:
         - Determine `cycle_pos = (extra_classes % cycle_len) + 1`.
         - Increment `sim_total` and `extra_classes` by `1`.
         - If `cycle_pos <= attend_per_cycle`, increment `sim_attended` and `extra_attended` by `1`.
       - Print `extra_classes`, `extra_attended`, and projected final percentage.
7. **Stop** the program.
