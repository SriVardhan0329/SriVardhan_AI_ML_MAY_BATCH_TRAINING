def analyze_result(name, roll, marks):

    total = sum(marks)
    average = total / len(marks)

    # Grade
    if average >= 90:
        grade = "A"

    elif average >= 75:
        grade = "B"

    elif average >= 60:
        grade = "C"

    elif average >= 40:
        grade = "D"

    else:
        grade = "Fail"

    # Print details
    print("Student Name:", name)
    print("Roll Number:", roll)
    print("Total Marks:", total)
    print("Average:", average)
    print("Grade:", grade)

    # Subjects below 40
    count = 1

    for mark in marks:

        if mark < 40:
            print("Subjects below 40: Subject", count)

        count += 1


# Main Program
name = "Aarav"
roll = 101
marks = [88.5, 35.0, 76.0, 92.5, 48.0]

analyze_result(name, roll, marks)