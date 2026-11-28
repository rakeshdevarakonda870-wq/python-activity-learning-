# Pseudocode — Case Study 02: Railway Fare and Reservation Calculator (PDF #6)

```text
BEGIN
    READ AND VALIDATE num_passengers (1 to 10)
    READ AND VALIDATE distance (> 0)
    READ AND VALIDATE class_choice (1=SL, 2=3A, 3=2A)
    SET multiplier, res_fee_rate, cancel_penalty_rate ACCORDING TO class_choice

    IF distance <= 100 THEN
        slab_fare = distance * 1.20
    ELSE IF distance <= 300 THEN
        slab_fare = (100 * 1.20) + ((distance - 100) * 1.00)
    ELSE
        slab_fare = (100 * 1.20) + (200 * 1.00) + ((distance - 300) * 0.80)
    END IF

    full_class_fare = slab_fare * multiplier
    SET passenger_tickets = EMPTY LIST

    FOR idx FROM 1 TO num_passengers DO
        READ AND VALIDATE name, age (1 to 120), cancel_ans (Y or N)

        IF age < 5 THEN
            passenger_fare = 0.0
            res_fee = 0.0
        ELSE IF age <= 12 THEN
            passenger_fare = full_class_fare * 0.50
            res_fee = res_fee_rate
        ELSE IF age >= 60 THEN
            passenger_fare = full_class_fare * 0.60
            res_fee = res_fee_rate
        ELSE
            passenger_fare = full_class_fare
            res_fee = res_fee_rate
        END IF

        total_paid = passenger_fare + res_fee

        IF cancel_ans == "Y" THEN
            status = "Cancelled"
            IF total_paid == 0.0 THEN
                penalty = 0.0
            ELSE IF total_paid < cancel_penalty_rate THEN
                penalty = total_paid
            ELSE
                penalty = cancel_penalty_rate
            END IF
            refund = total_paid - penalty
        ELSE
            status = "Confirmed"
            penalty = 0.0
            refund = 0.0
        END IF

        APPEND (name, age, concession_label, passenger_fare, res_fee, total_paid, status, penalty, refund) TO passenger_tickets
    END FOR

    FOR EACH ticket IN passenger_tickets DO
        UNPACK ticket AND PRINT ROW
        ACCUMULATE grand_paid, grand_penalty, grand_refund, net_revenue
    END FOR

    PRINT grand_paid, grand_penalty, grand_refund, net_revenue
END
```
