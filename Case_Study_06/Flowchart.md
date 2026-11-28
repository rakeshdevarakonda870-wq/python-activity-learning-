# Flowchart — Case Study 06: Password Policy Validation Engine (PDF #29)

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Input pwd_count (1 to 10)"/]
    B --> C{"Valid pwd_count?"}
    C -- No --> B
    C -- Yes --> D["Initialize results = [], idx = 1"]
    D --> E{"idx <= pwd_count?"}
    E -- Yes --> F[/"Read password pwd"/]
    F --> G["Initialize failures = []"]
    G --> H["Check length >= 8 and no spaces"]
    H --> I["Loop characters for upper, lower, digit, special flags"]
    I --> J["Check 3 consecutive identical characters"]
    J --> K["Check prohibited substrings (case-insensitive)"]
    K --> L["Append (idx, pwd, len(failures)==0, failures) to results; idx += 1"]
    L --> E
    E -- No --> M["Unpack results and print pass/fail report with reasons"]
    M --> N(["End"])
```
