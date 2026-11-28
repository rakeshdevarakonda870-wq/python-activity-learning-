# Pseudocode — Case Study 05: Advanced Numeric Pattern Generator (PDF #27)

```text
BEGIN
    READ AND VALIDATE pattern_choice ("1" or "2")
    READ AND VALIDATE n (integer from 2 to 9)
    SET rows_printed = 0

    IF pattern_choice == "1" THEN
        FOR row FROM 1 TO n DO
            PRINT "  " REPEATED (n - row) TIMES WITHOUT NEWLINE
            SET width = (2 * row) - 1
            FOR col FROM 1 TO width DO
                IF col == 1 OR col == width THEN
                    PRINT row, " " WITHOUT NEWLINE
                ELSE
                    PRINT "  " WITHOUT NEWLINE
                END IF
            END FOR
            PRINT NEWLINE
            rows_printed = rows_printed + 1
        END FOR

        FOR row FROM n - 1 DOWN TO 1 DO
            PRINT "  " REPEATED (n - row) TIMES WITHOUT NEWLINE
            SET width = (2 * row) - 1
            FOR col FROM 1 TO width DO
                IF col == 1 OR col == width THEN
                    PRINT row, " " WITHOUT NEWLINE
                ELSE
                    PRINT "  " WITHOUT NEWLINE
                END IF
            END FOR
            PRINT NEWLINE
            rows_printed = rows_printed + 1
        END FOR
    ELSE
        FOR row FROM 1 TO n DO
            PRINT "  " REPEATED (n - row) TIMES WITHOUT NEWLINE
            FOR num FROM 1 TO row DO
                PRINT num, " " WITHOUT NEWLINE
            END FOR
            FOR num FROM row - 1 DOWN TO 1 DO
                PRINT num, " " WITHOUT NEWLINE
            END FOR
            PRINT NEWLINE
            rows_printed = rows_printed + 1
        END FOR

        FOR row FROM n - 1 DOWN TO 1 DO
            PRINT "  " REPEATED (n - row) TIMES WITHOUT NEWLINE
            FOR num FROM 1 TO row DO
                PRINT num, " " WITHOUT NEWLINE
            END FOR
            FOR num FROM row - 1 DOWN TO 1 DO
                PRINT num, " " WITHOUT NEWLINE
            END FOR
            PRINT NEWLINE
            rows_printed = rows_printed + 1
        END FOR
    END IF

    PRINT "Total rows printed:", rows_printed
END
```
