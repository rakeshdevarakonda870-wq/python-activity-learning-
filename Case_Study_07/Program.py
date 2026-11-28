# Case Study 07 (PDF #35): Text Compression Using Character Runs
# Syllabus Concepts: Strings, Loops, Conditionals, Variables, Operators

print("=" * 65)
print("         TEXT COMPRESSION USING CHARACTER RUNS (RLE)")
print("=" * 65)

# Step 1: Read and validate non-empty input string
while True:
    text = input("Enter the string to compress (non-empty): ")
    if len(text) > 0:
        break
    print("Invalid input! String cannot be empty.")

# Step 2: Encode string using consecutive character run counting
encoded = ""
run_count = 1
runs_detected = 0

for i in range(1, len(text)):
    if text[i] == text[i - 1]:
        run_count = run_count + 1
    else:
        encoded = encoded + text[i - 1] + str(run_count)
        runs_detected = runs_detected + 1
        run_count = 1

# Append the final character run
encoded = encoded + text[len(text) - 1] + str(run_count)
runs_detected = runs_detected + 1

# Step 3: Compare original and encoded lengths
orig_len = len(text)
enc_len = len(encoded)
diff = orig_len - enc_len
pct_change = (diff / orig_len) * 100.0

print("\n" + "-" * 65)
print("Original String       :", text)
print("Encoded String (RLE)  :", encoded)
print("Total Character Runs  :", runs_detected)
print("Original Length       :", orig_len, "character(s)")
print("Encoded Length        :", enc_len, "character(s)")

if enc_len < orig_len:
    print(f"Compression Result    : BENEFICIAL (Saved {diff} char(s), {pct_change:.2f}% smaller)")
elif enc_len == orig_len:
    print("Compression Result    : NEUTRAL (Encoded length equals original length)")
else:
    expansion = enc_len - orig_len
    print(f"Compression Result    : NOT BENEFICIAL (Expanded by {expansion} char(s))")
    print("Recommendation        : Retain the original string.")

print("=" * 65)
