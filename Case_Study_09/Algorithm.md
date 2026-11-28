# Algorithm — Case Study 09: Student Marks Matrix Analysis (PDF #42)

1. **Start** the program.
2. Read and validate `num_students` (`1` to `20`) and `num_subjects` (`1` to `10`).
3. Read `num_subjects` non-empty subject names into list `subject_names`.
4. Initialize empty lists `student_names` and `marks_matrix`.
5. Loop `i` from `0` to `num_students - 1`:
   - Read non-empty student name and append to `student_names`.
   - Initialize `row_marks = []`.
   - Loop `j` from `0` to `num_subjects - 1`: read and validate mark (`0.0` to `100.0`) and append to `row_marks`.
   - Append `row_marks` to `marks_matrix`.
6. **Row-wise Analysis:** Initialize `student_totals = []` and `highest_total = -1.0`. For each student row `i`:
   - Compute `row_total`, `row_max`, `row_min`, and check if all marks `>= 40.0` (`passed_all`).
   - Compute `row_avg = row_total / num_subjects`, append `row_total` to `student_totals`, update `highest_total`, and print the student row.
7. Collect all student names whose total equals `highest_total` into `top_performers` and display them.
8. **Column-wise Analysis:** Initialize `weak_subjects = []`. For each subject column `j`:
   - Traverse all students `i` (`marks_matrix[i][j]`) to compute `col_total`, `col_max`, `col_min`, and `pass_count` (`>= 40.0`).
   - Compute `col_avg = col_total / num_students`. If `col_avg < 50.0`, append `(subject_names[j], col_avg)` to `weak_subjects`.
   - Print the subject statistics row.
9. Display all subjects in `weak_subjects` (or confirm none are below `50.0`).
10. **Stop** the program.
