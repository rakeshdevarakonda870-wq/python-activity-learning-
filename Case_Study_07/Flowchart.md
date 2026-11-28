# Flowchart — Case Study 07: Text Compression Using Character Runs (PDF #35)

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Input string text"/]
    B --> C{"len(text) > 0?"}
    C -- No --> B
    C -- Yes --> D["encoded = '', run_count = 1, runs_detected = 0, i = 1"]
    D --> E{"i < len(text)?"}
    E -- Yes --> F{"text[i] == text[i - 1]?"}
    F -- Yes --> G["run_count = run_count + 1"]
    F -- No --> H["encoded += text[i - 1] + str(run_count); runs_detected += 1; run_count = 1"]
    G --> I["i = i + 1"]
    H --> I
    I --> E
    E -- No --> J["Append last character run; runs_detected += 1"]
    J --> K["Compute orig_len, enc_len, diff, pct_change"]
    K --> L{"enc_len < orig_len?"}
    L -- Yes --> M[/"Print BENEFICIAL compression"/]
    L -- No --> N{"enc_len == orig_len?"}
    N -- Yes --> O[/"Print NEUTRAL compression"/]
    N -- No --> P[/"Print NOT BENEFICIAL (Expanded)"/]
    M --> Q(["End"])
    O --> Q
    P --> Q
```
