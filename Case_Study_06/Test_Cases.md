# Test Cases — Case Study 06: Password Policy Validation Engine (PDF #29)

| Test ID | Test Type | Inputs Provided | Expected Output | Actual Observed Result | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **TC-01** | Normal Valid Input | Count: `3`<br>1: `BTech@2026`<br>2: `pass123`<br>3: `Aa1!aaaa` | #1: `STRONG / VALID`.<br>#2: `WEAK` (length 7, no uppercase, no special char).<br>#3: `WEAK` (3+ consecutive identical chars).<br>Summary: 1 passed, 2 failed. | Exact match: #1 `STRONG / VALID`, #2 flagged 3 issues, #3 flagged 1 issue (`aaaa`), Summary: `1 passed, 2 failed out of 3`. | **PASS** |
| **TC-02** | Boundary Condition | Count: `1`<br>1: `Ab1!xyzw` (exact 8 chars) | Minimum length `8` passes along with all 4 character classes and no repeats/banned words → `STRONG / VALID`. | Output: `Password #1 ('Ab1!xyzw'): STRONG / VALID`, Summary `1 passed, 0 failed`. | **PASS** |
| **TC-03** | Invalid Input + Special Rules | Count: `0` → `2`<br>1: `My Admin@1`<br>2: `Qwerty99!` | Rejects `0`; flags space and case-insensitive `admin` in #1, and `qwerty` in #2; Summary 0 passed, 2 failed. | Recovered from `0`; flagged whitespace + `admin` on #1 and `qwerty` on #2; Summary `0 passed, 2 failed`. | **PASS** |
