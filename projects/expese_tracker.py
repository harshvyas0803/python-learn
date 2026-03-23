def Intro():
    print("Welcome to Expense\n")
    name = input("Enter your name: ")
    print("Hey!", name, "Good to see you.\n")
    return name


def ManageMenu(choice, name):
    if choice == "1":
        print("Add Expense logic\n")

    elif choice == "2":
        print("View Expense Logic\n")

    elif choice == "3":
        print("Total Expense Logic\n")

    elif choice == "4":
        print("Filter by Category Logic\n")

    elif choice == "5":
        print("Delete Expense\n")

    elif choice == "6":
        print("Statistics Logic\n")

    elif choice == "7":
        print("Exiting The H-Expense,", name)
        return False   # signal to stop loop

    else:
        print("Invalid input\n")

    return True   # continue loop


# Start program
name = Intro()

while True:
    print("===== H-Expense Tracker ======")
    print("1. Add Expense")
    print("2. View Expense")
    print("3. Show Total")
    print("4. Filter by Category")
    print("5. Delete Expense")
    print("6. Show Statistics")
    print("7. Exit")

    choice = input("Choose Option: ")

    should_continue = ManageMenu(choice, name)

    if not should_continue:
        break