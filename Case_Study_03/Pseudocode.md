# Pseudocode — Case Study 03: Attendance Recovery Computation (PDF #12)

```text
BEGIN
    READ AND VALIDATE total_classes (> 0)
    READ AND VALIDATE attended_classes (0 <= attended_classes <= total_classes)
    READ AND VALIDATE target_pct (1.0 <= target_pct <= 100.0)

    current_pct = (attended_classes / total_classes) * 100.0
    PRINT total_classes, attended_classes, current_pct, target_pct

    IF current_pct >= target_pct THEN
        PRINT "STATUS: ELIGIBLE"
        missable = 0
        sim_total = total_classes
        WHILE ((attended_classes / (sim_total + 1)) * 100.0) >= target_pct DO
            sim_total = sim_total + 1
            missable = missable + 1
        END WHILE
        PRINT "Buffer available:", missable, "classes"
    ELSE
        PRINT "STATUS: NOT ELIGIBLE"
        scenarios = [
            ("100% Future Attendance", 1, 1, 100.0),
            ("90% Future Attendance", 9, 10, 90.0),
            ("80% Future Attendance", 4, 5, 80.0)
        ]

        FOR EACH scenario IN scenarios DO
            UNPACK scenario INTO label, attend_per_cycle, cycle_len, scenario_pct
            IF scenario_pct <= target_pct THEN
                PRINT "Mathematically impossible"
            ELSE
                sim_attended = attended_classes
                sim_total = total_classes
                extra_classes = 0
                extra_attended = 0
                WHILE ((sim_attended / sim_total) * 100.0) < target_pct DO
                    cycle_pos = (extra_classes MOD cycle_len) + 1
                    sim_total = sim_total + 1
                    extra_classes = extra_classes + 1
                    IF cycle_pos <= attend_per_cycle THEN
                        sim_attended = sim_attended + 1
                        extra_attended = extra_attended + 1
                    END IF
                END WHILE
                PRINT extra_classes, extra_attended, sim_attended, sim_total
            END IF
        END FOR
    END IF
END
```
