
# . . Installment 6 . .

def print_banner():
    """Display the expense tracker banner."""
    print("=" * 40)
    print("\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)
    print("\nWelcome! This is your personal expense tracker.\n")


def print_menu():
    """Display the main menu."""
    print("\nMAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")


def print_footer(name):
    """Display the program footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Jenalyn Myka Ferrer | Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Calculate tax based on the subtotal."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return a message based on the expense amount."""
    if amount > 200:
        return "  Huge expense - are you sure?"
    elif amount > 100:
        return "  Big expense."
    elif amount > 50:
        return "  Moderate expense."
    else:
        return "  Small expense."


def add_expense(expenses):
    """Add an expense to the expenses list."""
    item = input("Item? ").strip().replace(",", "")
    amount = float(input("Amount? ").strip().replace(",", ""))
    category = input("Category? ").strip().lower()

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    print(size_message(amount))


def show_expenses(expenses):
    """Display all recorded expenses."""
    if not expenses:
        print("  No expenses yet.")
    else:
        for number, expense in enumerate(expenses, start=1):
            print(
                f"  {number}. {expense['item']} "
                f"({expense['category']}): "
                f"${expense['amount']:.2f}"
            )


def show_total(expenses, tax_percent, budget):
    """Display total expenses and budget information."""
    subtotal = sum(expense["amount"] for expense in expenses)
    count = len(expenses)

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total
    over_budget = total > budget

    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal:.2f}")
    print(f"  Tax ({tax_percent:.1f}%):\t${tax:.2f}")
    print(f"  Grand total:\t${total:.2f}")

    if over_budget:
        print(f"  Over budget by ${total - budget:.2f}!")
    elif total > budget * 0.9:
        print(f"  Careful: only ${left:.2f} left.")
    else:
        print(f"  Within budget. ${left:.2f} left.")


def main():
    """Run the expense tracker program."""
    expenses = []

    print_banner()

    name = input("What's your name? ").strip().title()
    tax_percent = float(input("Tax rate %? ").strip().replace(",", ""))
    budget = float(input("Your budget? ").strip().replace(",", ""))

    print(f"Welcome, {name}!")

    choice = ""

    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            show_expenses(expenses)

        elif choice == "3":
            show_total(expenses, tax_percent, budget)

        elif choice == "4":
            print_footer(name)

        else:
            print("  Please choose 1, 2, 3 or 4.")


main()
