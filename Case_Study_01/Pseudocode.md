# Pseudocode — Case Study 01: Progressive Electricity Billing (PDF #2)

```text
BEGIN
    REPEAT
        READ months_count
    UNTIL months_count IS INTEGER AND 1 <= months_count <= 12

    SET monthly_records = EMPTY LIST
    SET fixed_charge = 50.00

    FOR month FROM 1 TO months_count DO
        REPEAT
            READ units
        UNTIL units IS NUMERIC AND units >= 0

        IF units <= 100 THEN
            energy_charge = units * 2.00
        ELSE IF units <= 200 THEN
            energy_charge = (100 * 2.00) + ((units - 100) * 3.50)
        ELSE IF units <= 300 THEN
            energy_charge = (100 * 2.00) + (100 * 3.50) + ((units - 200) * 5.00)
        ELSE
            energy_charge = (100 * 2.00) + (100 * 3.50) + (100 * 5.00) + ((units - 300) * 6.50)
        END IF

        IF units > 300 THEN
            surcharge = energy_charge * 0.05
        ELSE
            surcharge = 0.00
        END IF

        IF units <= 50 THEN
            rebate = 25.00
        ELSE
            rebate = 0.00
        END IF

        total_bill = energy_charge + fixed_charge + surcharge - rebate
        IF total_bill < 0 THEN
            total_bill = 0.00
        END IF

        APPEND (month, units, energy_charge, surcharge, rebate, total_bill) TO monthly_records
    END FOR

    SET total_all_bills = 0.0
    SET highest_bill = -1.0
    SET highest_month = 0

    FOR EACH record IN monthly_records DO
        UNPACK record INTO month_no, units, energy_charge, surcharge, rebate, total_bill
        PRINT month_no, units, energy_charge, fixed_charge, surcharge, rebate, total_bill
        total_all_bills = total_all_bills + total_bill
        IF total_bill > highest_bill THEN
            highest_bill = total_bill
            highest_month = month_no
        END IF
    END FOR

    average_bill = total_all_bills / months_count
    PRINT total_all_bills, average_bill, highest_month, highest_bill

    IF months_count == 1 THEN
        PRINT "Only 1 month entered; comparison not applicable."
    ELSE
        SET unusual_found = FALSE
        FOR i FROM 1 TO LENGTH(monthly_records) - 1 DO
            prev_bill = monthly_records[i - 1][5]
            curr_bill = monthly_records[i][5]
            IF prev_bill > 0 THEN
                pct_change = ((curr_bill - prev_bill) / prev_bill) * 100
                IF pct_change > 25.0 THEN
                    PRINT "ALERT: Unusual increase of", pct_change, "%"
                    unusual_found = TRUE
                END IF
            END IF
        END FOR
        IF NOT unusual_found THEN
            PRINT "No unusual increases detected."
        END IF
    END IF
END
```
