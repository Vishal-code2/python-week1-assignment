import json


class Student:
    def __init__(self, student_id, name, age, course, marks):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age,
            "course": self.course,
            "marks": self.marks
        }

    def display(self):
        print(
            f"ID: {self.student_id} | "
            f"Name: {self.name} | "
            f"Age: {self.age} | "
            f"Course: {self.course} | "
            f"Marks: {self.marks}"
        )


class StudentManager:
    def __init__(self):
        self.students = []
        self.load_students()

    def add_student(self, student):
        self.students.append(student)
        self.save_students()
        print("Student added successfully!")

    def view_students(self):
        if not self.students:
            print("No students found.")
            return

        print("\n===== Student Records =====")
        for student in self.students:
            student.display()

    def search_student(self, keyword):
        found = False

        for student in self.students:
            if (
                student.student_id == keyword
                or student.name.lower() == keyword.lower()
            ):
                student.display()
                found = True

        if not found:
            print("Student not found.")

    def update_student(self, student_id):
        for student in self.students:

            if student.student_id == student_id:

                print("\nEnter New Details")

                student.name = input("New Name: ")

                while True:
                    try:
                        student.age = int(input("New Age: "))
                        break
                    except ValueError:
                        print("Invalid age.")

                student.course = input("New Course: ")

                while True:
                    try:
                        student.marks = float(input("New Marks: "))
                        break
                    except ValueError:
                        print("Invalid marks.")

                self.save_students()

                print("Student updated successfully!")
                return

        print("Student not found.")

    def delete_student(self, student_id):
        for student in self.students:

            if student.student_id == student_id:

                confirm = input(
                    "Are you sure? (y/n): "
                )

                if confirm.lower() == "y":
                    self.students.remove(student)
                    self.save_students()
                    print("Student deleted successfully!")

                return

        print("Student not found.")

    def save_students(self):
        data = [student.to_dict() for student in self.students]

        with open("students.json", "w") as file:
            json.dump(data, file, indent=4)

    def load_students(self):
        try:
            with open("students.json", "r") as file:
                data = json.load(file)

                for item in data:
                    student = Student(
                        item["student_id"],
                        item["name"],
                        item["age"],
                        item["course"],
                        item["marks"]
                    )

                    self.students.append(student)

        except FileNotFoundError:
            pass

        except json.JSONDecodeError:
            pass    