# Test Cases — Case Study 04: ATM Transaction Sequence Simulation (PDF #13)

| Test ID | Test Type | Inputs Provided | Expected Output | Actual Observed Result | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **TC-01** | Normal Valid Input | Initial: `5000`<br>`1` → `2500` (Deposit)<br>`2` → `3000` (Withdraw)<br>`3` (Check)<br>`4` (Exit) | Deposit succeeds (`7500.00`); Withdraw succeeds (`4500.00`); Balance check shows `4500.00` & remaining daily limit `37000.00`; Summary shows 2 accepted, 0 rejected. | Exact balances (`7500.00`, `4500.00`), daily limit (`37000.00`), and 2 `SUCCESS` rows in summary. | **PASS** |
| **TC-02** | Boundary Condition | Initial: `500`<br>`2` → `100` (Withdraw)<br>`4` (Exit) | Withdrawal rejected because balance cannot drop below minimum ₹`500.00`. Closing balance stays ₹`500.00`. | Rejected with `"Insufficient balance (must maintain Rs. 500.00)."` and logged `REJECTED` in summary. | **PASS** |
| **TC-03** | Invalid & Limit Conditions | Initial: `100` → `10000`<br>`1` → `-50`, `1` → `60000`<br>`2` → `550`, `2` → `25000`<br>`9`, `4` | Rejects initial `< 500`; rejects `-50` deposit, `60000` (>50k), `550` (not multiple of 100), `25000` (>20k), and menu option `9`; balance remains `10000.00`. | All 4 invalid transactions rejected with exact reasons, `9` flagged invalid, closing balance `10000.00`. | **PASS** |
