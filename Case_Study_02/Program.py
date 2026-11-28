# Case Study 02 (PDF #6): Railway Fare and Reservation Calculator
# Syllabus Concepts: Conditionals, Loops, Variables, Operators, Lists, Tuples, Tuple Unpacking

print("=" * 65)
print("          RAILWAY FARE AND RESERVATION CALCULATOR")
print("=" * 65)

# Step 1: Validate number of passengers (1 to 10)
while True:
    raw_count = input("Enter number of passengers (1 to 10): ").strip()
    if raw_count.isdigit():
        num_passengers = int(raw_count)
        if 1 <= num_passengers <= 10:
            break
    print("Invalid input! Enter a whole number from 1 to 10.")

# Step 2: Validate journey distance (> 0 km)
while True:
    raw_dist = input("Enter journey distance in km (> 0): ").strip()
    valid_dist = False
    if len(raw_dist) > 0 and raw_dist.count(".") <= 1:
        if raw_dist.replace(".", "", 1).isdigit():
            valid_dist = True
    if valid_dist:
        distance = float(raw_dist)
        if distance > 0:
            break
    print("Invalid distance! Please enter a positive number.")

# Step 3: Validate travel class selection
print("\nSelect Travel Class:")
print("  1. Sleeper (SL)       - 1.0x base fare | Res. Fee: Rs. 20 | Cancel Penalty: Rs. 60")
print("  2. AC 3-Tier (3A)     - 2.2x base fare | Res. Fee: Rs. 40 | Cancel Penalty: Rs. 120")
print("  3. AC 2-Tier (2A)     - 3.0x base fare | Res. Fee: Rs. 50 | Cancel Penalty: Rs. 150")

while True:
    class_choice = input("Enter class choice (1, 2, or 3): ").strip()
    if class_choice == "1":
        travel_class = "Sleeper (SL)"
        multiplier = 1.0
        res_fee_rate = 20.0
        cancel_penalty_rate = 60.0
        break
    elif class_choice == "2":
        travel_class = "AC 3-Tier (3A)"
        multiplier = 2.2
        res_fee_rate = 40.0
        cancel_penalty_rate = 120.0
        break
    elif class_choice == "3":
        travel_class = "AC 2-Tier (2A)"
        multiplier = 3.0
        res_fee_rate = 50.0
        cancel_penalty_rate = 150.0
        break
    else:
        print("Invalid choice! Please enter 1, 2, or 3.")

# Step 4: Calculate base distance fare using progressive distance slabs
# 0 - 100 km   : Rs. 1.20 / km
# 101 - 300 km : Rs. 1.00 / km
# > 300 km     : Rs. 0.80 / km
if distance <= 100:
    slab_fare = distance * 1.20
elif distance <= 300:
    slab_fare = (100 * 1.20) + ((distance - 100) * 1.00)
else:
    slab_fare = (100 * 1.20) + (200 * 1.00) + ((distance - 300) * 0.80)

full_class_fare = slab_fare * multiplier

# List to hold passenger ticket tuples
passenger_tickets = []

# Step 5: Collect passenger details and compute individual fares & cancellations
for idx in range(1, num_passengers + 1):
    print("\n--- Passenger", idx, "Details ---")
    while True:
        name = input("Enter passenger name: ").strip()
        if len(name) > 0:
            break
        print("Name cannot be empty.")

    while True:
        raw_age = input("Enter age (1 to 120): ").strip()
        if raw_age.isdigit():
            age = int(raw_age)
            if 1 <= age <= 120:
                break
        print("Invalid age! Enter a whole number between 1 and 120.")

    while True:
        cancel_ans = input("Is this ticket cancelled? (Y/N): ").strip().upper()
        if cancel_ans == "Y" or cancel_ans == "N":
            break
        print("Invalid choice! Enter Y or N.")

    # Age-based concession rules
    if age < 5:
        concession_pct = 100
        concession_label = "Child Free (100%)"
        passenger_fare = 0.0
        res_fee = 0.0
    elif age <= 12:
        concession_pct = 50
        concession_label = "Child (50%)"
        passenger_fare = full_class_fare * 0.50
        res_fee = res_fee_rate
    elif age >= 60:
        concession_pct = 40
        concession_label = "Senior (40%)"
        passenger_fare = full_class_fare * 0.60
        res_fee = res_fee_rate
    else:
        concession_pct = 0
        concession_label = "Adult (0%)"
        passenger_fare = full_class_fare
        res_fee = res_fee_rate

    total_paid = passenger_fare + res_fee

    if cancel_ans == "Y":
        status = "Cancelled"
        if total_paid == 0.0:
            penalty = 0.0
        elif total_paid < cancel_penalty_rate:
            penalty = total_paid
        else:
            penalty = cancel_penalty_rate
        refund = total_paid - penalty
    else:
        status = "Confirmed"
        penalty = 0.0
        refund = 0.0

    # Store all details in a tuple
    ticket = (name, age, concession_label, passenger_fare, res_fee, total_paid, status, penalty, refund)
    passenger_tickets.append(ticket)

# Step 6: Print itemized booking and cancellation summary
print("\n" + "=" * 92)
print("                              RAILWAY RESERVATION SUMMARY")
print("=" * 92)
print(f"Distance: {distance:.2f} km | Travel Class: {travel_class} | Base Class Fare: Rs. {full_class_fare:.2f}")
print("-" * 92)
print(f"{'Name':<14}{'Age':>4}  {'Concession':<18}{'Fare(Rs)':>10}{'ResFee':>8}{'Paid(Rs)':>10}  {'Status':<10}{'Penalty':>8}{'Refund':>8}")
print("-" * 92)

grand_paid = 0.0
grand_penalty = 0.0
grand_refund = 0.0
net_revenue = 0.0

for ticket in passenger_tickets:
    name, age, concession_label, p_fare, r_fee, total_paid, status, penalty, refund = ticket
    print(f"{name:<14}{age:>4}  {concession_label:<18}{p_fare:>10.2f}{r_fee:>8.2f}{total_paid:>10.2f}  {status:<10}{penalty:>8.2f}{refund:>8.2f}")
    grand_paid = grand_paid + total_paid
    grand_penalty = grand_penalty + penalty
    grand_refund = grand_refund + refund
    net_revenue = net_revenue + (total_paid - refund)

print("-" * 92)
print(f"Total Amount Paid          : Rs. {grand_paid:.2f}")
print(f"Total Cancellation Penalty : Rs. {grand_penalty:.2f}")
print(f"Total Refund Issued        : Rs. {grand_refund:.2f}")
print(f"Net Payable / Retained Fare: Rs. {net_revenue:.2f}")
print("=" * 92)
