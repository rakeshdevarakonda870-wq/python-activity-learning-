# Flowchart — Case Study 05: Advanced Numeric Pattern Generator (PDF #27)

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Input pattern_choice (1 or 2) and n (2 to 9)"/]
    B --> C{"Both inputs valid?"}
    C -- No --> B
    C -- Yes --> D["rows_printed = 0"]
    D --> E{"pattern_choice == '1'?"}
    E -- Yes --> F["Upper half loop: row = 1 to n"]
    F --> G["Print leading spaces and hollow edge digits"]
    G --> H["Lower half loop: row = n - 1 down to 1"]
    H --> I["Print leading spaces and hollow edge digits"]
    E -- No --> J["Upper half loop: row = 1 to n"]
    J --> K["Print spaces, ascending 1..row, descending row-1..1"]
    K --> L["Lower half loop: row = n - 1 down to 1"]
    L --> M["Print spaces, ascending 1..row, descending row-1..1"]
    I --> N[/"Print total rows_printed"/]
    M --> N
    N --> O(["End"])
```
