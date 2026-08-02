class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
 
    def average(self):
        total = 0
        for mark in self.marks:
            total = total + mark
        return total / len(self.marks)
 
    def grade(self):
        avg = self.average()
        if avg >= 80:
            return "A"
        elif avg >= 65:
            return "B"
        elif avg >= 50:
            return "C"
        elif avg >= 40:
            return "D"
        else:
            return "F"
 
    def display(self):
        avg = self.average()
        grade = self.grade()
        if avg >= 40:
            status = "Pass"
        else:
            status = "Fail"
        print(f"{self.name} — Average: {avg:.1f}, Grade: {grade}, Status: {status}")
 
 
print()
students_data = [
    ("Aarav", [78, 85, 60, 90, 72]),
    ("Sita", [45, 50, 38, 60, 55]),
    ("Bishal", [30, 25, 40, 35, 28]),
    ("Priya", [90, 88, 95, 92, 87]),
]
 
for name, marks in students_data:
    student = Student(name, marks)
    student.display()
 