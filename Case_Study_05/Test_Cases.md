# Test Cases — Case Study 05: Advanced Numeric Pattern Generator (PDF #27)

| Test ID | Test Type | Inputs Provided | Expected Output | Actual Observed Result | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **TC-01** | Normal Valid Input | Pattern: `1` (Hollow Diamond)<br>Dimension `n`: `5` | 9-row symmetric hollow diamond with digits `1` through `5` on edges and `1` at top/bottom tips. | Printed 9 cleanly aligned rows (`1`, `2   2`, ..., `5               5`, ..., `1`) and `Total rows printed: 9`. | **PASS** |
| **TC-02** | Boundary Condition | Pattern: `2` (Palindromic Diamond)<br>Minimum `n`: `2` | 3-row diamond: `  1 `, `1 2 1 `, `  1 `. | Printed exact 3-row symmetric pattern and `Total rows printed: 3`. | **PASS** |
| **TC-03** | Invalid Input Recovery | Pattern: `5` → `2`<br>`n`: `1` → `12` → `4` | Rejects choice `5` and dimensions `1` and `12`; prints 7-row palindromic diamond for `n = 4`. | Displayed error prompts for `5`, `1`, and `12`, then printed symmetric 7-row diamond for `n = 4`. | **PASS** |
