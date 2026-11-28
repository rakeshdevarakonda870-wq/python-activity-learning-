# Pseudocode — Case Study 04: ATM Transaction Sequence Simulation (PDF #13)

```text
BEGIN
    SET MIN_BALANCE = 500.00
    SET MAX_SINGLE_DEPOSIT = 50000.00
    SET MAX_SINGLE_WITHDRAWAL = 20000.00
    SET MAX_DAILY_WITHDRAWAL = 40000.00

    READ AND VALIDATE initial balance (>= MIN_BALANCE)
    SET daily_withdrawn = 0.0, tx_counter = 0, accepted_count = 0, rejected_count = 0
    SET total_deposited = 0.0, transactions = EMPTY LIST

    WHILE TRUE DO
        PRINT ATM MENU (1: Deposit, 2: Withdraw, 3: Balance, 4: Exit)
        READ choice

        IF choice == "1" THEN
            READ amt
            tx_counter = tx_counter + 1
            IF amt INVALID OR amt <= 0 OR amt > MAX_SINGLE_DEPOSIT THEN
                rejected_count = rejected_count + 1
                APPEND (tx_counter, "DEPOSIT", amt, "REJECTED", reason, balance) TO transactions
            ELSE
                balance = balance + amt
                total_deposited = total_deposited + amt
                accepted_count = accepted_count + 1
                APPEND (tx_counter, "DEPOSIT", amt, "SUCCESS", "Credited", balance) TO transactions
            END IF
        ELSE IF choice == "2" THEN
            READ amt
            tx_counter = tx_counter + 1
            IF amt INVALID OR amt <= 0 OR (amt MOD 100 != 0) OR amt > MAX_SINGLE_WITHDRAWAL
               OR (daily_withdrawn + amt > MAX_DAILY_WITHDRAWAL) OR (balance - amt < MIN_BALANCE) THEN
                rejected_count = rejected_count + 1
                APPEND (tx_counter, "WITHDRAW", amt, "REJECTED", reason, balance) TO transactions
            ELSE
                balance = balance - amt
                daily_withdrawn = daily_withdrawn + amt
                accepted_count = accepted_count + 1
                APPEND (tx_counter, "WITHDRAW", amt, "SUCCESS", "Dispensed", balance) TO transactions
            END IF
        ELSE IF choice == "3" THEN
            PRINT balance, (MAX_DAILY_WITHDRAWAL - daily_withdrawn)
        ELSE IF choice == "4" THEN
            BREAK
        ELSE
            PRINT "Invalid menu option"
        END IF
    END WHILE

    FOR EACH tx IN transactions DO
        UNPACK tx AND PRINT ROW
    END FOR
    PRINT tx_counter, accepted_count, rejected_count, total_deposited, daily_withdrawn, balance
END
```
