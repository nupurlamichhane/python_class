Cost_price= 150.00
Selling_price= 200.00

Number_of_plates_sold = int(input("Enter the number of plates sold: "))

Total_cost = Cost_price * Number_of_plates_sold
print("Total cost: ", Total_cost)

Total_revenue = Selling_price * Number_of_plates_sold
print("Total revenue: ", Total_revenue)

Profit = Total_revenue - Total_cost
print("Profit: ", Profit)

profit_percentage = (Profit / Total_cost) * 100
print("Profit percentage: ", float("{:.2f}".format(profit_percentage)))