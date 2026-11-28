# Algorithm — Case Study 04: ATM Transaction Sequence Simulation (PDF #13)

1. **Start** the program.
2. Set policy constants: `MIN_BALANCE = 500.0`, `MAX_SINGLE_DEPOSIT = 50000.0`, `MAX_SINGLE_WITHDRAWAL = 20000.0`, `MAX_DAILY_WITHDRAWAL = 40000.0`.
3. Prompt for and validate initial `balance >= 500.0`. Repeat until valid.
4. Initialize `daily_withdrawn = 0.0`, `tx_counter = 0`, `accepted_count = 0`, `rejected_count = 0`, `total_deposited = 0.0`, and `transactions = []`.
5. Repeat indefinitely:
   - Display ATM Menu (`1. Deposit`, `2. Withdraw`, `3. Check Balance`, `4. Exit`).
   - Read `choice`.
   - **If `choice == "1"` (Deposit):**
     - Read deposit amount string and increment `tx_counter`.
     - If not a valid number, `<= 0`, or `> 50000.0`, print rejection reason, increment `rejected_count`, and append a `REJECTED` tuple.
     - Otherwise, add to `balance` and `total_deposited`, increment `accepted_count`, and append a `SUCCESS` tuple.
   - **Else if `choice == "2"` (Withdraw):**
     - Read withdrawal amount string and increment `tx_counter`.
     - Reject if non-numeric, `<= 0`, not divisible by `100`, `> 20000.0`, `(daily_withdrawn + amt) > 40000.0`, or `(balance - amt) < 500.0`; increment `rejected_count` and append a `REJECTED` tuple.
     - Otherwise, deduct from `balance`, add to `daily_withdrawn`, increment `accepted_count`, and append a `SUCCESS` tuple.
   - **Else if `choice == "3"` (Balance Inquiry):**
     - Print `balance` and remaining daily withdrawal limit (`MAX_DAILY_WITHDRAWAL - daily_withdrawn`).
   - **Else if `choice == "4"` (Exit):**
     - Break out of the loop.
   - **Else:**
     - Print invalid menu option message.
6. Traverse `transactions`, unpack each tuple, and print the formatted transaction summary table along with total attempts, deposits, withdrawals, and closing balance.
7. **Stop** the program.
