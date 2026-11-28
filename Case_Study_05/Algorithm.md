# Algorithm — Case Study 05: Advanced Numeric Pattern Generator (PDF #27)

1. **Start** the program.
2. Display pattern options (`1` = Hollow Numeric Diamond, `2` = Symmetric Palindromic Numeric Diamond) and validate `pattern_choice` (`"1"` or `"2"`).
3. Read and validate integer dimension `n` such that `2 <= n <= 9`.
4. Initialize `rows_printed = 0`.
5. **If `pattern_choice == "1"` (Hollow Numeric Diamond):**
   - For `row` from `1` to `n`:
     - Print `n - row` double-spaces (`"  "`).
     - Set `width = (2 * row) - 1`.
     - For `col` from `1` to `width`: if `col == 1` or `col == width`, print `row` followed by a space; else print `"  "`.
     - Print newline and increment `rows_printed`.
   - For `row` from `n - 1` down to `1`:
     - Repeat the same spacing and edge-printing logic and increment `rows_printed`.
6. **Else (`pattern_choice == "2"`, Palindromic Numeric Diamond):**
   - For `row` from `1` to `n`:
     - Print `n - row` double-spaces (`"  "`).
     - Print ascending numbers `1` to `row`, then descending numbers `row - 1` down to `1`.
     - Print newline and increment `rows_printed`.
   - For `row` from `n - 1` down to `1`:
     - Repeat the same spacing and palindromic loop logic and increment `rows_printed`.
7. Display `rows_printed`.
8. **Stop** the program.
