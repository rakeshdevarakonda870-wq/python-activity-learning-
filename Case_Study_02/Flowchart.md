# Flowchart — Case Study 02: Railway Fare and Reservation Calculator (PDF #6)

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Input num_passengers, distance, class_choice"/]
    B --> C{"All inputs valid?"}
    C -- No --> B
    C -- Yes --> D["Compute slab_fare and full_class_fare"]
    D --> E["Initialize passenger_tickets = [], idx = 1"]
    E --> F{"idx <= num_passengers?"}
    F -- Yes --> G[/"Input name, age, cancel_ans (Y/N)"/]
    G --> H{"Age category?"}
    H -- "age < 5" --> I["Fare = 0, ResFee = 0"]
    H -- "5 <= age <= 12" --> J["Fare = 50% of class fare + ResFee"]
    H -- "age >= 60" --> K["Fare = 60% of class fare + ResFee"]
    H -- "13 <= age <= 59" --> L["Fare = 100% of class fare + ResFee"]
    I --> M{"cancel_ans == 'Y'?"}
    J --> M
    K --> M
    L --> M
    M -- Yes --> N["Compute capped penalty and refund"]
    M -- No --> O["Status = Confirmed, penalty = 0, refund = 0"]
    N --> P["Append ticket tuple to passenger_tickets; idx += 1"]
    O --> P
    P --> F
    F -- No --> Q["Unpack tuples and print itemized table & totals"]
    Q --> R(["End"])
```
