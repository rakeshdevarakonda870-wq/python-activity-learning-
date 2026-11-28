# Case Study 09 (PDF #42): Student Marks Matrix Analysis
# Syllabus Concepts: Nested Lists, Nested Loops, Lists, Conditionals, Variables, Operators

print("=" * 72)
print("                 STUDENT MARKS MATRIX ANALYSIS")
print("=" * 72)

# Step 1: Validate number of students (1 to 20) and subjects (1 to 10)
while True:
    raw_s = input("Enter number of students (1 to 20): ").strip()
    if raw_s.isdigit():
        num_students = int(raw_s)
        if 1 <= num_students <= 20:
            break
    print("Invalid input! Enter a whole number from 1 to 20.")

while True:
    raw_sub = input("Enter number of subjects (1 to 10): ").strip()
    if raw_sub.isdigit():
        num_subjects = int(raw_sub)
        if 1 <= num_subjects <= 10:
            break
    print("Invalid input! Enter a whole number from 1 to 10.")

# Step 2: Input subject names
subject_names = []
print("\nEnter Subject Names:")
for j in range(num_subjects):
    while True:
        sub = input(f"  Subject {j + 1} name: ").strip()
        if len(sub) > 0:
            subject_names.append(sub)
            break
        print("  Subject name cannot be empty.")

# Step 3: Input student names and marks matrix (nested list: students x subjects)
student_names = []
marks_matrix = []

for i in range(num_students):
    print(f"\n--- Student {i + 1} ---")
    while True:
        sname = input("  Student name: ").strip()
        if len(sname) > 0:
            student_names.append(sname)
            break
        print("  Student name cannot be empty.")

    row_marks = []
    for j in range(num_subjects):
        while True:
            raw_mark = input(f"  Marks in {subject_names[j]} (0 to 100): ").strip()
            valid_mark = False
            if len(raw_mark) > 0 and raw_mark.count(".") <= 1:
                if raw_mark.replace(".", "", 1).isdigit():
                    valid_mark = True
            if valid_mark:
                mark = float(raw_mark)
                if 0.0 <= mark <= 100.0:
                    row_marks.append(mark)
                    break
            print("  Invalid mark! Enter a number between 0 and 100.")
    marks_matrix.append(row_marks)

# Step 4: Row-wise analysis (per student)
print("\n" + "=" * 72)
print("                    ROW-WISE STUDENT PERFORMANCE")
print("=" * 72)
print(f"{'Student':<16}{'Total':>10}{'Average':>10}{'Highest':>10}{'Lowest':>10}  {'Result':<10}")
print("-" * 72)

student_totals = []
highest_total = -1.0

for i in range(num_students):
    row = marks_matrix[i]
    row_total = 0.0
    row_max = row[0]
    row_min = row[0]
    passed_all = True

    for mark in row:
        row_total = row_total + mark
        if mark > row_max:
            row_max = mark
        if mark < row_min:
            row_min = mark
        if mark < 40.0:
            passed_all = False

    row_avg = row_total / num_subjects
    student_totals.append(row_total)
    if row_total > highest_total:
        highest_total = row_total

    result_status = "PASS" if passed_all else "FAIL"
    print(f"{student_names[i]:<16}{row_total:>10.2f}{row_avg:>10.2f}{row_max:>10.2f}{row_min:>10.2f}  {result_status:<10}")

# Identify top performer(s)
top_performers = []
for i in range(num_students):
    if student_totals[i] == highest_total:
        top_performers.append(student_names[i])

print("-" * 72)
print(f"Top Performer(s) (Total = {highest_total:.2f}): " + ", ".join(top_performers))

# Step 5: Column-wise analysis (per subject)
print("\n" + "=" * 72)
print("                    COLUMN-WISE SUBJECT ANALYSIS")
print("=" * 72)
print(f"{'Subject':<16}{'Class Avg':>12}{'Highest':>10}{'Lowest':>10}{'Pass Count':>14}")
print("-" * 72)

weak_subjects = []
LOW_AVG_THRESHOLD = 50.0

for j in range(num_subjects):
    col_total = 0.0
    col_max = marks_matrix[0][j]
    col_min = marks_matrix[0][j]
    pass_count = 0

    for i in range(num_students):
        val = marks_matrix[i][j]
        col_total = col_total + val
        if val > col_max:
            col_max = val
        if val < col_min:
            col_min = val
        if val >= 40.0:
            pass_count = pass_count + 1

    col_avg = col_total / num_students
    if col_avg < LOW_AVG_THRESHOLD:
        weak_subjects.append((subject_names[j], col_avg))

    print(f"{subject_names[j]:<16}{col_avg:>12.2f}{col_max:>10.2f}{col_min:>10.2f}{pass_count:>10}/{num_students}")

print("-" * 72)
if len(weak_subjects) == 0:
    print(f"All subjects meet or exceed the {LOW_AVG_THRESHOLD:.1f} class average benchmark.")
else:
    print(f"Subjects with Low Average Performance (< {LOW_AVG_THRESHOLD:.1f}):")
    for sub_name, avg_val in weak_subjects:
        print(f"  - {sub_name} (Average: {avg_val:.2f})")
print("=" * 72)
