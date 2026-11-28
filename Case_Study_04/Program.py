# Case Study 04 (PDF #13): ATM Transaction Sequence Simulation
# Syllabus Concepts: While Loop, Conditionals, Variables, Operators, Lists, Tuples, Tuple Unpacking

print("=" * 65)
print("               ATM TRANSACTION SEQUENCE SIMULATOR")
print("=" * 65)

# Account policy constants
MIN_BALANCE = 500.00
MAX_SINGLE_DEPOSIT = 50000.00
MAX_SINGLE_WITHDRAWAL = 20000.00
MAX_DAILY_WITHDRAWAL = 40000.00

# Step 1: Validate initial balance (>= MIN_BALANCE)
while True:
    raw_bal = input(f"Enter initial account balance (minimum Rs. {MIN_BALANCE:.2f}): ").strip()
    valid_bal = False
    if len(raw_bal) > 0 and raw_bal.count(".") <= 1:
        if raw_bal.replace(".", "", 1).isdigit():
            valid_bal = True
    if valid_bal:
        balance = float(raw_bal)
        if balance >= MIN_BALANCE:
            break
    print(f"Invalid amount! Balance must be a number >= Rs. {MIN_BALANCE:.2f}.")

daily_withdrawn = 0.0
tx_counter = 0
accepted_count = 0
rejected_count = 0
total_deposited = 0.0

# List of transaction tuples: (tx_no, tx_type, amount, status, note, balance_after)
transactions = []

# Step 2: Menu-driven transaction loop
while True:
    print("\n--- ATM MENU ---")
    print("1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Check Current Balance")
    print("4. Exit & Show Transaction Summary")

    choice = input("Select an option (1-4): ").strip()

    if choice == "1":
        raw_amt = input("Enter deposit amount (Rs.): ").strip()
        valid_amt = False
        if len(raw_amt) > 0 and raw_amt.count(".") <= 1:
            if raw_amt.replace(".", "", 1).isdigit():
                valid_amt = True

        tx_counter = tx_counter + 1
        if not valid_amt:
            print("Transaction Rejected: Invalid numeric amount.")
            rejected_count = rejected_count + 1
            transactions.append((tx_counter, "DEPOSIT", 0.0, "REJECTED", "Invalid input", balance))
        else:
            amt = float(raw_amt)
            if amt <= 0:
                print("Transaction Rejected: Deposit amount must be greater than 0.")
                rejected_count = rejected_count + 1
                transactions.append((tx_counter, "DEPOSIT", amt, "REJECTED", "Non-positive amount", balance))
            elif amt > MAX_SINGLE_DEPOSIT:
                print(f"Transaction Rejected: Single deposit cannot exceed Rs. {MAX_SINGLE_DEPOSIT:.2f}.")
                rejected_count = rejected_count + 1
                transactions.append((tx_counter, "DEPOSIT", amt, "REJECTED", "Exceeds single limit", balance))
            else:
                balance = balance + amt
                total_deposited = total_deposited + amt
                accepted_count = accepted_count + 1
                print(f"Deposit Successful! Updated Balance: Rs. {balance:.2f}")
                transactions.append((tx_counter, "DEPOSIT", amt, "SUCCESS", "Credited", balance))

    elif choice == "2":
        raw_amt = input("Enter withdrawal amount (multiple of 100): ").strip()
        valid_amt = False
        if len(raw_amt) > 0 and raw_amt.count(".") <= 1:
            if raw_amt.replace(".", "", 1).isdigit():
                valid_amt = True

        tx_counter = tx_counter + 1
        if not valid_amt:
            print("Transaction Rejected: Invalid numeric amount.")
            rejected_count = rejected_count + 1
            transactions.append((tx_counter, "WITHDRAW", 0.0, "REJECTED", "Invalid input", balance))
        else:
            amt = float(raw_amt)
            if amt <= 0:
                print("Transaction Rejected: Withdrawal amount must be greater than 0.")
                rejected_count = rejected_count + 1
                transactions.append((tx_counter, "WITHDRAW", amt, "REJECTED", "Non-positive amount", balance))
            elif amt % 100 != 0:
                print("Transaction Rejected: Amount must be a multiple of Rs. 100.")
                rejected_count = rejected_count + 1
                transactions.append((tx_counter, "WITHDRAW", amt, "REJECTED", "Not multiple of 100", balance))
            elif amt > MAX_SINGLE_WITHDRAWAL:
                print(f"Transaction Rejected: Single withdrawal limit is Rs. {MAX_SINGLE_WITHDRAWAL:.2f}.")
                rejected_count = rejected_count + 1
                transactions.append((tx_counter, "WITHDRAW", amt, "REJECTED", "Exceeds single limit", balance))
            elif (daily_withdrawn + amt) > MAX_DAILY_WITHDRAWAL:
                print(f"Transaction Rejected: Daily withdrawal limit of Rs. {MAX_DAILY_WITHDRAWAL:.2f} exceeded.")
                rejected_count = rejected_count + 1
                transactions.append((tx_counter, "WITHDRAW", amt, "REJECTED", "Exceeds daily limit", balance))
            elif (balance - amt) < MIN_BALANCE:
                print(f"Transaction Rejected: Insufficient balance (must maintain Rs. {MIN_BALANCE:.2f}).")
                rejected_count = rejected_count + 1
                transactions.append((tx_counter, "WITHDRAW", amt, "REJECTED", "Insufficient balance", balance))
            else:
                balance = balance - amt
                daily_withdrawn = daily_withdrawn + amt
                accepted_count = accepted_count + 1
                print(f"Withdrawal Successful! Remaining Balance: Rs. {balance:.2f}")
                transactions.append((tx_counter, "WITHDRAW", amt, "SUCCESS", "Dispensed", balance))

    elif choice == "3":
        print(f"Current Available Balance: Rs. {balance:.2f}")
        print(f"Remaining Daily Withdrawal Limit: Rs. {MAX_DAILY_WITHDRAWAL - daily_withdrawn:.2f}")

    elif choice == "4":
        break
    else:
        print("Invalid menu option! Please select 1, 2, 3, or 4.")

# Step 3: Print final transaction summary
print("\n" + "=" * 82)
print("                            ATM TRANSACTION SUMMARY")
print("=" * 82)

if len(transactions) == 0:
    print("No deposit or withdrawal transactions were performed.")
else:
    print(f"{'Tx#':<5}{'Type':<11}{'Amount(Rs)':>13}  {'Status':<10}{'Remark':<22}{'Balance(Rs)':>15}")
    print("-" * 82)
    for tx in transactions:
        tx_no, tx_type, amt, status, note, bal_after = tx
        print(f"{tx_no:<5}{tx_type:<11}{amt:>13.2f}  {status:<10}{note:<22}{bal_after:>15.2f}")

print("-" * 82)
print(f"Total Attempts       : {tx_counter} (Accepted: {accepted_count}, Rejected: {rejected_count})")
print(f"Total Deposited      : Rs. {total_deposited:.2f}")
print(f"Total Withdrawn      : Rs. {daily_withdrawn:.2f}")
print(f"Closing Balance      : Rs. {balance:.2f}")
print("=" * 82)
