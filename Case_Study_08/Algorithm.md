# Algorithm — Case Study 08: Nested Loop Calendar Generator (PDF #37)

1. **Start** the program.
2. Define tuple `WEEKDAYS = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")` and `VALID_LENGTHS = (28, 29, 30, 31)`.
3. Read and validate non-empty `month_label`.
4. Read and validate `start_day` (integer between `1` and `7`).
5. Read and validate `total_days` (integer present in `VALID_LENGTHS`).
6. Print centered `month_label` header and weekday column headings by iterating over `WEEKDAYS`.
7. Initialize `current_date = 1`, `weeks_count = 0`, `weekend_days = 0`, and `leading_blanks = start_day - 1`.
8. Loop while `current_date <= total_days`:
   - Increment `weeks_count` by `1`.
   - Inner loop `col` from `1` to `7`:
     - If `weeks_count == 1` and `col <= leading_blanks`, print 5 blank spaces.
     - Else if `current_date <= total_days`:
       - Print `current_date` right-aligned in 4 characters followed by a space.
       - If `col == 6` or `col == 7`, increment `weekend_days` by `1`.
       - Increment `current_date` by `1`.
     - Else, print 5 blank spaces.
   - Print a newline after completing the 7-day row.
9. Print summary lines (`Starts on`, `Total Days`, `Weeks Spanned`, `Weekend Days`).
10. **Stop** the program.
