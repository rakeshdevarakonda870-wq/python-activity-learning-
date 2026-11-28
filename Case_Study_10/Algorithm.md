# Algorithm — Case Study 10: Tuple-Based Product Catalogue Audit (PDF #49)

1. **Start** the program.
2. Set `REORDER_THRESHOLD = 10` and read/validate `num_products` (`1` to `15`).
3. Initialize an empty list `catalogue`.
4. Loop `i` from `1` to `num_products`:
   - Read `pid` and `pname`.
   - Read and validate numeric format for `unit_price` (allowing negative numbers so the audit logic can flag them).
   - Read and validate integer format for `stock_qty` (allowing negative integers so the audit logic can flag them).
   - Pack `(pid, pname, unit_price, stock_qty)` into a tuple and append it to `catalogue`.
5. Initialize an empty tuple `seen_ids = ()`, empty lists `valid_records`, `invalid_records`, `replenish_items`, and `total_inventory_value = 0.0`.
6. For each `record` in `catalogue`:
   - Unpack `pid, pname, unit_price, stock_qty = record`.
   - Initialize `issues = []`.
   - Check empty `pid` or `pid in seen_ids`; if valid and unique, concatenate `seen_ids = seen_ids + (pid,)`.
   - Check empty `pname`, `unit_price <= 0`, and `stock_qty < 0`, appending descriptions to `issues`.
   - If `len(issues) > 0`, append `(pid, pname, unit_price, stock_qty, "; ".join(issues))` to `invalid_records`.
   - Else compute `item_value = unit_price * stock_qty`, add to `total_inventory_value`, set `needs_reorder = (stock_qty < 10)`, append to `valid_records`, and if `needs_reorder`, append `(pid, pname, stock_qty)` to `replenish_items`.
7. Unpack and print `[1] Valid Inventory Records` and `total_inventory_value`, `[2] Invalid Records Detected`, and `[3] Items Requiring Replenishment`.
8. **Stop** the program.
