# Case Study 10 (PDF #49): Tuple-Based Product Catalogue Audit
# Syllabus Concepts: Tuples, Tuple Operations, Tuple Unpacking, Lists, Conditionals, Loops

print("=" * 78)
print("                 TUPLE-BASED PRODUCT CATALOGUE AUDIT")
print("=" * 78)

REORDER_THRESHOLD = 10

# Step 1: Validate number of product records (1 to 15)
while True:
    raw_count = input("Enter number of product records to audit (1 to 15): ").strip()
    if raw_count.isdigit():
        num_products = int(raw_count)
        if 1 <= num_products <= 15:
            break
    print("Invalid input! Enter a whole number from 1 to 15.")

# List of immutable product tuples: (product_id, name, unit_price, stock_qty)
catalogue = []

# Step 2: Read product records (negative/zero values are stored so audit flags them)
for i in range(1, num_products + 1):
    print(f"\n--- Product Record {i} ---")
    pid = input("Enter Product ID (e.g., P101): ").strip()
    pname = input("Enter Product Name: ").strip()

    # Validate numeric format (allows negative values to test invalid-record audit)
    while True:
        raw_price = input("Enter Unit Price (Rs.): ").strip()
        check_p = raw_price
        if check_p.startswith("-"):
            check_p = check_p[1:]
        if len(check_p) > 0 and check_p.count(".") <= 1 and check_p.replace(".", "", 1).isdigit():
            unit_price = float(raw_price)
            break
        print("Invalid numeric format! Enter a valid number for price.")

    while True:
        raw_stock = input("Enter Stock Quantity (integer): ").strip()
        check_s = raw_stock
        if check_s.startswith("-"):
            check_s = check_s[1:]
        if len(check_s) > 0 and check_s.isdigit():
            stock_qty = int(raw_stock)
            break
        print("Invalid integer format! Enter a whole number for stock.")

    # Create immutable tuple and add to catalogue list
    product_tuple = (pid, pname, unit_price, stock_qty)
    catalogue.append(product_tuple)

# Step 3: Audit records using tuple unpacking and tuple operations
seen_ids = ()
valid_records = []
invalid_records = []
replenish_items = []
total_inventory_value = 0.0

for record in catalogue:
    # Tuple unpacking
    pid, pname, unit_price, stock_qty = record
    issues = []

    if len(pid) == 0:
        issues.append("Empty Product ID")
    elif pid in seen_ids:
        issues.append("Duplicate Product ID")
    else:
        # Tuple concatenation operation
        seen_ids = seen_ids + (pid,)

    if len(pname) == 0:
        issues.append("Empty Product Name")
    if unit_price <= 0:
        issues.append("Non-positive price")
    if stock_qty < 0:
        issues.append("Negative stock quantity")

    if len(issues) > 0:
        invalid_records.append((pid, pname, unit_price, stock_qty, "; ".join(issues)))
    else:
        item_value = unit_price * stock_qty
        total_inventory_value = total_inventory_value + item_value
        needs_reorder = (stock_qty < REORDER_THRESHOLD)
        valid_records.append((pid, pname, unit_price, stock_qty, item_value, needs_reorder))
        if needs_reorder:
            replenish_items.append((pid, pname, stock_qty))

# Step 4: Print formatted audit report
print("\n" + "=" * 78)
print("                          CATALOGUE AUDIT REPORT")
print("=" * 78)

print("\n[1] Valid Inventory Records:")
if len(valid_records) == 0:
    print("  No valid product records found.")
else:
    print(f"  {'ID':<8}{'Product Name':<18}{'Price(Rs)':>12}{'Stock':>8}{'Value(Rs)':>14}  {'Status':<14}")
    print("  " + "-" * 74)
    for pid, pname, price, stock, value, reorder in valid_records:
        status = "REORDER" if reorder else "OK"
        print(f"  {pid:<8}{pname:<18}{price:>12.2f}{stock:>8}{value:>14.2f}  {status:<14}")

print(f"\n  Total Valid Records       : {len(valid_records)}")
print(f"  Total Inventory Valuation : Rs. {total_inventory_value:.2f}")

print("\n[2] Invalid Records Detected:")
if len(invalid_records) == 0:
    print("  None. All records passed validation.")
else:
    for pid, pname, price, stock, reason in invalid_records:
        display_id = pid if len(pid) > 0 else "<EMPTY>"
        display_name = pname if len(pname) > 0 else "<EMPTY>"
        print(f"  - ID: {display_id} | Name: {display_name} | Price: {price:.2f} | Stock: {stock} -> {reason}")

print(f"\n[3] Items Requiring Replenishment (Stock < {REORDER_THRESHOLD}):")
if len(replenish_items) == 0:
    print("  None. All valid items are adequately stocked.")
else:
    for pid, pname, stock in replenish_items:
        shortfall = REORDER_THRESHOLD - stock
        print(f"  - {pid} ({pname}): Current stock = {stock} (Need at least {shortfall} more unit(s))")

print("=" * 78)
