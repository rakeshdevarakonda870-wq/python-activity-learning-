# Pseudocode — Case Study 07: Text Compression Using Character Runs (PDF #35)

```text
BEGIN
    REPEAT
        READ text
    UNTIL LENGTH(text) > 0

    SET encoded = ""
    SET run_count = 1
    SET runs_detected = 0

    FOR i FROM 1 TO LENGTH(text) - 1 DO
        IF text[i] == text[i - 1] THEN
            run_count = run_count + 1
        ELSE
            encoded = encoded + text[i - 1] + TO_STRING(run_count)
            runs_detected = runs_detected + 1
            run_count = 1
        END IF
    END FOR

    encoded = encoded + text[LENGTH(text) - 1] + TO_STRING(run_count)
    runs_detected = runs_detected + 1

    orig_len = LENGTH(text)
    enc_len = LENGTH(encoded)
    diff = orig_len - enc_len
    pct_change = (diff / orig_len) * 100.0

    PRINT text, encoded, runs_detected, orig_len, enc_len

    IF enc_len < orig_len THEN
        PRINT "BENEFICIAL", diff, pct_change
    ELSE IF enc_len == orig_len THEN
        PRINT "NEUTRAL"
    ELSE
        PRINT "NOT BENEFICIAL", (enc_len - orig_len)
    END IF
END
```
