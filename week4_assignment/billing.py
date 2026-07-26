def process_order(inventory, cart):
    grand_total = 0
    print(".   Bill.  ")
 
    for item in cart:
        qty = cart[item]
 
        if item not in inventory:
            print(f"Sorry, {item} not found in inventory")
            continue
 
        available_stock = inventory[item]["stock"]
 
        if qty <= available_stock:
            price = inventory[item]["price"]
            item_total = price * qty
            grand_total = grand_total + item_total
            inventory[item]["stock"] = available_stock - qty
            print(f"{item} x{qty} = NPR {item_total}")
        else:
            print(f"Sorry, not enough stock for {item}")
 
    print(f"Grand Total: NPR {grand_total}")
    print("-===================-")
 
    stock_text = ""
    for item in cart:
        if item in inventory:
            stock_text = stock_text + f"{item}={inventory[item]['stock']}, "
    stock_text = stock_text.rstrip(", ")
    print("Updated stock: " + stock_text)
 
 
inventory = {
    "rice":  {"price": 120, "stock": 20},
    "milk":  {"price": 90,  "stock": 10},
    "bread": {"price": 60,  "stock": 15},
    "eggs":  {"price": 15,  "stock": 30}
}
 
cart = {
    "rice": 2,
    "milk": 3,
    "eggs": 12
}
 
process_order(inventory, cart)