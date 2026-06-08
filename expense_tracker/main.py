from file_handler import (
    save_expense,
    load_expenses
)


expenses = load_expenses()


def add_expense():

    date = input(
        "Enter Date (DD-MM-YYYY): "
    )

    category = input(
        "Enter Category: "
    )

    description = input(
        "Enter Description: "
    )

    while True:

        try:

            amount = float(
                input(
                    "Enter Amount: "
                )
            )

            break

        except ValueError:

            print(
                "Invalid amount. "
                "Please enter a number."
            )

    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": amount
    }

    expenses.append(expense)

    save_expense(expense)

    print(
        "Expense added successfully!"
    )


def view_expenses():

    if not expenses:

        print("No expenses found.")
        return

    print("\n===== Expenses =====")

    for expense in expenses:

        print(
            f"Date: {expense['date']} | "
            f"Category: {expense['category']} | "
            f"Description: {expense['description']} | "
            f"Amount: ₹{expense['amount']}"
        )


def total_expenses():

    total = sum(
        expense["amount"]
        for expense in expenses
    )

    print(
        f"Total Expenses: ₹{total}"
    )


def summary_report():

    if not expenses:

        print(
            "No expenses available."
        )

        return

    total = sum(
        expense["amount"]
        for expense in expenses
    )

    highest = max(
        expenses,
        key=lambda x: x["amount"]
    )

    print(
        "\n===== Expense Summary ====="
    )

    print(
        f"Total Entries: "
        f"{len(expenses)}"
    )

    print(
        f"Total Spent: ₹{total}"
    )

    print(
        f"Highest Expense: "
        f"{highest['category']} "
        f"- ₹{highest['amount']}"
    )


while True:

    print(
        "\n===== Expense Tracker ====="
    )

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Summary Report")
    print("5. Exit")

    choice = input(
        "Enter your choice: "
    )

    if choice == "1":

        add_expense()

    elif choice == "2":

        view_expenses()

    elif choice == "3":

        total_expenses()

    elif choice == "4":

        summary_report()

    elif choice == "5":

        print("Goodbye!")
        break

    else:

        print("Invalid choice.")