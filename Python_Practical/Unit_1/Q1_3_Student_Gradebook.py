
# Name: Manikesh Kumar
# Roll No: RU-25-10772
# Unit: 1
# Question: 1.3

# Student Gradebook Analytics

students = []

n = int(input("Enter number of students: "))

if n <= 0:
    print("Number of students must be positive.")

else:
    for i in range(n):
        print("\nEnter details of Student", i + 1)

        roll_no = input("Enter Roll Number: ")
        name = input("Enter Student Name: ")

        marks = []

        for j in range(4):
            while True:
                try:
                    mark = float(input(f"Enter marks in Subject {j+1}: "))

                    if 0 <= mark <= 100:
                        marks.append(mark)
                        break
                    else:
                        print("Marks must be between 0 and 100.")

                except ValueError:
                    print("Please enter valid marks.")

        # Nested tuple
        student = (roll_no, name, tuple(marks))
        students.append(student)

    # Convert list into nested tuple
    students = tuple(students)

    results = []

    print("\n===== STUDENT RESULT =====")

    for student in students:
        roll_no, name, marks = student

        total = sum(marks)
        percentage = total / 4

        if percentage >= 90:
            grade = "A"
        elif percentage >= 80:
            grade = "B"
        elif percentage >= 70:
            grade = "C"
        elif percentage >= 40:
            grade = "D"
        else:
            grade = "F"

        results.append((roll_no, name, total, percentage, grade))

        print("\nRoll Number:", roll_no)
        print("Name:", name)
        print("Marks:", marks)
        print("Total:", total)
        print("Percentage:", round(percentage, 2), "%")
        print("Grade:", grade)

    # Class topper
    topper = max(results, key=lambda x: x[3])

    print("\n===== CLASS TOPPER =====")
    print("Name:", topper[1])
    print("Percentage:", round(topper[3], 2), "%")

    # Lowest scorer
    lowest = min(results, key=lambda x: x[3])

    print("\n===== LOWEST SCORER =====")
    print("Name:", lowest[1])
    print("Percentage:", round(lowest[3], 2), "%")

    # Subject-wise averages
    print("\n===== SUBJECT WISE AVERAGES =====")

    for j in range(4):
        subject_total = sum(student[2][j] for student in students)
        average = subject_total / n

        print("Subject", j + 1, "Average:", round(average, 2))

    # Students passing all subjects
    passing_students = 0

    for student in students:
        if all(mark >= 40 for mark in student[2]):
            passing_students += 1

    print("\nStudents passing all subjects:", passing_students)

    # Ranking by percentage
    ranked_students = tuple(
        sorted(results, key=lambda x: x[3], reverse=True)
    )

    print("\n===== STUDENT RANKING =====")

    for rank, student in enumerate(ranked_students, start=1):
        print(
            rank,
            student[1],
            "-",
            round(student[3], 2),
            "%"
        )