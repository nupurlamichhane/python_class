student_names = []
student_scores = []

for i in range(1, 21):
    student = input(f"Student {i} name: ")
    score = float(input("Score: "))
    student_names.append(student)
    student_scores.append(score)

print("STUDENT MARKSHEET")
print(f"{'Name':<20} {'Score':<10} {'Result'}")
print("-" * 40)

for i in range(20):
    student = student_names[i]
    score = student_scores[i]
    if score >= 90:
        result = "Distinction"
    elif score >= 75:
        result = "First Division"
    elif score >= 60:
        result = "Second Division"
    elif score >= 35:
        result = "Third Division"
    else:
        result = "Not Passed"
    print(f"{student:<20} {score:<10} {result}")