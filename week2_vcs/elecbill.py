customer_names = []
units_used = []
bill_amounts = []

for i in range(1, 5):
    cust = input(f"Customer {i} name: ")
    units = float(input("Units consumed this month: "))
    customer_names.append(cust)
    units_used.append(units)

for units in units_used:
    if units <= 50:
        bill = 250
    elif units <= 70:
        bill = 350
    elif units <= 100:
        bill = 500
    elif units <= 150:
        bill = 750
    elif units <= 200:
        bill = 1000
    else:
        bill = 1500
    bill_amounts.append(bill)

print("\n--- MONTHLY ELECTRICITY BILL ---")
print(f"{'Customer':<20} {'Units':<10} {'Amount (Rs.)':<15} {'Note'}")
print("-" * 65)
for i in range(4):
    note = f"Kindly settle Rs. {bill_amounts[i]} before the due date."
    print(f"{customer_names[i]:<20} {units_used[i]:<10.1f} {bill_amounts[i]:<15} {note}")
print("-" * 65)
print(f"Total Revenue Collected: Rs. {sum(bill_amounts)}")