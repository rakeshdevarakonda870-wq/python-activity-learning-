# Case Study 03 (PDF #12): Attendance Recovery Computation
# Syllabus Concepts: Variables, Data Types, Operators, Conditionals, While Loops, Lists, Tuples

print("=" * 65)
print("             ATTENDANCE RECOVERY COMPUTATION SYSTEM")
print("=" * 65)

# Step 1: Get and validate total classes conducted (> 0)
while True:
    raw_total = input("Enter total classes conducted so far (> 0): ").strip()
    if raw_total.isdigit():
        total_classes = int(raw_total)
        if total_classes > 0:
            break
    print("Invalid input! Enter a positive whole number.")

# Step 2: Get and validate classes attended (0 <= attended <= total_classes)
while True:
    raw_attended = input("Enter classes attended so far (0 to total): ").strip()
    if raw_attended.isdigit():
        attended_classes = int(raw_attended)
        if 0 <= attended_classes <= total_classes:
            break
    print("Invalid input! Attended classes must be between 0 and", total_classes)

# Step 3: Get and validate eligibility threshold percentage (1 to 100)
while True:
    raw_target = input("Enter required eligibility percentage (e.g., 75): ").strip()
    valid_target = False
    if len(raw_target) > 0 and raw_target.count(".") <= 1:
        if raw_target.replace(".", "", 1).isdigit():
            valid_target = True
    if valid_target:
        target_pct = float(raw_target)
        if 1.0 <= target_pct <= 100.0:
            break
    print("Invalid percentage! Enter a number between 1 and 100.")

# Step 4: Calculate current attendance percentage
current_pct = (attended_classes / total_classes) * 100.0

print("\n" + "-" * 65)
print(f"Total Classes Conducted : {total_classes}")
print(f"Classes Attended        : {attended_classes}")
print(f"Current Attendance      : {current_pct:.2f}%")
print(f"Eligibility Threshold   : {target_pct:.2f}%")
print("-" * 65)

# Step 5: Check if already eligible or compute recovery under scenarios
if current_pct >= target_pct:
    print("STATUS: ELIGIBLE! You already meet the attendance requirement.")
    # Calculate how many future consecutive classes can be safely missed
    missable = 0
    sim_total = total_classes
    while ((attended_classes / (sim_total + 1)) * 100.0) >= target_pct:
        sim_total = sim_total + 1
        missable = missable + 1
    print(f"Buffer available: You can miss up to {missable} consecutive upcoming class(es).")
else:
    shortfall = target_pct - current_pct
    print(f"STATUS: NOT ELIGIBLE (Shortfall of {shortfall:.2f}%).")
    print("\n--- Recovery Analysis Across Future Attendance Scenarios ---")

    # Define 3 future attendance scenarios as tuples: (label, attend_in_cycle, cycle_length, scenario_pct)
    scenarios = [
        ("100% Future Attendance (Every class)", 1, 1, 100.0),
        ("90% Future Attendance (9 of 10 classes)", 9, 10, 90.0),
        ("80% Future Attendance (4 of 5 classes)", 4, 5, 80.0),
    ]

    for label, attend_per_cycle, cycle_len, scenario_pct in scenarios:
        print(f"\nScenario: {label}")
        if scenario_pct < target_pct or (scenario_pct == target_pct and current_pct < target_pct):
            print("  -> Mathematically impossible to reach", f"{target_pct:.2f}% at {scenario_pct:.0f}% future attendance.")
        else:
            sim_attended = attended_classes
            sim_total = total_classes
            extra_classes = 0
            extra_attended = 0
            cycle_pos = 0

            # Simulate class by class until threshold is reached
            while ((sim_attended / sim_total) * 100.0) < target_pct:
                cycle_pos = (extra_classes % cycle_len) + 1
                sim_total = sim_total + 1
                extra_classes = extra_classes + 1
                if cycle_pos <= attend_per_cycle:
                    sim_attended = sim_attended + 1
                    extra_attended = extra_attended + 1

            final_pct = (sim_attended / sim_total) * 100.0
            print(f"  -> Future classes needed : {extra_classes} (attend {extra_attended} of them)")
            print(f"  -> Projected total       : {sim_attended}/{sim_total} ({final_pct:.2f}%)")

print("=" * 65)
