# Case Study 08 (PDF #37): Nested Loop Calendar Generator
# Syllabus Concepts: Nested Loops, Conditionals, Tuples, Strings, Input Validation

print("=" * 55)
print("            NESTED LOOP CALENDAR GENERATOR")
print("=" * 55)

WEEKDAYS = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
VALID_LENGTHS = (28, 29, 30, 31)

# Step 1: Validate month name/label
while True:
    month_label = input("Enter month & year label (e.g., October 2026): ").strip()
    if len(month_label) > 0:
        break
    print("Invalid input! Month label cannot be empty.")

# Step 2: Validate starting weekday (1 = Mon to 7 = Sun)
print("\nWeekday Codes: 1=Mon, 2=Tue, 3=Wed, 4=Thu, 5=Fri, 6=Sat, 7=Sun")
while True:
    raw_start = input("Enter starting weekday number (1 to 7): ").strip()
    if raw_start.isdigit():
        start_day = int(raw_start)
        if 1 <= start_day <= 7:
            break
    print("Invalid weekday! Enter a whole number from 1 to 7.")

# Step 3: Validate month length (28, 29, 30, or 31)
while True:
    raw_days = input("Enter number of days in the month (28, 29, 30, or 31): ").strip()
    if raw_days.isdigit():
        total_days = int(raw_days)
        if total_days in VALID_LENGTHS:
            break
    print("Invalid month length! Allowed values are 28, 29, 30, or 31.")

# Step 4: Print calendar header
print("\n" + "=" * 35)
print(f"{month_label:^35}")
print("=" * 35)

for day_name in WEEKDAYS:
    print(f"{day_name:>4} ", end="")
print()
print("-" * 35)

# Step 5: Generate calendar grid using nested loops
current_date = 1
weeks_count = 0
weekend_days = 0
leading_blanks = start_day - 1

while current_date <= total_days:
    weeks_count = weeks_count + 1
    for col in range(1, 8):
        if weeks_count == 1 and col <= leading_blanks:
            print("     ", end="")
        elif current_date <= total_days:
            print(f"{current_date:>4} ", end="")
            if col == 6 or col == 7:
                weekend_days = weekend_days + 1
            current_date = current_date + 1
        else:
            print("     ", end="")
    print()

print("-" * 35)
print(f"Starts on      : {WEEKDAYS[start_day - 1]}")
print(f"Total Days     : {total_days}")
print(f"Weeks Spanned  : {weeks_count}")
print(f"Weekend Days   : {weekend_days}")
print("=" * 35)
