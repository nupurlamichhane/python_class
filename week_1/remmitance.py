amount_sent=(int(input("Enter the amount sent: ")))
current_exchange_rate=(float(input("Enter the current exchange rate: ")))
service_percentage=(float(input("Enter the service percentage: ")))

Converted_amount = amount_sent * current_exchange_rate
print("Converted amount: ", Converted_amount)

service_fee = (amount_sent * service_percentage) / 100
print("Service fee: ", service_fee)

print("Total amount to be paid: ", Converted_amount + service_fee)