# Python Activity-Based Learning (`Python-Activity-Based-Learning`)

## Student Details
> *Please update the placeholders below with your actual academic details before submitting.*

- **Student Name:** `[Enter Your Full Name]`
- **Roll Number / USN:** `[Enter Your Roll Number]`
- **University:** `[Enter Your University Name]`
- **College:** `[Enter Your College Name]`
- **Department:** `[Enter Department, e.g., B.Tech Computer Science and Engineering]`
- **Academic Year:** `[Enter Academic Year, e.g., 2026–2027 (1st Year, Semester I)]`
- **Subject:** `Python Programming (Activity-Based Learning)`
- **Faculty Name:** `[Enter Faculty Name]`

---

## Project Description
This repository contains the complete academic submission for the **1st-Year B.Tech CSE Python Activity-Based Learning (ABL)** assignment. Ten distinct real-world case studies were selected from the university's 100-problem bank and solved strictly using foundational Python 3 concepts prescribed in the first-year syllabus.

Each case study includes:
- Formal Problem Statement, Objectives, and Assumptions
- Step-by-step Algorithm
- Standard Mermaid Flowchart
- Language-independent Pseudocode
- Beginner-friendly, well-commented Python 3 Source Code (`Program.py`)
- Normal, Boundary, and Invalid/Special Test Cases
- Verified Terminal Execution Output (`Sample_Output.txt`)
- Formal Conclusion

---

## Academic Purpose
- **Course Component:** Python Programming — Activity-Based Learning (10 Marks Evaluation)
- **Goal:** Demonstrate strong computational thinking, structured problem-solving, flowchart/algorithm design, and clean beginner-level Python coding without relying on advanced libraries or out-of-syllabus constructs.

---

## Objectives
1. Translate real-world problem descriptions into clear assumptions, algorithms, flowcharts, and pseudocode.
2. Implement logically accurate, readable Python 3 programs using only core syllabus topics.
3. Practice safe input validation using loops and string checks without exception handling (`try`/`except`).
4. Verify program behavior systematically against normal, boundary, and invalid test cases.
5. Present a well-organized, faculty-ready GitHub repository for academic evaluation.

---

## Selected 10 Case Studies

| Folder | PDF # | Case Study Title | Primary Syllabus Concepts Demonstrated |
| :--- | :---: | :--- | :--- |
| [Case_Study_01](./Case_Study_01) | **2** | Progressive Electricity Billing | Variables, operators, `if`/`elif`/`else` slabs, loops, lists, tuples |
| [Case_Study_02](./Case_Study_02) | **6** | Railway Fare and Reservation Calculator | Multi-condition branching, distance slabs, concessions, tuple unpacking |
| [Case_Study_03](./Case_Study_03) | **12** | Attendance Recovery Computation | `while` loop simulation, percentages, scenario tuples |
| [Case_Study_04](./Case_Study_04) | **13** | ATM Transaction Sequence Simulation | Menu `while` loop, limit checks, transaction logging with tuples |
| [Case_Study_05](./Case_Study_05) | **27** | Advanced Numeric Pattern Generator | Pattern generation, nested `for` loops, dimension validation |
| [Case_Study_06](./Case_Study_06) | **29** | Password Policy Validation Engine | Strings, character traversal, repetition & substring checks, lists |
| [Case_Study_07](./Case_Study_07) | **35** | Text Compression Using Character Runs | String indexing, run-length encoding, length comparison |
| [Case_Study_08](./Case_Study_08) | **37** | Nested Loop Calendar Generator | Nested loops, formatted grid alignment, tuples |
| [Case_Study_09](./Case_Study_09) | **42** | Student Marks Matrix Analysis | Nested lists (2D matrix), row-wise & column-wise statistics |
| [Case_Study_10](./Case_Study_10) | **49** | Tuple-Based Product Catalogue Audit | Tuples, tuple concatenation/membership, tuple unpacking, audit rules |

---

## Python Syllabus Concepts Used
All 10 programs strictly adhere to the assigned syllabus:
- Computational thinking, algorithms, flowcharts, and pseudocode
- Variables, data types (`int`, `float`, `str`, `bool`), and operators
- Conditional statements (`if`, `elif`, `else`)
- Loops (`for`, `while`, nested loops)
- Strings and basic string operations
- Pattern generation
- Lists and nested lists (2D matrices)
- Tuples, tuple operations, and tuple unpacking

*Strictly avoided:* OOP/classes, external libraries (NumPy, Pandas, etc.), dictionaries, sets, lambda functions, recursion, `try`/`except`, and file handling.

---

## Software Requirements
- **Language:** Python 3.8 or higher (verified on **Python 3.9.6** on macOS)
- **External Packages:** None (100% pure built-in Python)
- **Editor / IDE:** Visual Studio Code, Antigravity, IDLE, or macOS Terminal

---

## How to Run the Python Programs
1. Open **Terminal** on macOS (or VS Code integrated terminal).
2. Navigate to the repository directory:
   ```bash
   cd Python-Activity-Based-Learning
   ```
3. Run any case study program using `python3`:
   ```bash
   python3 Case_Study_01/Program.py
   ```
   Replace `Case_Study_01` with `Case_Study_02` through `Case_Study_10` to execute the others.

---

## Repository Folder Structure
```text
Python-Activity-Based-Learning/
│
├── README.md
├── requirements.txt
│
├── Case_Study_01/ ... Case_Study_10/
│   ├── Problem_Statement.md
│   ├── Algorithm.md
│   ├── Flowchart.md
│   ├── Pseudocode.md
│   ├── Program.py
│   ├── Test_Cases.md
│   ├── Sample_Output.txt
│   └── Conclusion.md
│
├── Documentation/
│   ├── Overall_Report.md
│   ├── Python_Activity_Based_Learning_Report.pdf
│   └── Submission_Checklist.md
│
└── Screenshots/
    └── Screenshot_Instructions.md
```

---

## Test Information
- Every `Program.py` was syntax-checked (`python3 -m py_compile`) and executed on **Python 3.9.6**.
- Each case study has **3 verified test cases** (Normal valid input, Boundary condition, Invalid/Special condition) — **30/30 test cases passed**.
- Actual terminal output for each case study is saved in its `Sample_Output.txt`.

---

## Conclusion
This project demonstrates a complete, beginner-friendly foundation in Python programming by solving 10 diverse real-world problems with complete design documentation, strict syllabus compliance, and verified execution outputs.
