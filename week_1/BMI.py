height = float(input("Enter your height in centimeters: "))
weight = float(input("Enter your weight in kilograms: "))

height_in_meters = height / 100
bmi = weight / (height_in_meters ** 2)
print("your BMI is: ", round(bmi, 2))