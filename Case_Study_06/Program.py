# Case Study 06 (PDF #29): Password Policy Validation Engine
# Syllabus Concepts: Strings, Loops, Conditionals, Boolean Flags, Lists, Tuples

print("=" * 68)
print("                PASSWORD POLICY VALIDATION ENGINE")
print("=" * 68)
print("Policy Rules:")
print("  1. Minimum length: 8 characters (no spaces allowed)")
print("  2. At least 1 uppercase letter (A-Z)")
print("  3. At least 1 lowercase letter (a-z)")
print("  4. At least 1 digit (0-9)")
print("  5. At least 1 special character (!@#$%^&*()-_=+[]{}|;:,.<>?/)")
print("  6. No 3 or more consecutive identical characters (e.g., aaa, 111)")
print("  7. No prohibited weak words (password, admin, 1234, qwerty, welcome)")
print("-" * 68)

SPECIAL_CHARS = "!@#$%^&*()-_=+[]{}|;:,.<>?/"
PROHIBITED_WORDS = ("password", "admin", "1234", "qwerty", "welcome")

# Step 1: Validate number of passwords to evaluate (1 to 10)
while True:
    raw_count = input("Enter number of sample passwords to evaluate (1 to 10): ").strip()
    if raw_count.isdigit():
        pwd_count = int(raw_count)
        if 1 <= pwd_count <= 10:
            break
    print("Invalid input! Please enter a whole number between 1 and 10.")

results = []

# Step 2: Evaluate each password against all policy rules
for idx in range(1, pwd_count + 1):
    pwd = input(f"\nEnter password #{idx}: ")
    failures = []

    # Rule 1a: Minimum length
    if len(pwd) < 8:
        failures.append(f"Length is {len(pwd)}; minimum required is 8 characters.")

    # Rule 1b: No spaces
    has_space = False
    for ch in pwd:
        if ch == " ":
            has_space = True
            break
    if has_space:
        failures.append("Contains whitespace character(s), which are not allowed.")

    # Rules 2, 3, 4, 5: Character-category checks
    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    for ch in pwd:
        if ch.isupper():
            has_upper = True
        elif ch.islower():
            has_lower = True
        elif ch.isdigit():
            has_digit = True
        elif ch in SPECIAL_CHARS:
            has_special = True

    if not has_upper:
        failures.append("Missing an uppercase letter (A-Z).")
    if not has_lower:
        failures.append("Missing a lowercase letter (a-z).")
    if not has_digit:
        failures.append("Missing a numeric digit (0-9).")
    if not has_special:
        failures.append("Missing a special character.")

    # Rule 6: No 3 consecutive identical characters
    has_triple_repeat = False
    for i in range(len(pwd) - 2):
        if pwd[i] == pwd[i + 1] and pwd[i + 1] == pwd[i + 2]:
            has_triple_repeat = True
            break
    if has_triple_repeat:
        failures.append("Contains 3 or more consecutive identical characters.")

    # Rule 7: Prohibited substrings (case-insensitive)
    lower_pwd = pwd.lower()
    matched_words = []
    for bad_word in PROHIBITED_WORDS:
        if bad_word in lower_pwd:
            matched_words.append(bad_word)
    if len(matched_words) > 0:
        failures.append("Contains prohibited substring(s): " + ", ".join(matched_words))

    is_valid = (len(failures) == 0)
    results.append((idx, pwd, is_valid, failures))

# Step 3: Print validation report
print("\n" + "=" * 68)
print("                    PASSWORD VALIDATION REPORT")
print("=" * 68)

passed_count = 0
for idx, pwd, is_valid, failures in results:
    if is_valid:
        passed_count = passed_count + 1
        print(f"Password #{idx} ('{pwd}'): STRONG / VALID")
    else:
        print(f"Password #{idx} ('{pwd}'): WEAK / INVALID ({len(failures)} issue(s))")
        for reason in failures:
            print("   -", reason)

print("-" * 68)
print(f"Summary: {passed_count} passed, {pwd_count - passed_count} failed out of {pwd_count} password(s).")
print("=" * 68)
