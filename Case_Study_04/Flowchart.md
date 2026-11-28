# Flowchart — Case Study 04: ATM Transaction Sequence Simulation (PDF #13)

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Input initial balance (>= 500)"/]
    B --> C{"Valid balance?"}
    C -- No --> B
    C -- Yes --> D["Initialize counters and transactions = []"]
    D --> E[/"Display ATM Menu and read choice"/]
    E --> F{"choice?"}
    F -- "1 (Deposit)" --> G[/"Read deposit amount"/]
    G --> H{"Valid and <= 50000?"}
    H -- Yes --> I["Credit balance; log SUCCESS"]
    H -- No --> J["Reject deposit; log REJECTED"]
    F -- "2 (Withdraw)" --> K[/"Read withdrawal amount"/]
    K --> L{"Multiple of 100, within limits & min balance?"}
    L -- Yes --> M["Deduct balance; update daily_withdrawn; log SUCCESS"]
    L -- No --> N["Reject withdrawal; log REJECTED"]
    F -- "3 (Balance)" --> O[/"Display balance & remaining daily limit"/]
    F -- "4 (Exit)" --> P["Unpack transactions and print summary"]
    F -- Other --> Q[/"Print Invalid Menu Option"/]
    I --> E
    J --> E
    M --> E
    N --> E
    O --> E
    Q --> E
    P --> R(["End"])
```
