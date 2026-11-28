# Flowchart — Case Study 01: Progressive Electricity Billing (PDF #2)

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Input months_count (1 to 12)"/]
    B --> C{"Is months_count valid?"}
    C -- No --> B
    C -- Yes --> D["Initialize monthly_records = [], fixed_charge = 50.0, month = 1"]
    D --> E{"month <= months_count?"}
    E -- Yes --> F[/"Input units (>= 0)"/]
    F --> G{"Is units valid?"}
    G -- No --> F
    G -- Yes --> H["Compute progressive slab energy_charge"]
    H --> I{"units > 300?"}
    I -- Yes --> J["surcharge = energy_charge * 0.05"]
    I -- No --> K["surcharge = 0.0"]
    J --> L{"units <= 50?"}
    K --> L
    L -- Yes --> M["rebate = 25.0"]
    L -- No --> N["rebate = 0.0"]
    M --> O["total_bill = energy_charge + fixed_charge + surcharge - rebate"]
    N --> O
    O --> P["Append tuple to monthly_records; month = month + 1"]
    P --> E
    E -- No --> Q["Print summary table, total, average, and highest bill"]
    Q --> R{"months_count > 1?"}
    R -- No --> S[/"Print comparison not applicable"/]
    R -- Yes --> T["Loop consecutive months and compute pct_change"]
    T --> U{"pct_change > 25%?"}
    U -- Yes --> V[/"Print Unusual Increase Alert"/]
    U -- No --> W["Continue to next month pair"]
    V --> W
    W --> X{"More pairs?"}
    X -- Yes --> T
    X -- No --> Y(["End"])
    S --> Y
```
