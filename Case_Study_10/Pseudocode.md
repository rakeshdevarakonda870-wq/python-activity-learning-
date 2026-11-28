# Pseudocode — Case Study 10: Tuple-Based Product Catalogue Audit (PDF #49)

```text
BEGIN
    SET REORDER_THRESHOLD = 10
    READ AND VALIDATE num_products (1 to 15)
    SET catalogue = EMPTY LIST

    FOR i FROM 1 TO num_products DO
        READ pid, pname
        READ AND PARSE unit_price (numeric)
        READ AND PARSE stock_qty (integer)
        APPEND (pid, pname, unit_price, stock_qty) TO catalogue
    END FOR

    SET seen_ids = ()
    SET valid_records = EMPTY LIST
    SET invalid_records = EMPTY LIST
    SET replenish_items = EMPTY LIST
    SET total_inventory_value = 0.0

    FOR EACH record IN catalogue DO
        UNPACK record INTO pid, pname, unit_price, stock_qty
        SET issues = EMPTY LIST

        IF LENGTH(pid) == 0 THEN
            APPEND "Empty Product ID" TO issues
        ELSE IF pid IN seen_ids THEN
            APPEND "Duplicate Product ID" TO issues
        ELSE
            seen_ids = seen_ids + (pid,)
        END IF

        IF LENGTH(pname) == 0 THEN APPEND "Empty Product Name" TO issues END IF
        IF unit_price <= 0 THEN APPEND "Non-positive price" TO issues END IF
        IF stock_qty < 0 THEN APPEND "Negative stock quantity" TO issues END IF

        IF LENGTH(issues) > 0 THEN
            APPEND (pid, pname, unit_price, stock_qty, JOIN(issues, "; ")) TO invalid_records
        ELSE
            item_value = unit_price * stock_qty
            total_inventory_value = total_inventory_value + item_value
            needs_reorder = (stock_qty < REORDER_THRESHOLD)
            APPEND (pid, pname, unit_price, stock_qty, item_value, needs_reorder) TO valid_records
            IF needs_reorder THEN
                APPEND (pid, pname, stock_qty) TO replenish_items
            END IF
        END IF
    END FOR

    PRINT valid_records, total_inventory_value, invalid_records, replenish_items
END
```
