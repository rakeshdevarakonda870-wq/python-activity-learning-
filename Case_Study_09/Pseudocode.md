# Pseudocode — Case Study 09: Student Marks Matrix Analysis (PDF #42)

```text
BEGIN
    READ AND VALIDATE num_students (1 to 20)
    READ AND VALIDATE num_subjects (1 to 10)

    SET subject_names = EMPTY LIST
    FOR j FROM 0 TO num_subjects - 1 DO
        READ AND VALIDATE non-empty subject name; APPEND TO subject_names
    END FOR

    SET student_names = EMPTY LIST
    SET marks_matrix = EMPTY LIST
    FOR i FROM 0 TO num_students - 1 DO
        READ AND VALIDATE non-empty student name; APPEND TO student_names
        SET row_marks = EMPTY LIST
        FOR j FROM 0 TO num_subjects - 1 DO
            READ AND VALIDATE mark (0.0 to 100.0); APPEND TO row_marks
        END FOR
        APPEND row_marks TO marks_matrix
    END FOR

    SET student_totals = EMPTY LIST, highest_total = -1.0
    FOR i FROM 0 TO num_students - 1 DO
        SET row = marks_matrix[i]
        COMPUTE row_total, row_max, row_min, passed_all (all marks >= 40)
        row_avg = row_total / num_subjects
        APPEND row_total TO student_totals
        IF row_total > highest_total THEN highest_total = row_total END IF
        PRINT student_names[i], row_total, row_avg, row_max, row_min, passed_all
    END FOR

    FIND ALL student_names[i] WHERE student_totals[i] == highest_total
    PRINT top_performers

    SET weak_subjects = EMPTY LIST
    FOR j FROM 0 TO num_subjects - 1 DO
        SET col_total = 0.0, col_max = marks_matrix[0][j], col_min = marks_matrix[0][j], pass_count = 0
        FOR i FROM 0 TO num_students - 1 DO
            val = marks_matrix[i][j]
            col_total = col_total + val
            IF val > col_max THEN col_max = val END IF
            IF val < col_min THEN col_min = val END IF
            IF val >= 40.0 THEN pass_count = pass_count + 1 END IF
        END FOR
        col_avg = col_total / num_students
        IF col_avg < 50.0 THEN
            APPEND (subject_names[j], col_avg) TO weak_subjects
        END IF
        PRINT subject_names[j], col_avg, col_max, col_min, pass_count
    END FOR

    PRINT weak_subjects
END
```
