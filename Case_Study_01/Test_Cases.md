# Test Cases — Case Study 01: Progressive Electricity Billing (PDF #2)

| Test ID | Test Type | Inputs Provided | Expected Output | Actual Observed Result | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **TC-01** | Normal Valid Input | Months: `4`<br>Units: `90`, `150`, `350`, `210` | Bills: `230.00`, `425.00`, `1493.75` (with 5% surcharge ₹68.75), `650.00`.<br>Total: ₹`2798.75`, Avg: ₹`699.69`, Highest: Month 3.<br>Alerts for Month 1→2 (`+84.78%`) and Month 2→3 (`+251.47%`). | Exact bills, total ₹`2798.75`, average ₹`699.69`, highest Month 3, and both alerts (`+84.78%`, `+251.47%`) printed accurately. | **PASS** |
| **TC-02** | Boundary Condition | Months: `1`<br>Units: `0` | Energy: `0.00`, Fixed: `50.00`, Rebate: `25.00`, Total: ₹`25.00`.<br>Multi-month comparison skipped with message. | Printed Total ₹`25.00` (after ₹25 rebate) and `"Only 1 month entered; comparison across months is not applicable."` | **PASS** |
| **TC-03** | Invalid Input Recovery | Months: `abc` → `15` → `2`<br>Month 1 units: `-10` → `40`<br>Month 2 units: `100` | Rejects `abc`, `15`, and `-10` with error prompts and recovers cleanly.<br>Bills: `105.00` (with ₹25 rebate), `250.00`; Alert Month 1→2 (`+138.10%`). | Error prompts displayed for all 3 invalid inputs; computed Month 1 = ₹`105.00`, Month 2 = ₹`250.00`, Total = ₹`355.00`, Alert `+138.10%`. | **PASS** |
