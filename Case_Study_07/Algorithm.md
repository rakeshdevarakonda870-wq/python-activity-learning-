# Algorithm — Case Study 07: Text Compression Using Character Runs (PDF #35)

1. **Start** the program.
2. Prompt the user for `text` and repeat until `len(text) > 0`.
3. Initialize `encoded = ""`, `run_count = 1`, and `runs_detected = 0`.
4. Loop index `i` from `1` to `len(text) - 1`:
   - If `text[i] == text[i - 1]`, increment `run_count` by `1`.
   - Else:
     - Append `text[i - 1] + str(run_count)` to `encoded`.
     - Increment `runs_detected` by `1`.
     - Reset `run_count = 1`.
5. After the loop ends, append the final run `text[len(text) - 1] + str(run_count)` to `encoded` and increment `runs_detected` by `1`.
6. Compute `orig_len = len(text)`, `enc_len = len(encoded)`, `diff = orig_len - enc_len`, and `pct_change = (diff / orig_len) * 100.0`.
7. Display `text`, `encoded`, `runs_detected`, `orig_len`, and `enc_len`.
8. Compare lengths:
   - If `enc_len < orig_len`, print `BENEFICIAL` with characters saved and percentage.
   - Else if `enc_len == orig_len`, print `NEUTRAL`.
   - Else, print `NOT BENEFICIAL` with expansion count and advise retaining the original string.
9. **Stop** the program.
