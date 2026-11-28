# Flowchart — Case Study 10: Tuple-Based Product Catalogue Audit (PDF #49)

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Input num_products (1 to 15)"/]
    B --> C{"Valid count?"}
    C -- No --> B
    C -- Yes --> D["Read product records & store as tuples in catalogue"]
    D --> E["Initialize seen_ids = (), valid_records = [], invalid_records = [], replenish_items = []"]
    E --> F["For each tuple in catalogue: unpack pid, pname, price, stock"]
    F --> G{"Empty/Duplicate ID, empty name, price <= 0, or stock < 0?"}
    G -- Yes --> H["Append tuple + issue summary to invalid_records"]
    G -- No --> I["Concatenate pid to seen_ids; compute value = price * stock"]
    I --> J["Add value to total_inventory_value; append to valid_records"]
    J --> K{"stock < 10?"}
    K -- Yes --> L["Append to replenish_items"]
    K -- No --> M{"More records?"}
    H --> M
    L --> M
    M -- Yes --> F
    M -- No --> N[/"Print Valid Records, Invalid Records, & Replenishment List"/]
    N --> O(["End"])
```
