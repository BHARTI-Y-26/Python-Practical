# Name: Bharti Yadav
# Roll Number: 10381
# Unit: 1
# Question Number: 1.3

students = []

subjects = ["Python", "Maths", "DSA", "AIML"]

n = int(input("Enter number of students: "))

if n <= 0:
    print("Number of students must be positive.")

else:
    for i in range(n):
        print("\nEnter details of Student", i + 1)

        roll_no = input("Enter Roll Number: ")
        name = input("Enter Name: ")

        marks = []

        for subject in subjects:
            while True:
                try:
                    mark = float(input("Enter " + subject + " marks: "))

                    if 0 <= mark <= 100:
                        marks.append(mark)
                        break
                    else:
                        print("Marks must be between 0 and 100.")

                except ValueError:
                    print("Please enter valid marks.")

        # Packing marks into a tuple
        student = (roll_no, name, tuple(marks))

        students.append(student)

    # Convert students into nested tuple
    students = tuple(students)

    results = []

    print("\n========== STUDENT RESULT ==========")

    for student in students:

        # Tuple unpacking
        roll_no, name, marks = student

        total = sum(marks)
        percentage = total / 4

        if percentage >= 90:
            grade = "A"
        elif percentage >= 75:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        elif percentage >= 40:
            grade = "D"
        else:
            grade = "F"

        results.append((name, total, percentage, grade))

        print("\nRoll Number:", roll_no)
        print("Name:", name)
        print("Total Marks:", total)
        print("Percentage:", round(percentage, 2), "%")
        print("Grade:", grade)

    # Class topper and lowest scorer
    topper = max(results, key=lambda x: x[2])
    lowest = min(results, key=lambda x: x[2])

    print("\n========== CLASS ANALYSIS ==========")

    print("Class Topper:", topper[0])
    print("Topper Percentage:", round(topper[2], 2), "%")

    print("Lowest Scorer:", lowest[0])
    print("Lowest Percentage:", round(lowest[2], 2), "%")

    # Subject-wise averages
    print("\n========== SUBJECT AVERAGES ==========")

    for i in range(4):
        average = sum(student[2][i] for student in students) / n
        print(subjects[i], "Average:", round(average, 2))

    # Count students passing all subjects
    pass_count = 0

    for student in students:
        if all(mark >= 40 for mark in student[2]):
            pass_count += 1

    print("\nStudents passing all subjects:", pass_count)

    # Rank students by percentage
    ranked_students = tuple(
        item[0] for item in
        sorted(results, key=lambda x: x[2], reverse=True)
    )

    print("\n========== STUDENT RANKING ==========")
    print(ranked_students)