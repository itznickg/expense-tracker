
expenses = []
monthly_budget = 0


# ADD EXPENSE
def add_expense():
    print("\n--- ADD EXPENSE ---")

    name = input("What did you buy? ")

    while True:
        try:
            amount = float(input("How much did it cost? $"))

            if amount <= 0:
                print("Please enter an amount greater than zero.")
            else:
                break

        except ValueError:
            print("Please enter a valid number.")

    category = input("Category (Food, Gas, Shopping, etc.): ")

    expense = {
        "name": name,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

    save_expenses()
    print("Expense added and saved successfully!")


# VIEW EXPENSES
def view_expenses():
    print("\n--- ALL EXPENSES ---")

    if len(expenses) == 0:
        print("No expenses recorded.")
    else:
        for i, expense in enumerate(expenses, start=1):
            print("--------------------")
            print("Number:", i)
            print("Name:", expense["name"])
            print("Amount: $", round(expense["amount"], 2))
            print("Category:", expense["category"])


# SHOW TOTAL SPENDING
def show_total():
    total = 0

    for expense in expenses:
        total += expense["amount"]

    print("\nTotal spending: $", round(total, 2))


# DELETE EXPENSE
def delete_expense():
    view_expenses()

    if len(expenses) == 0:
        return

    try:
        number = int(input("\nEnter the expense number to delete: "))

        if 1 <= number <= len(expenses):
            removed = expenses.pop(number - 1)

            save_expenses()
            print(removed["name"], "was deleted successfully.")

        else:
            print("Invalid expense number.")

    except ValueError:
        print("Please enter a valid number.")


# FILTER BY CATEGORY
def filter_category():
    category = input("\nEnter the category to search: ").lower()

    found = False

    print("\n--- CATEGORY RESULTS ---")

    for expense in expenses:
        if expense["category"].lower() == category:
            print(expense["name"], "- $", round(expense["amount"], 2))
            found = True

    if not found:
        print("No expenses found in this category.")


# MOST EXPENSIVE PURCHASE
def most_expensive():
    if len(expenses) == 0:
        print("\nNo expenses recorded.")
    else:
        biggest = expenses[0]

        for expense in expenses:
            if expense["amount"] > biggest["amount"]:
                biggest = expense

        print("\n--- MOST EXPENSIVE PURCHASE ---")
        print("Name:", biggest["name"])
        print("Amount: $", round(biggest["amount"], 2))
        print("Category:", biggest["category"])


# SET MONTHLY BUDGET
def set_budget():
    global monthly_budget

    while True:
        try:
            budget = float(input("\nEnter your monthly budget: $"))

            if budget < 0:
                print("Budget cannot be negative.")
            else:
                monthly_budget = budget

                save_expenses()
                print("Monthly budget updated and saved!")
                break

        except ValueError:
            print("Please enter a valid number.")


# VIEW BUDGET
def show_budget():
    total = sum(expense["amount"] for expense in expenses)

    print("\n--- MONTHLY BUDGET ---")
    print("Budget: $", round(monthly_budget, 2))
    print("Spent: $", round(total, 2))
    print("Remaining: $", round(monthly_budget - total, 2))

    if total > monthly_budget:
        print("Warning: You are over your budget!")
    else:
        print("You are within your budget!")


# SAVE DATA
def save_expenses():
    file = open("expenses.txt", "w")

    for expense in expenses:
        file.write(
            expense["name"] + "|" +
            str(expense["amount"]) + "|" +
            expense["category"] + "\n"
        )

    file.close()

    budget_file = open("budget.txt", "w")
    budget_file.write(str(monthly_budget))
    budget_file.close()


# LOAD DATA
def load_expenses():
    global monthly_budget

    try:
        file = open("expenses.txt", "r")

        for line in file:
            data = line.strip().split("|")

            if len(data) == 3:
                expense = {
                    "name": data[0],
                    "amount": float(data[1]),
                    "category": data[2]
                }

                expenses.append(expense)

        file.close()

    except FileNotFoundError:
        pass

    try:
        budget_file = open("budget.txt", "r")
        monthly_budget = float(budget_file.read())
        budget_file.close()

    except FileNotFoundError:
        pass


# MAIN PROGRAM
load_expenses()

while True:
    print("\n===== PYTHON EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total Spending")
    print("4. Delete Expense")
    print("5. Filter by Category")
    print("6. Most Expensive Purchase")
    print("7. Set Monthly Budget")
    print("8. View Budget")
    print("9. Save Expenses")
    print("10. Exit")

    choice = input("\nChoose an option: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        show_total()

    elif choice == "4":
        delete_expense()

    elif choice == "5":
        filter_category()

    elif choice == "6":
        most_expensive()

    elif choice == "7":
        set_budget()

    elif choice == "8":
        show_budget()

    elif choice == "9":
        save_expenses()
        print("Data saved successfully!")

    elif choice == "10":
        save_expenses()
        print("Your data has been saved. Goodbye!")
        break

    else:
        print("Invalid option. Try again.")
