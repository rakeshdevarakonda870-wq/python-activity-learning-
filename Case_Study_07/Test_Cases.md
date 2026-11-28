# Test Cases — Case Study 07: Text Compression Using Character Runs (PDF #35)

| Test ID | Test Type | Inputs Provided | Expected Output | Actual Observed Result | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **TC-01** | Normal Valid Input | `AAAAABBBCCDAA` | Encoded: `A5B3C2D1A2`, Runs: `5`, Orig: `13`, Enc: `10`, Result: `BENEFICIAL (Saved 3 char(s), 23.08% smaller)`. | Exact output: `A5B3C2D1A2`, 5 runs, length `13` → `10`, `BENEFICIAL (Saved 3 char(s), 23.08% smaller)`. | **PASS** |
| **TC-02** | Boundary Condition | `X` (single character) | Encoded: `X1`, Runs: `1`, Orig: `1`, Enc: `2`, Result: `NOT BENEFICIAL (Expanded by 1 char(s))`. | Printed `X1`, 1 run, length `1` → `2`, `NOT BENEFICIAL (Expanded by 1 char(s))` with recommendation to retain original. | **PASS** |
| **TC-03** | Invalid Input + Non-Beneficial Expansion | `""` (empty) → `ABCDEF` | Rejects empty string; encodes `ABCDEF` as `A1B1C1D1E1F1` (length `6` → `12`), `NOT BENEFICIAL (Expanded by 6 char(s))`. | Rejected empty string, produced `A1B1C1D1E1F1` (length `6` → `12`), `NOT BENEFICIAL (Expanded by 6 char(s))`. | **PASS** |
