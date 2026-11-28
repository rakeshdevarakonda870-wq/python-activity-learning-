# Flowchart — Case Study 08: Nested Loop Calendar Generator (PDF #37)

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Input month_label, start_day (1-7), total_days (28-31)"/]
    B --> C{"All inputs valid?"}
    C -- No --> B
    C -- Yes --> D["Print month header and WEEKDAYS header"]
    D --> E["current_date = 1, weeks_count = 0, weekend_days = 0"]
    E --> F{"current_date <= total_days?"}
    F -- Yes --> G["weeks_count += 1; col = 1"]
    G --> H{"col <= 7?"}
    H -- Yes --> I{"First week & col <= start_day - 1?"}
    I -- Yes --> J["Print blank cell"]
    I -- No --> K{"current_date <= total_days?"}
    K -- Yes --> L["Print current_date; update weekend_days if Sat/Sun; current_date += 1"]
    K -- No --> J
    J --> M["col += 1"]
    L --> M
    M --> H
    H -- No --> N["Print newline"]
    N --> F
    F -- No --> O[/"Print summary (Start day, Total days, Weeks, Weekends)"/]
    O --> P(["End"])
```
