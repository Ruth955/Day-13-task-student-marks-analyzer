# student_marks.py

students = ["Alice", "Bob", "Charlie", "David", "Eve"]
marks = [85, 92, 78, 88, 95]

def get_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

average_marks = sum(marks) / len(marks)

print("--- Student Marks Summary ---")
for i in range(len(students)):
    grade = get_grade(marks[i])
    print(f"{students[i]}: {marks[i]} – Grade {grade}")

print(f"\nAverage marks: {average_marks:.1f}")
