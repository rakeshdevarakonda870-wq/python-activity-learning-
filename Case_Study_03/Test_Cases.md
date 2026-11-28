# Test Cases — Case Study 03: Attendance Recovery Computation (PDF #12)

| Test ID | Test Type | Inputs Provided | Expected Output | Actual Observed Result | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **TC-01** | Normal Valid Input | Total: `80`, Attended: `52`, Target: `75` | Current: `65.00%` (Shortfall `10.00%`).<br>100% scenario: `32` classes (`84/112`).<br>90% scenario: `48` classes (attend `44`, `96/128`).<br>80% scenario: `144` classes (attend `116`, `168/224`). | Computed `65.00%` and exact recovery counts: `32`, `48` (attend `44`), and `144` (attend `116`), all reaching `75.00%`. | **PASS** |
| **TC-02** | Boundary Condition | Total: `100`, Attended: `75`, Target: `75` | Current: `75.00%`, Status: `ELIGIBLE`, Buffer: `0` consecutive classes. | Printed `STATUS: ELIGIBLE!` and `Buffer available: You can miss up to 0 consecutive upcoming class(es).` | **PASS** |
| **TC-03** | Invalid Input + Special Edge Case | Total: `0` → `50`<br>Attended: `60` → `40`<br>Target: `150` → `100` | Rejects `0`, `60` (>50), and `150` (>100).<br>For `40/50` (`80.00%`) aiming for `100%`, reports all 3 scenarios as mathematically impossible. | Recovered from all invalid inputs and printed `Mathematically impossible` for 100%, 90%, and 80% scenarios. | **PASS** |
