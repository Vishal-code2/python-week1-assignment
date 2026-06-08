# Student Management System

## Objective

The Student Management System is a console-based Python application developed as part of the Week 1 Python Development Internship Assignment. The project demonstrates the use of Object-Oriented Programming (OOP), CRUD operations, file handling, exception handling, and input validation.

The system allows users to manage student records through a menu-driven interface.

---

## Features

* Add Student Records
* View All Students
* Search Student by ID or Name
* Update Student Information
* Delete Student Records
* Save Student Data to JSON File
* Load Existing Data Automatically on Startup
* Input Validation
* Exception Handling
* User-Friendly Menu Interface

---

## Technologies Used

* Python 3
* JSON File Handling
* Object-Oriented Programming (OOP)

---

## Project Structure

```text
student_management_system/
│
├── main.py
├── models.py
├── students.json
└── README.md
```

---

## Classes Used

### Student Class

Stores student information:

* Student ID
* Name
* Age
* Course
* Marks

### StudentManager Class

Manages all student-related operations:

* Add Student
* View Students
* Search Student
* Update Student
* Delete Student
* Save Data
* Load Data

---

## How to Run

1. Open terminal in the project folder.
2. Run the following command:

```bash
python main.py
```

3. Select options from the menu.

---

## Menu Options

```text
===== Student Management System =====

1. Add Student
2. View Students
3. Search Student
4. Update Student
5. Delete Student
6. Exit
```

---

## Sample Run

### Add Student

```text
Enter Student ID: 101
Enter Name: Neha
Enter Age: 20
Enter Course: Python
Enter Marks: 91

Student added successfully!
```

### View Students

```text
===== Student Records =====

ID: 101 | Name: Neha | Age: 20 | Course: Python | Marks: 91
```

### Search Student

```text
Enter Student ID or Name: Neha

ID: 101 | Name: Neha | Age: 20 | Course: Python | Marks: 91
```

### Update Student

```text
Enter Student ID to update: 101

New Name: Neha Sharma
New Age: 21
New Course: Python Development
New Marks: 95

Student updated successfully!
```

### Delete Student

```text
Enter Student ID to delete: 101

Are you sure? (y/n): y

Student deleted successfully!
```

---

## File Handling

Student records are stored in the `students.json` file.

Benefits:

* Data remains available after restarting the program.
* Records are automatically loaded when the application starts.
* Data is stored in a structured format.

---

## Exception Handling

The application handles:

* Invalid age input
* Invalid marks input
* Missing JSON file
* Incorrect menu choices

This prevents the application from crashing due to user errors.

---

## Learning Outcomes

Through this project, I learned:

* Python Classes and Objects
* Object-Oriented Programming Concepts
* CRUD Operations
* JSON File Handling
* Exception Handling
* Input Validation
* Modular Programming
* Menu-Driven Application Development

---

## Screenshots

Add screenshots of:

1. Main Menu
2. Add Student
3. View Students
4. Search Student
5. Update Student
6. Delete Student

Store screenshots inside a `screenshots` folder and reference them here.

Example:

```markdown
![Main Menu](screenshots/main_menu.png)
```

---

## Author

Vishal

Python Development Intern

Week 1 Internship Assignment
