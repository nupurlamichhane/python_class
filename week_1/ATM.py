sample_pin = "1234"
for i in range(3):
    entered_pin = input("Please enter your PIN: ")
    if entered_pin == sample_pin:
        print("Access granted.")
        break
    else:
        print("Incorrect PIN. Please try again.")
else:
    print("Access denied. Too many incorrect attempts.")