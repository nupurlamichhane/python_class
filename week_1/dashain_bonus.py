monthly_salary = float(input("Enter your monthly salary: "))

dashain_bonus = monthly_salary 
print("Dashain bonus: ", dashain_bonus)

deduction_percentage = 0.07

deduction = "{:.2f}".format(monthly_salary * deduction_percentage)
print("Deduction: ", deduction)

take_home_bonus = dashain_bonus - float(deduction)
print("Take home bonus: ", take_home_bonus)

total_salary = monthly_salary + take_home_bonus
print("Total salary: ", total_salary)