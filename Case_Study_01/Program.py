# Case Study 01 (PDF #2): Progressive Electricity Billing
# Syllabus Concepts: Variables, Data Types, Operators, Conditionals, Loops, Lists, Tuples

print("=" * 60)
print("       PROGRESSIVE ELECTRICITY BILLING SYSTEM")
print("=" * 60)

# Step 1: Get and validate number of months (1 to 12)
months_count = 0
while True:
    raw_months = input("Enter number of months to analyze (1 to 12): ").strip()
    if raw_months.isdigit():
        months_count = int(raw_months)
        if 1 <= months_count <= 12:
            break
    print("Invalid input! Please enter a whole number between 1 and 12.")

# List to store monthly billing tuples: (month_no, units, energy_charge, surcharge, rebate, total_bill)
monthly_records = []
fixed_charge = 50.00

# Step 2: Process each month's units and compute progressive slab charges
for month in range(1, months_count + 1):
    print("\n--- Month", month, "---")
    while True:
        raw_units = input("Enter electricity units consumed (>= 0): ").strip()
        # Validate non-negative number (integer or decimal) without try/except
        valid_num = False
        if len(raw_units) > 0 and raw_units.count(".") <= 1:
            cleaned = raw_units.replace(".", "", 1)
            if cleaned.isdigit():
                valid_num = True
        if valid_num:
            units = float(raw_units)
            if units >= 0:
                break
        print("Invalid units! Please enter a non-negative numeric value.")

    # Progressive slab calculation:
    # 0 - 100 units     : Rs. 2.00 / unit
    # 101 - 200 units   : Rs. 3.50 / unit
    # 201 - 300 units   : Rs. 5.00 / unit
    # Above 300 units   : Rs. 6.50 / unit
    if units <= 100:
        energy_charge = units * 2.00
    elif units <= 200:
        energy_charge = (100 * 2.00) + ((units - 100) * 3.50)
    elif units <= 300:
        energy_charge = (100 * 2.00) + (100 * 3.50) + ((units - 200) * 5.00)
    else:
        energy_charge = (100 * 2.00) + (100 * 3.50) + (100 * 5.00) + ((units - 300) * 6.50)

    # Surcharge: 5% of energy charge if units > 300
    if units > 300:
        surcharge = energy_charge * 0.05
    else:
        surcharge = 0.00

    # Low-usage rebate: Rs. 25.00 if units <= 50
    if units <= 50:
        rebate = 25.00
    else:
        rebate = 0.00

    total_bill = energy_charge + fixed_charge + surcharge - rebate
    if total_bill < 0:
        total_bill = 0.00

    # Store record as a tuple inside the list
    record = (month, units, energy_charge, surcharge, rebate, total_bill)
    monthly_records.append(record)

# Step 3: Display itemized monthly summary
print("\n" + "=" * 78)
print("                         MONTHLY ELECTRICITY BILL SUMMARY")
print("=" * 78)
print(f"{'Month':<7}{'Units':>10}{'Energy(Rs)':>14}{'Fixed(Rs)':>12}{'Surcharge':>12}{'Rebate':>10}{'Total(Rs)':>13}")
print("-" * 78)

total_all_bills = 0.0
highest_bill = -1.0
highest_month = 0

for record in monthly_records:
    month_no, units, energy_charge, surcharge, rebate, total_bill = record
    print(f"{month_no:<7}{units:>10.2f}{energy_charge:>14.2f}{fixed_charge:>12.2f}{surcharge:>12.2f}{rebate:>10.2f}{total_bill:>13.2f}")
    total_all_bills = total_all_bills + total_bill
    if total_bill > highest_bill:
        highest_bill = total_bill
        highest_month = month_no

average_bill = total_all_bills / months_count

print("-" * 78)
print(f"Total Expenditure ({months_count} months): Rs. {total_all_bills:.2f}")
print(f"Average Monthly Bill          : Rs. {average_bill:.2f}")
print(f"Highest Bill Month            : Month {highest_month} (Rs. {highest_bill:.2f})")

# Step 4: Compare consecutive months and flag unusual increases (> 25% jump)
print("\n--- Month-over-Month Increase Analysis (Threshold: > 25%) ---")
unusual_found = False

if months_count == 1:
    print("Only 1 month entered; comparison across months is not applicable.")
else:
    for i in range(1, len(monthly_records)):
        prev_month, _, _, _, _, prev_bill = monthly_records[i - 1]
        curr_month, _, _, _, _, curr_bill = monthly_records[i]

        if prev_bill > 0:
            pct_change = ((curr_bill - prev_bill) / prev_bill) * 100
            if pct_change > 25.0:
                print(
                    f"[ALERT] Unusual increase from Month {prev_month} (Rs. {prev_bill:.2f}) "
                    f"to Month {curr_month} (Rs. {curr_bill:.2f}): +{pct_change:.2f}%"
                )
                unusual_found = True

    if not unusual_found:
        print("No unusual bill increases (> 25%) detected across the entered months.")

print("=" * 78)
