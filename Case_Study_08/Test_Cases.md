# Test Cases — Case Study 08: Nested Loop Calendar Generator (PDF #37)

| Test ID | Test Type | Inputs Provided | Expected Output | Actual Observed Result | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **TC-01** | Normal Valid Input | Label: `October 2026`<br>Start: `4` (Thu), Days: `31` | 3 leading blank cells before `1` under `Thu`; 5 weeks spanned; 9 weekend days (`3,4,10,11,17,18,24,25,31`). | `1` aligned under `Thu`, 31 aligned cleanly across 5 rows, `Weeks Spanned: 5`, `Weekend Days: 9`. | **PASS** |
| **TC-02** | Boundary Condition | Label: `February 2025`<br>Start: `1` (Mon), Days: `28` | Exact 4×7 grid (`1` to `28`) with 0 leading/trailing blanks; `Weeks Spanned: 4`, `Weekend Days: 8`. | Exact 4-week grid from Mon `1` to Sun `28`, `Weeks Spanned: 4`, `Weekend Days: 8`. | **PASS** |
| **TC-03** | Invalid Input + 6-Week Edge | Label: `""` → `March 2026`<br>Start: `9` → `7` (Sun)<br>Days: `32` → `31` | Rejects empty label, `9`, and `32`; 31-day month starting on Sunday spans `6` weeks with `9` weekend days. | Rejected all 3 invalid inputs; rendered 6-week grid (`1` on Sunday row 1, `30–31` on row 6), `Weeks Spanned: 6`, `Weekend Days: 9`. | **PASS** |
