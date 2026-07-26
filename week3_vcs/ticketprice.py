def get_ticket_price(category, quantity):
    if category == "Regular":
        cost = 200
    else:
        cost = 500
    return cost * quantity

total = get_ticket_price("Regular", 3)
print("Total ticket cost:", total)

total = get_ticket_price("Recliner", 2)
print("Total ticket cost:", total)