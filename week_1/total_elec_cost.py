previous_meter_reading = float(input("Enter the previous meter reading (in kWh): "))
current_meter_reading = float(input("Enter the current meter reading (in kWh): "))

print("Previous meter reading: ", previous_meter_reading)
print("Current meter reading: ", current_meter_reading)

units_consumed = current_meter_reading - previous_meter_reading
per_unit_rate = 0.05
fixed_charge = 10.00

total_bill = (units_consumed * per_unit_rate) + fixed_charge
print("Total electricity cost: ", total_bill)