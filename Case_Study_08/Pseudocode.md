# Pseudocode — Case Study 08: Nested Loop Calendar Generator (PDF #37)

```text
BEGIN
    SET WEEKDAYS = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
    SET VALID_LENGTHS = (28, 29, 30, 31)

    READ AND VALIDATE month_label (non-empty)
    READ AND VALIDATE start_day (1 to 7)
    READ AND VALIDATE total_days IN VALID_LENGTHS

    PRINT month_label
    FOR EACH day_name IN WEEKDAYS DO
        PRINT day_name WITHOUT NEWLINE
    END FOR
    PRINT NEWLINE

    SET current_date = 1
    SET weeks_count = 0
    SET weekend_days = 0
    SET leading_blanks = start_day - 1

    WHILE current_date <= total_days DO
        weeks_count = weeks_count + 1
        FOR col FROM 1 TO 7 DO
            IF weeks_count == 1 AND col <= leading_blanks THEN
                PRINT "     " WITHOUT NEWLINE
            ELSE IF current_date <= total_days THEN
                PRINT FORMATTED(current_date) WITHOUT NEWLINE
                IF col == 6 OR col == 7 THEN
                    weekend_days = weekend_days + 1
                END IF
                current_date = current_date + 1
            ELSE
                PRINT "     " WITHOUT NEWLINE
            END IF
        END FOR
        PRINT NEWLINE
    END WHILE

    PRINT WEEKDAYS[start_day - 1], total_days, weeks_count, weekend_days
END
```
