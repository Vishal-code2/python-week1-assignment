from models import Student, StudentManager

manager = StudentManager()

while True:

    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        student_id = input("Enter Student ID: ")
        name = input("Enter Name: ")

        while True:
            try:
                age = int(input("Enter Age: "))
                break
            except ValueError:
                print("Please enter a valid age.")

        course = input("Enter Course: ")

        while True:
            try:
                marks = float(input("Enter Marks: "))
                break
            except ValueError:
                print("Please enter valid marks.")

        student = Student(
            student_id,
            name,
            age,
            course,
            marks
        )

        manager.add_student(student)

    elif choice == "2":

        manager.view_students()

    elif choice == "3":

        keyword = input(
            "Enter Student ID or Name: "
        )

        manager.search_student(keyword)

    elif choice == "4":

        student_id = input(
            "Enter Student ID to update: "
        )

        manager.update_student(student_id)

    elif choice == "5":

        student_id = input(
            "Enter Student ID to delete: "
        )

        manager.delete_student(student_id)

    elif choice == "6":

        print("Thank you for using the system.")
        break

    else:
        print("Invalid choice. Please try again.")