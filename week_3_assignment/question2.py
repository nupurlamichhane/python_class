def calculate_final_amount(total_purchase, is_loyalty_member):
    if total_purchase < 1000:
        discount_rate = 0
    elif total_purchase < 5000:
        discount_rate = 0.05
    elif total_purchase < 15000:
        discount_rate = 0.10
    else:
        discount_rate = 0.20

    amount_after_discount = total_purchase - (total_purchase * discount_rate)

    if is_loyalty_member:
        amount_after_discount -= amount_after_discount * 0.05

    print(f"Total purchase: NPR {total_purchase}")
    print(f"Discount applied: {discount_rate * 100:.0f}%")
    print(f"Loyalty member: {'Yes' if is_loyalty_member else 'No'}")
    print(f"Final payable amount: NPR {amount_after_discount:.2f}")

total_purchase = float(input("Enter total purchase amount (NPR): "))
is_loyalty_member = input("Are you a loyalty member? (yes/no): ").lower() == "yes"

calculate_final_amount(total_purchase, is_loyalty_member)