# Test Cases — Case Study 09: Student Marks Matrix Analysis (PDF #42)

| Test ID | Test Type | Inputs Provided | Expected Output | Actual Observed Result | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **TC-01** | Normal Valid Input | 3 students (`Ananya`, `Rahul`, `Sneha`), 3 subjects (`Maths`, `Python`, `Physics`)<br>Marks: `[88,92,76]`, `[45,55,35]`, `[90,85,30]` | Ananya: Total `256.00`, Avg `85.33`, `PASS` (Top Performer).<br>Rahul: `135.00`, `FAIL`; Sneha: `205.00`, `FAIL`.<br>Physics class avg `47.00` (< `50.0`) flagged as low average. | Exact row/column stats, Top Performer `Ananya (256.00)`, and `Physics (Average: 47.00)` flagged. | **PASS** |
| **TC-02** | Boundary Condition | 1 student (`Vikram`), 1 subject (`C_Lab`), Mark: `40` | Total `40.00`, Avg `40.00`, `PASS` (exact pass boundary `40`), `C_Lab` flagged as `< 50.0`. | Printed `Vikram` `PASS`, Pass Count `1/1`, and `C_Lab (Average: 40.00)` flagged. | **PASS** |
| **TC-03** | Invalid Input Recovery | Students: `0` → `1`, Subjects: `0` → `1`<br>Empty subject/student names rejected<br>Marks: `105` → `abc` → `78` | Rejects `0`, empty names, `105`, and `abc`; evaluates `Pooja` in `DSA` with `78.00`, `PASS`, no weak subjects. | Recovered cleanly from all 6 invalid inputs and printed `Pooja` `78.00` `PASS` and benchmark met message. | **PASS** |
