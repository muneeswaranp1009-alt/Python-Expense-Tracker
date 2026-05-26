expenses = []


def show_menu():
    print("\n------ Welcome to the Expense Tracker! ------")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Exit")


def choose_expense_type():
    types = ["Food", "Transport", "Bills", "Entertainment", "Other"]

    print("\nChoose Expense Type:")
    for i, t in enumerate(types, start=1):
        print(f"{i}. {t}")

    while True:
        choice = input("Enter type number: ")

        if choice.isdigit() and 1 <= int(choice) <= len(types):
            return types[int(choice) - 1]

        print("Invalid choice. Try again.")


def add_expense():
    expense_type = choose_expense_type()

    while True:
        amount = input(f"Enter amount for {expense_type}: ₹")

        try:
            amount = float(amount)
            break
        except ValueError:
            print("Please enter a valid amount.")

    expense = {
        "type": expense_type,
        "amount": amount
    }

    expenses.append(expense)

    with open("expenses.txt", "a",encoding="utf-8") as file:
        file.write(f"{expense_type} - ₹{amount}\n")

    print(f"{expense_type} expense added successfully.")

    total = sum(exp["amount"] for exp in expenses)
    print(f"Total Expenses: ₹{total}")


def view_expenses():
    if not expenses:
        print("No expenses available.")
        return

    print("\n------ Your Expenses ------")

    total = 0

    for i, exp in enumerate(expenses, start=1):
        print(f"{i}. {exp['type']} - ₹{exp['amount']}")
        total += exp['amount']

    print("---------------------------")
    print(f"Total Expense: ₹{total}")


def delete_expense():
    if not expenses:
        print("No expenses available to delete.")
        return

    view_expenses()

    try:
        index = int(input("Enter expense number to delete: "))

        if 1 <= index <= len(expenses):
            deleted = expenses.pop(index - 1)

            with open("expenses.txt", "w",encoding="utf-8") as file:
                for exp in expenses:
                    file.write(f"{exp['type']} - ₹{exp['amount']}\n")

            print(f"{deleted['type']} expense deleted successfully.")

        else:
            print("Invalid expense number.")

    except ValueError:
        print("Please enter a valid number.")


if __name__ == "__main__":

    while True:
        show_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            delete_expense()

        elif choice == "4":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Please try again.")