# Flowchart — Case Study 03: Attendance Recovery Computation (PDF #12)

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Input total_classes, attended_classes, target_pct"/]
    B --> C{"Inputs valid?"}
    C -- No --> B
    C -- Yes --> D["current_pct = (attended_classes / total_classes) * 100"]
    D --> E{"current_pct >= target_pct?"}
    E -- Yes --> F["While next missed class stays >= target_pct: missable += 1"]
    F --> G[/"Print ELIGIBLE and missable buffer"/]
    G --> Z(["End"])
    E -- No --> H[/"Print NOT ELIGIBLE and shortfall"/]
    H --> I["Select next scenario (100%, 90%, 80%)"]
    I --> J{"scenario_pct <= target_pct?"}
    J -- Yes --> K[/"Print Mathematically Impossible"/]
    J -- No --> L["Simulate class-by-class while pct < target_pct"]
    L --> M[/"Print extra_classes needed and projected %"/]
    K --> N{"More scenarios?"}
    M --> N
    N -- Yes --> I
    N -- No --> Z
```
