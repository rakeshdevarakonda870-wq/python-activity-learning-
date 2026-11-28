# Algorithm — Case Study 06: Password Policy Validation Engine (PDF #29)

1. **Start** the program.
2. Define `SPECIAL_CHARS` string and `PROHIBITED_WORDS` tuple.
3. Read and validate `pwd_count` (integer between `1` and `10`).
4. Initialize an empty list `results`.
5. Loop `idx` from `1` to `pwd_count`:
   - Read password string `pwd` and initialize an empty list `failures`.
   - Check `len(pwd) < 8`; if true, append length failure message to `failures`.
   - Scan characters of `pwd` to check for spaces; if found, append whitespace failure message.
   - Scan characters of `pwd` using boolean flags `has_upper`, `has_lower`, `has_digit`, `has_special`. Append a specific failure message for each missing category.
   - Loop `i` from `0` to `len(pwd) - 3`; if `pwd[i] == pwd[i+1] == pwd[i+2]`, flag triple repetition and append failure message.
   - Convert `pwd` to lowercase (`pwd.lower()`) and check each word in `PROHIBITED_WORDS`; if any are found, append matched words to `failures`.
   - Set `is_valid = (len(failures) == 0)` and append `(idx, pwd, is_valid, failures)` to `results`.
6. Traverse `results`, unpack each tuple, print `STRONG / VALID` or `WEAK / INVALID` with all failure explanations, and count passed passwords.
7. Print the final pass/fail summary.
8. **Stop** the program.
