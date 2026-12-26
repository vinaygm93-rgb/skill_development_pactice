expenses = []

def add_expense():
    name = input("Expense name: ")
    category = input("Category: ")
    amount = float(input("Amount: "))

    if amount <= 0:
        print("Amount must  be postive.")
        return
    expense = {
    "name": name,
    "category": category,
    "amount": amount
    }

    expenses.append(expense)
    print("Expense added.")

def show_expenses():

    if not expenses:
        print("No expenses recorded.")
        return

    print("\n" + "=" * 60)
    print("              EXPENSES")
    print("=" * 60)

    for index, expense in enumerate(expenses,start=1):
        print(
            f"{index}."
            f"{expense['name']}   |"
            f"{expense['category']} |"
            f"{expense['amount']:.2f}"
        )



def calculator_total():
    total = 0
    for expense in expenses:
        total += expense["amount"]
    
    return total

def calculate_average():

    if not expenses:
        return 0
    return calculator_total()/len(expenses)

def largest_expense():
    if not expenses:
        return None
    return max(expenses,key=lambda expense: expense['amount'])

def category_summary():
    summary = {}
    
    for expense in expenses:
        category = expense["category"]
        amount =expense["amount"]

        if category not in summary:
            summary[category] = 0
            summary[category] += amount

        return summary

def show_summary():

    total = calculator_total()
    average = calculate_average()
    largest = largest_expense()
    summary = category_summary()

    print("\n" + "=" * 60)
    print("              SUMMARY")
    print("=" * 60)

    print(f"Total spending  : ₹{total:.2f}")
    print(f"Average expense : ₹{average:.2f} ")

    if largest:
        print(
            f"Largest expense : "
            f"{largest['name']} - "
            f"₹{largest['amount']:.2f}"
        )

    print("\nBy category:")

    for category , amount in summary.items():
        print(f"{category}: ₹{amount:.2f}")


while True:
    print("\n" + "=" *60)
    print("            EXPENSE MANAGER")
    print("=" * 60)

    print("1. add expense")
    print("2. show espenses")        
    print("3. show summary")
    print("4. exit")

    choice = int(input("Choose: "))

    if choice == 1:
      add_expense()

    elif choice == 2:
     show_expenses()

    elif choice == 3:
        show_summary()

    elif choice == 4:
        print("Goodbye")
        break
    else:
        print("invailed choice")          