score = int(input("Enter your score: "))
if score >= 90:
    print("Distinction")
elif score >= 75:
    print("First Division")
elif score >= 60:
    print("Second Division")
elif score >= 35:
    print("Third Division")
else:
    print("Not Passed")