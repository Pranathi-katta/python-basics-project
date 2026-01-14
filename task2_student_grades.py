students = []

n = int(input("How many students? "))

for i in range(n):
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))
    students.append((name, marks))

print("\nStudent Records:")
for student in students:
    print(student[0], "-", student[1])

total = 0
for student in students:
    total += student[1]

average = total / n
print("Average Marks:", average)
