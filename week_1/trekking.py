Total_amount = float(input("Enter the total amount: "))

Total_number_of_people = int(input("Enter the total number of people: "))

amount_per_person = Total_amount / Total_number_of_people
service_charge = (Total_amount * 0.05) / Total_number_of_people

Amount_paid = float(input("Enter the amount you paid: "))


if Amount_paid < amount_per_person:
    print(f"You need to pay more. You are short by: Nrs{amount_per_person - Amount_paid:.0f}")
else:
    print(f"You have paid enough. You have extra: Nrs{Amount_paid - amount_per_person:.0f}")