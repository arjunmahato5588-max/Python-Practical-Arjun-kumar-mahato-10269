# Name: Arjun Kumar Mahato
# Roll No: RU-25-10269
# Unit: 1
# Question: 1.3

students = []
n = int(input("Enter number of students: "))

if n <= 0:
    print("Please enter at least one student.")
else:
    for i in range(n):
        print("\nStudent", i + 1)
        roll = input("Enter roll number: ")
        name = input("Enter student name: ")
        marks = tuple(float(input("Enter marks for subject " + str(j + 1) + ": "))
                      for j in range(4))
        students.append((roll, name, marks))

    students = tuple(students)
    results = []
    subject_totals = [0, 0, 0, 0]
    passed_all = 0

    for roll, name, marks in students:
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

        if all(mark >= 40 for mark in marks):
            passed_all += 1

        for j in range(4):
            subject_totals[j] += marks[j]

        results.append((name, total, percentage, grade))

    print("\n--- STUDENT RESULTS ---")
    for result in results:
        print(result)

    topper = max(results, key=lambda item: item[2])
    lowest = min(results, key=lambda item: item[2])
    print("\nClass topper:", topper[0], topper[2], "%")
    print("Lowest scorer:", lowest[0], lowest[2], "%")

    print("Subject averages:")
    for i in range(4):
        print("Subject", i + 1, ":", round(subject_totals[i] / n, 2))

    print("Students passing all subjects:", passed_all)
    ranked = tuple(item[0] for item in sorted(results, key=lambda item: item[2], reverse=True))
    print("Ranked names:", ranked)
