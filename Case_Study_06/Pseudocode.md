# Pseudocode — Case Study 06: Password Policy Validation Engine (PDF #29)

```text
BEGIN
    SET SPECIAL_CHARS = "!@#$%^&*()-_=+[]{}|;:,.<>?/"
    SET PROHIBITED_WORDS = ("password", "admin", "1234", "qwerty", "welcome")

    READ AND VALIDATE pwd_count (1 to 10)
    SET results = EMPTY LIST

    FOR idx FROM 1 TO pwd_count DO
        READ pwd
        SET failures = EMPTY LIST

        IF LENGTH(pwd) < 8 THEN
            APPEND "Length < 8" TO failures
        END IF

        IF " " IN pwd THEN
            APPEND "Contains whitespace" TO failures
        END IF

        SET has_upper = FALSE, has_lower = FALSE, has_digit = FALSE, has_special = FALSE
        FOR EACH ch IN pwd DO
            IF ch IS UPPERCASE THEN has_upper = TRUE
            ELSE IF ch IS LOWERCASE THEN has_lower = TRUE
            ELSE IF ch IS DIGIT THEN has_digit = TRUE
            ELSE IF ch IN SPECIAL_CHARS THEN has_special = TRUE
            END IF
        END FOR

        IF NOT has_upper THEN APPEND "Missing uppercase" TO failures
        IF NOT has_lower THEN APPEND "Missing lowercase" TO failures
        IF NOT has_digit THEN APPEND "Missing digit" TO failures
        IF NOT has_special THEN APPEND "Missing special char" TO failures

        FOR i FROM 0 TO LENGTH(pwd) - 3 DO
            IF pwd[i] == pwd[i + 1] AND pwd[i + 1] == pwd[i + 2] THEN
                APPEND "3 consecutive identical chars" TO failures
                BREAK
            END IF
        END FOR

        SET lower_pwd = LOWERCASE(pwd)
        FOR EACH bad_word IN PROHIBITED_WORDS DO
            IF bad_word IN lower_pwd THEN
                RECORD bad_word
            END IF
        END FOR
        IF ANY bad_word MATCHED THEN
            APPEND "Contains prohibited substring" TO failures
        END IF

        APPEND (idx, pwd, LENGTH(failures) == 0, failures) TO results
    END FOR

    FOR EACH item IN results DO
        UNPACK item INTO idx, pwd, is_valid, failures
        IF is_valid THEN
            PRINT "STRONG / VALID"
        ELSE
            PRINT "WEAK / INVALID" AND EACH reason IN failures
        END IF
    END FOR
END
```
