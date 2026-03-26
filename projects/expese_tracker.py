import json

FILE_NAME = "expenses.json"


def load_expenses():
    try:
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    except:
        return []


def save_expenses(expenses):
    with open(FILE_NAME, "w") as f:
        json.dump(expenses, f, indent=4)


def Intro():
    print("Welcome to Expense\n")
    name = input("Enter your name: ")
    print("Hey!", name, "Good to see you.\n")
    return name


def add_expense(expenses):
    amount = float(input("Enter amount:\n"))
    category = input("Enter category:\n").strip().lower()
    note = input("Enter note:\n")

    expense = {"amount": amount, "category": category, "note": note}

    expenses.append(expense)
    save_expenses(expenses)

    print("Expense added successfully!\n")


def view_expense(expenses):
    if not expenses:
        print("No Expense Found\n")
        return

    print("\n-- Your Expenses ---\n")

    for i, exp in enumerate(expenses, start=1):
        print(
            f"{i}. Amount: {exp['amount']} | Category: {exp['category']} | Note: {exp['note']}"
        )


def total_expense(expenses):
    if not expenses:
        print("No Expense to calculate\n")
        return

    total = 0
    for exp in expenses:
        total += exp["amount"]

    print(f"Total Expense:{total}\n")


def delete_expense(expenses):
    if not expenses:
        print("No expense to delete\n")
        return
    view_expense(expenses)
    index = int(input("Enter expense number to delte:")) - 1

    if 0 <= index < len(expenses):
        expenses.pop(index)
        save_expenses(expenses)
        print("Deleted Successfully\n")
    else:
        print("Invalid Index\n")


def filter_category(expenses):
    if not expenses:
        print("No expense found\n")
        return
    category = input("Enter the category to filter\n").strip().lower()
    found = False

    for exp in expenses:
        if exp["category"] == category:
            print(
                f"Amount: {exp['amount']} | Category: {exp['category']} | Note: {exp['note']}"
            )
            found = True

    if not found:
        print("invalid Category no matching expense")


def manage_menu(choice, name, expenses):
    if choice == "1":
        add_expense(expenses)

    elif choice == "2":
        view_expense(expenses)

    elif choice == "3":
        total_expense(expenses)

    elif choice == "4":
        filter_category(expenses)

    elif choice == "5":
        delete_expense(expenses)

    elif choice == "6":
        print("Statistics Logic\n")

    elif choice == "7":
        print("Exiting The H-Expense,", name)
        return False

    else:
        print("Invalid input\n")

    return True


# Start program
name = Intro()
expenses = load_expenses()

while True:
    print("\n===== H-Expense Tracker ======\n")
    print("1. Add Expense\n")
    print("2. View Expense\n")
    print("3. Show Total\n")
    print("4. Filter by Category\n")
    print("5. Delete Expense\n")
    print("6. Show Statistics\n")
    print("7. Exit")

    choice = input("Choose Option: ")

    should_continue = manage_menu(choice, name, expenses)

    if not should_continue:
        break

