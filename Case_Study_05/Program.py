# Case Study 05 (PDF #27): Advanced Numeric Pattern Generator
# Syllabus Concepts: Pattern Generation, Nested Loops, Conditionals, Input Validation, Strings

print("=" * 60)
print("             ADVANCED NUMERIC PATTERN GENERATOR")
print("=" * 60)

# Step 1: Select pattern type
print("Available Patterns:")
print("  1. Hollow Numeric Diamond")
print("  2. Symmetric Palindromic Numeric Diamond")

while True:
    pattern_choice = input("Choose pattern (1 or 2): ").strip()
    if pattern_choice == "1" or pattern_choice == "2":
        break
    print("Invalid choice! Please enter 1 or 2.")

# Step 2: Validate dimension n (2 to 9 so single-digit columns stay aligned)
while True:
    raw_n = input("Enter half-height dimension n (2 to 9): ").strip()
    if raw_n.isdigit():
        n = int(raw_n)
        if 2 <= n <= 9:
            break
    print("Invalid dimension! Please enter an integer between 2 and 9.")

print("\nGenerated Pattern (n =", n, "):\n")
rows_printed = 0

if pattern_choice == "1":
    # Hollow Numeric Diamond:
    # Upper half (1 to n)
    for row in range(1, n + 1):
        # Leading spaces
        for space in range(n - row):
            print("  ", end="")
        # Numbers and inner spaces
        width = (2 * row) - 1
        for col in range(1, width + 1):
            if col == 1 or col == width:
                print(row, end=" ")
            else:
                print(" ", end=" ")
        print()
        rows_printed = rows_printed + 1

    # Lower half (n - 1 down to 1)
    for row in range(n - 1, 0, -1):
        for space in range(n - row):
            print("  ", end="")
        width = (2 * row) - 1
        for col in range(1, width + 1):
            if col == 1 or col == width:
                print(row, end=" ")
            else:
                print(" ", end=" ")
        print()
        rows_printed = rows_printed + 1

else:
    # Symmetric Palindromic Numeric Diamond:
    # Upper half (1 to n)
    for row in range(1, n + 1):
        for space in range(n - row):
            print("  ", end="")
        # Ascending numbers: 1 to row
        for num in range(1, row + 1):
            print(num, end=" ")
        # Descending numbers: row - 1 down to 1
        for num in range(row - 1, 0, -1):
            print(num, end=" ")
        print()
        rows_printed = rows_printed + 1

    # Lower half (n - 1 down to 1)
    for row in range(n - 1, 0, -1):
        for space in range(n - row):
            print("  ", end="")
        for num in range(1, row + 1):
            print(num, end=" ")
        for num in range(row - 1, 0, -1):
            print(num, end=" ")
        print()
        rows_printed = rows_printed + 1

print("\nTotal rows printed:", rows_printed)
print("=" * 60)
