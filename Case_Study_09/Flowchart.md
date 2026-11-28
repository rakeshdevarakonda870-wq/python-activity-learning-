# Flowchart — Case Study 09: Student Marks Matrix Analysis (PDF #42)

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Input num_students (1-20) and num_subjects (1-10)"/]
    B --> C{"Valid counts?"}
    C -- No --> B
    C -- Yes --> D[/"Input subject_names list"/]
    D --> E["Loop i = 0 to num_students - 1: read name & row_marks (0-100)"]
    E --> F["Append row_marks to nested list marks_matrix"]
    F --> G["Row-wise loop: compute student total, avg, max, min, PASS/FAIL"]
    G --> H["Find highest_total and collect top_performers"]
    H --> I["Column-wise loop: compute subject avg, max, min, pass_count"]
    I --> J{"Subject avg < 50.0?"}
    J -- Yes --> K["Append (subject, avg) to weak_subjects"]
    J -- No --> L["Continue next subject"]
    K --> L
    L --> M{"More subjects?"}
    M -- Yes --> I
    M -- No --> N[/"Print weak_subjects summary"/]
    N --> O(["End"])
```
