import csv


def save_expense(expense):

    with open(
        "expenses.csv",
        "a",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow(
            [
                expense["date"],
                expense["category"],
                expense["description"],
                expense["amount"]
            ]
        )


def load_expenses():

    expenses = []

    try:

        with open(
            "expenses.csv",
            "r"
        ) as file:

            reader = csv.reader(file)

            for row in reader:

                if len(row) == 4:

                    expenses.append(
                        {
                            "date": row[0],
                            "category": row[1],
                            "description": row[2],
                            "amount": float(row[3])
                        }
                    )

    except FileNotFoundError:
        pass

    return expenses