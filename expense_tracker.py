def delete_expense():
    if not expenses:
        print("No expenses to delete.")
        return

    for number, expense in enumerate(expenses, start=1):
        print(f"{number}. {expense['description']}")

    choice = input("Expense number to delete: ")
    if not choice.isdigit():
        print("Invalid expense number.")
        return

    index = int(choice) - 1
    if 0 <= index < len(expenses):
        removed = expenses.pop(index)
        print(f"Deleted: {removed['description']}")
    else:
        print("Invalid expense number.")
def show_average():
    if not expenses:
        print("No expenses recorded.")
        return
    total = sum(expense["amount"] for expense in expenses)
    average = total / len(expenses)
    print(f"Average expense: {average:.2f}")
def main():
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add an expense")
        print("2. View expenses")
        print("3. Show total")
        print("4. Exit")
        print("5. Delete an expense")
        print("6. Show average")
        choice = input("Choose an option: ")
        if choice == "1":
            add_expense()
        elif choice == "2":
            show_expenses()
        elif choice == "3":
            show_total()
        elif choice == "4":
            print("Goodbye!")
            break
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            show_average()
        else:
            print("Invalid option.") 
            expenses = []

def add_expense():
    name = input("Expense name: ")
    amount = float(input("Amount: "))
    expenses.append({"name": name, "amount": amount})
    print("Expense added.")

def view_expenses():
    if not expenses:
        print("No expenses recorded.")
    else:
        for i, exp in enumerate(expenses, start=1):
            print(f"{i}. {exp['name']}: ${exp['amount']:.2f}")

def show_total():
    total = sum(exp["amount"] for exp in expenses)
    print(f"Total expenses: ${total:.2f}")

def delete_expense():
    view_expenses()
    if expenses:
        idx = int(input("Enter expense number to delete: ")) - 1
        if 0 <= idx < len(expenses):
            removed = expenses.pop(idx)
            print(f"Deleted {removed['name']}.")
        else:
            print("Invalid number.")

def show_average():
    if not expenses:
        print("No expenses recorded.")
    else:
        avg = sum(exp["amount"] for exp in expenses) / len(expenses)
        print(f"Average expense: ${avg:.2f}")

def main():
    while True:
        print("\n===== PERSONAL BUDGET MANAGER =====")        
        print("1. Add an expense")
        print("2. View expenses")
        print("3. Show total")
        print("4. Exit")
        print("5. Delete an expense")
        print("6. Show average")
        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_total()
        elif choice == "4":
            print("Goodbye!")
            break
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            show_average()
        else:
            print("Invalid choice.")

if __name__ == "__main__":
<<<<<<< HEAD
    main()
 print ("\n===== SMART EXPENSE TRACKER ====") 

=======
    main()
>>>>>>> feature-title-b
