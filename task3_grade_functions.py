def calculate_total(marks):
    return sum(marks)

def calculate_grade(total):
    if total >= 90:
        return "A"
    elif total >= 75:
        return "B"
    elif total >= 60:
        return "C"
    else:
        return "D"

def main():
    marks = []
    for i in range(5):
        m = int(input(f"Enter marks for subject {i+1}: "))
        marks.append(m)

    total = calculate_total(marks)
    grade = calculate_grade(total / 5)

    print("Total Marks:", total)
    print("Grade:", grade)

main()
