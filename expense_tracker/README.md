# Expense Tracker

## Objective

The Expense Tracker is a console-based Python application developed as part of the Week 1 Python Development Internship Assignment. The application helps users record, manage, and analyze daily expenses while demonstrating file handling, exception handling, modular programming, and reporting concepts.

---

## Features

* Add New Expense
* View All Expenses
* Calculate Total Expenses
* Generate Expense Summary Report
* Store Data in CSV File
* Load Existing Data on Startup
* Exception Handling for Invalid Inputs
* Menu-Driven Interface

---

## Technologies Used

* Python 3
* CSV File Handling
* Functions
* Exception Handling

---

## Project Structure

```text
expense_tracker/
│
├── main.py
├── file_handler.py
├── expenses.csv
└── README.md
```

---

## Files Description

### main.py

Contains:

* Menu System
* Expense Management Logic
* Report Generation
* User Interaction

### file_handler.py

Contains:

* CSV File Operations
* Save Expense Function
* Load Expense Function

### expenses.csv

Stores all expense records permanently.

---

## Expense Fields

Each expense record contains:

* Date
* Category
* Description
* Amount

Example:

```text
01-06-2026 | Food | Lunch | ₹250
```

---

## How to Run

1. Open terminal in the project folder.
2. Run the following command:

```bash
python main.py
```

3. Choose options from the menu.

---

## Menu Options

```text
===== Expense Tracker =====

1. Add Expense
2. View Expenses
3. Total Expenses
4. Summary Report
5. Exit
```

---

## Sample Run

### Add Expense

```text
Enter Date (DD-MM-YYYY): 01-06-2026
Enter Category: Food
Enter Description: Lunch
Enter Amount: 250

Expense added successfully!
```

---

### View Expenses

```text
===== Expenses =====

Date: 01-06-2026 | Category: Food | Description: Lunch | Amount: ₹250.0
Date: 02-06-2026 | Category: Travel | Description: Metro | Amount: ₹100.0
```

---

### Total Expenses

```text
Total Expenses: ₹350.0
```

---

### Summary Report

```text
===== Expense Summary =====

Total Entries: 2
Total Spent: ₹350.0
Highest Expense: Food - ₹250.0
```

---

## CSV File Handling

The application stores all expense records in the `expenses.csv` file.

Example:

```csv
01-06-2026,Food,Lunch,250
02-06-2026,Travel,Metro,100
03-06-2026,Shopping,T-Shirt,500
```

Benefits:

* Permanent data storage
* Easy data management
* Can be opened in Excel or Google Sheets
* Data remains available after restarting the program

---

## Exception Handling

The application handles common user errors such as:

* Invalid amount input
* Non-numeric values in amount field
* Missing CSV file on first run

This prevents the program from crashing and improves user experience.

---

## Learning Outcomes

Through this project, I learned:

* File Handling using CSV
* Reading and Writing Files
* Exception Handling
* Data Storage and Retrieval
* Menu-Driven Application Development
* Modular Programming
* Report Generation
* Input Validation

---

## Screenshots

Add screenshots of:

1. Main Menu
2. Add Expense
3. View Expenses
4. Total Expenses
5. Summary Report
6. Invalid Input Handling

Example:

```markdown
![Main Menu](screenshots/main_menu.png)
```

Store all screenshots in a dedicated `screenshots` folder.

---

## Author

Vishal

Python Development Intern

Week 1 Internship Assignment
