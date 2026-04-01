# Part 2 - Data Structures
# Restaurant Menu & Order Management System

import copy

# ============================================================
# PROVIDED DATA
# ============================================================

menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price":  40.0, "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price":  90.0, "available": True},
    "Rasgulla":       {"category": "Desserts",  "price":  80.0, "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}

inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock":  8, "reorder_level": 2},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock":  6, "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock":  5, "reorder_level": 2},
    "Rasgulla":       {"stock":  4, "reorder_level": 3},
    "Ice Cream":      {"stock":  7, "reorder_level": 4},
}

sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],          "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],              "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],        "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],             "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],           "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],             "total": 260.0},
        {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],        "total": 570.0},
        {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],           "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],          "total": 270.0},
    ],
}


# ============================================================
# TASK 1 - Explore the Menu (5 marks)
# ============================================================

print("=" * 42)
print("TASK 1 - Explore the Menu")
print("=" * 42)

# 1. Print full menu grouped by category
categories = ["Starters", "Mains", "Desserts"]

for category in categories:
    print(f"\n===== {category} =====")
    for item_name, details in menu.items():
        if details["category"] == category:
            availability = "[Available]" if details["available"] else "[Unavailable]"
            print(f"{item_name:<18} ₹{details['price']:<8.2f} {availability}")

print()

# 2. Compute and print menu stats
total_items     = len(menu)
available_items = sum(1 for details in menu.values() if details["available"])
most_expensive  = max(menu, key=lambda item: menu[item]["price"])
cheap_items     = [(name, details["price"]) for name, details in menu.items()
                   if details["price"] < 150]

print(f"Total items on menu    : {total_items}")
print(f"Total available items  : {available_items}")
print(f"Most expensive item    : {most_expensive} (₹{menu[most_expensive]['price']:.2f})")
print("Items priced under ₹150:")
for name, price in cheap_items:
    print(f"  - {name}: ₹{price:.2f}")
print()


# ============================================================
# TASK 2 - Cart Operations (8 marks)
# ============================================================

print("=" * 42)
print("TASK 2 - Cart Operations")
print("=" * 42)

cart = []

# Helper function to display current cart state
def print_cart(cart):
    if not cart:
        print("  Cart is empty.")
    else:
        for entry in cart:
            print(f"  {entry['item']} x{entry['quantity']} @ ₹{entry['price']:.2f} each")
    print()

# 1. Add item to cart
def add_to_cart(cart, item_name, quantity):
    if item_name not in menu:
        print(f"  '{item_name}' does not exist in the menu.")
        return
    if not menu[item_name]["available"]:
        print(f"  '{item_name}' is currently unavailable.")
        return
    for entry in cart:
        if entry["item"] == item_name:
            entry["quantity"] += quantity
            print(f"  Updated '{item_name}' quantity to {entry['quantity']}.")
            return
    cart.append({
        "item":     item_name,
        "quantity": quantity,
        "price":    menu[item_name]["price"]
    })
    print(f"  Added '{item_name}' x{quantity} to cart.")

# 2. Remove item from cart by name
def remove_from_cart(cart, item_name):
    for entry in cart:
        if entry["item"] == item_name:
            cart.remove(entry)
            print(f"  Removed '{item_name}' from cart.")
            return
    print(f"  '{item_name}' is not in the cart.")

# 3. Update quantity of an item already in the cart
def update_quantity(cart, item_name, new_quantity):
    for entry in cart:
        if entry["item"] == item_name:
            entry["quantity"] = new_quantity
            print(f"  Updated '{item_name}' quantity to {new_quantity}.")
            return
    print(f"  '{item_name}' is not in the cart.")

# 4. Simulate the sequence
print("-- Add 'Paneer Tikka' x2 --")
add_to_cart(cart, "Paneer Tikka", 2)
print_cart(cart)

print("-- Add 'Gulab Jamun' x1 --")
add_to_cart(cart, "Gulab Jamun", 1)
print_cart(cart)

print("-- Add 'Paneer Tikka' x1 (quantity should update to 3) --")
add_to_cart(cart, "Paneer Tikka", 1)
print_cart(cart)

print("-- Try to add 'Mystery Burger' (does not exist in menu) --")
add_to_cart(cart, "Mystery Burger", 1)
print_cart(cart)

print("-- Try to add 'Chicken Wings' (exists but unavailable) --")
add_to_cart(cart, "Chicken Wings", 1)
print_cart(cart)

print("-- Remove 'Gulab Jamun' --")
remove_from_cart(cart, "Gulab Jamun")
print_cart(cart)

# 5. Print final Order Summary
subtotal = sum(entry["price"] * entry["quantity"] for entry in cart)
gst      = round(subtotal * 0.05, 2)
total    = round(subtotal + gst, 2)

print("========== Order Summary ==========")
for entry in cart:
    line_total = entry["price"] * entry["quantity"]
    print(f"{entry['item']:<22} x{entry['quantity']}    ₹{line_total:.2f}")
print("------------------------------------")
print(f"{'Subtotal:':<28} ₹{subtotal:.2f}")
print(f"{'GST (5%):':<28} ₹{gst:.2f}")
print(f"{'Total Payable:':<28} ₹{total:.2f}")
print("====================================")
print()


# ============================================================
# TASK 3 - Inventory Tracker with Deep Copy (6 marks)
# ============================================================

print("=" * 42)
print("TASK 3 - Inventory Tracker with Deep Copy")
print("=" * 42)

# 1. Deep copy inventory before making any changes
inventory_backup = copy.deepcopy(inventory)

# Demonstrate deep copy - change one stock value and show backup is unaffected
inventory["Paneer Tikka"]["stock"] = 99
print("After changing inventory['Paneer Tikka']['stock'] to 99:")
print(f"  inventory stock       : {inventory['Paneer Tikka']['stock']}")
print(f"  inventory_backup stock: {inventory_backup['Paneer Tikka']['stock']}")
print("  Backup is unaffected - deep copy confirmed!")
print()

# Restore inventory to original state before continuing
inventory["Paneer Tikka"]["stock"] = 10
print("Restored inventory to original state.")
print()

# 2. Simulate order fulfilment - deduct final cart quantities from inventory
print("Deducting cart items from inventory:")
for entry in cart:
    item            = entry["item"]
    qty             = entry["quantity"]
    available_stock = inventory[item]["stock"]
    if qty > available_stock:
        print(f"  Warning: Insufficient stock for '{item}'. "
              f"Deducting only {available_stock} available.")
        inventory[item]["stock"] = 0
    else:
        inventory[item]["stock"] -= qty
        print(f"  Deducted {qty} from '{item}'. "
              f"Remaining stock: {inventory[item]['stock']}")
print()

# 3. Print Reorder Alerts for items at or below reorder level
print("Reorder Alerts:")
for item, details in inventory.items():
    if details["stock"] <= details["reorder_level"]:
        print(f"  ⚠ Reorder Alert: {item} — "
              f"Only {details['stock']} unit(s) left "
              f"(reorder level: {details['reorder_level']})")
print()

# 4. Print both inventory and backup to confirm they differ
print("Current inventory (after deductions) vs Original backup:")
print(f"{'Item':<18} {'Current Stock':>14} {'Backup Stock':>13}")
print("-" * 48)
for item in inventory:
    current = inventory[item]["stock"]
    backup  = inventory_backup[item]["stock"]
    print(f"{item:<18} {current:>14} {backup:>13}")
print()


# ============================================================
# TASK 4 - Daily Sales Log Analysis (6 marks)
# ============================================================

print("=" * 42)
print("TASK 4 - Daily Sales Log Analysis")
print("=" * 42)

# 1. Print total revenue per day
print("Revenue per day:")
for date, orders in sales_log.items():
    daily_revenue = sum(order["total"] for order in orders)
    print(f"  {date}: ₹{daily_revenue:.2f}")
print()

# 2. Print best-selling day (highest total revenue)
best_day = max(sales_log, key=lambda d: sum(o["total"] for o in sales_log[d]))
best_revenue = sum(o["total"] for o in sales_log[best_day])
print(f"Best-selling day: {best_day} (₹{best_revenue:.2f})")
print()

# 3. Find most ordered item - appears in greatest number of individual orders
item_order_count = {}
for orders in sales_log.values():
    for order in orders:
        for item in order["items"]:
            item_order_count[item] = item_order_count.get(item, 0) + 1

most_ordered = max(item_order_count, key=lambda x: item_order_count[x])
print(f"Most ordered item: {most_ordered} "
      f"(appears in {item_order_count[most_ordered]} orders)")
print()

# 4. Add new day to sales_log and reprint revenue table and best-selling day
sales_log["2025-01-05"] = [
    {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 490.0},
    {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"],                     "total": 260.0},
]

print("Updated Revenue per day (after adding 2025-01-05):")
for date, orders in sales_log.items():
    daily_revenue = sum(order["total"] for order in orders)
    print(f"  {date}: ₹{daily_revenue:.2f}")
print()

best_day_updated     = max(sales_log, key=lambda d: sum(o["total"] for o in sales_log[d]))
best_revenue_updated = sum(o["total"] for o in sales_log[best_day_updated])
print(f"Updated best-selling day: {best_day_updated} (₹{best_revenue_updated:.2f})")
print()

# 5. Using enumerate, print numbered list of all orders across all dates
print("All Orders:")
counter = 1
for date, orders in sales_log.items():
    for order in orders:
        items_str = ", ".join(order["items"])
        print(f"{counter:<4}[{date}] Order #{order['order_id']:<3} "
              f"— ₹{order['total']:.2f} — Items: {items_str}")
        counter += 1
