inventory = [
    {"item": "Rice", "stock": 5, "threshold": 10},
    {"item": "Eggs", "stock": 24, "threshold": 12},
    {"item": "Milk", "stock": 3, "threshold": 6},
    {"item": "Bread", "stock": 8, "threshold": 5},
    {"item": "Chicken", "stock": 0, "threshold": 4},
    {"item": "Cooking Oil", "stock": 2, "threshold": 3},
]

items_to_restock = []

for product in inventory:
    item_name = product["item"]
    current_stock = product["stock"]
    min_required = product["threshold"]

    if current_stock < min_required:
        shortage = min_required - current_stock
        print(f"ALERT: {item_name} needs restocking (short by {shortage} units).")
        items_to_restock.append(item_name)

print(f"\nTotal items needing restock: {len(items_to_restock)}")