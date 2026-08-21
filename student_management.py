

students = []


def add_student():
    student_id = int(input("Enter student ID: "))
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))

    student = {
        "student_id": student_id,
        "name": name,
        "marks": marks
    }

    students.append(student)
    print("Student added successfully!")


def view_students():
    if len(students) == 0:
        print("No students found")
    else:
        for student in students:
            print(
                "studen_id:", student["student_id"],
                "| Name:", student["name"],
                "| Marks:", student["marks"]
            )


def search_student():
    student_id = int(input("Enter student ID: "))

    for student in students:
        if student["student_id"] == student_id:
            print("Name:", student["name"])
            print("Marks:", student["marks"])
            return

    print("Student not found")


def update_marks():
    student_id = int(input("Enter student ID: "))

    for student in students:
        if student["student_id"] == student_id:
            new_marks = int(input("Enter new marks: "))
            student["marks"] = new_marks
            print("Marks updated successfully!")
            return

    print("Student not found")


def delete_student():
    student_id = int(input("Enter student ID: "))

    for student in students:
        if student["student_id"] == student_id:
            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found")


def highest_scorer():
    if len(students) == 0:
        print("No students available")
        return

    highest = students[0]

    for student in students:
        if student["marks"] > highest["marks"]:
            highest = student

    print("Highest Scorer:", highest["name"])
    print("Marks:", highest["marks"])


while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Highest Scorer")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_student()

    elif choice == 2:
        view_students()

    elif choice == 3:
        search_student()

    elif choice == 4:
        update_marks()

    elif choice == 5:
        delete_student()

    elif choice == 6:
        highest_scorer()

    elif choice == 7:
        print("Thank you!")
        break

    else:
        print("Invalid choice")





