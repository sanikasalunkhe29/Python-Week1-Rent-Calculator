
import csv


def get_amount(message):
    while True:
        try:
            amount = float(input(message))

            if amount < 0:
                print("Amount cannot be negative.")
                continue

            return amount

        except ValueError:
            print("Please enter a valid number.")


def main():
    print("=" * 45)
    print("          MONTHLY RENT CALCULATOR")
    print("=" * 45)

    # Get tenant details
    while True:
        try:
            count = int(input("\nEnter number of flatmates: "))

            if count <= 0:
                print("Enter at least one flatmate.")
                continue

            break

        except ValueError:
            print("Please enter a valid whole number.")

    tenants = []

    for i in range(count):
        name = input(f"Enter name of flatmate {i + 1}: ").strip()

        while not name:
            print("Name cannot be empty.")
            name = input(f"Enter name of flatmate {i + 1}: ").strip()

        tenants.append(name)

    # Collect monthly expenses
    print("\nEnter Monthly Expenses")

    expenses = {
        "House Rent": get_amount("House Rent (Rs): "),
        "Electricity Bill": get_amount("Electricity Bill (Rs): "),
        "Water Bill": get_amount("Water Bill (Rs): "),
        "Internet Bill": get_amount("Internet Bill (Rs): "),
        "Groceries": get_amount("Groceries (Rs): "),
        "Cleaning": get_amount("Cleaning Expenses (Rs): ")
    }

    # Add optional extra expenses
    while True:
        choice = input("\nAdd another shared expense? (yes/no): ").lower()

        if choice == "no":
            break

        elif choice == "yes":
            item = input("Enter expense name: ").strip()

            if not item:
                print("Expense name cannot be empty.")
                continue

            expenses[item] = expenses.get(item, 0) + get_amount(
                "Enter expense amount (Rs): "
            )

        else:
            print("Please enter yes or no.")

    # Calculate total expenses
    total_expenses = sum(expenses.values())
    per_person = total_expenses / count

    # Display expense breakdown
    print("\n" + "=" * 45)
    print("          EXPENSE BREAKDOWN")
    print("=" * 45)

    for item, amount in expenses.items():
        print(f"{item:<25} Rs. {amount:,.2f}")

    print("-" * 45)
    print(f"{'Total Expenses':<25} Rs. {total_expenses:,.2f}")

    # Display individual shares
    print("\n" + "=" * 45)
    print("          TENANT PAYMENT DETAILS")
    print("=" * 45)

    for name in tenants:
        print(f"\nTenant: {name}")

        for item, amount in expenses.items():
            share = amount / count
            print(f"{item:<25} Rs. {share:,.2f}")

        print("-" * 40)
        print(f"Total Payment: Rs. {per_person:,.2f}")

    # Export expense breakdown
    with open("expense_breakdown.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Expense", "Total Amount (Rs)"])

        for item, amount in expenses.items():
            writer.writerow([item, round(amount, 2)])

        writer.writerow(["Total Expenses", round(total_expenses, 2)])

    # Export tenant shares
    with open("tenant_shares.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Tenant Name", "Expense", "Individual Share (Rs)"])

        for name in tenants:
            for item, amount in expenses.items():
                writer.writerow([
                    name,
                    item,
                    round(amount / count, 2)
                ])

            writer.writerow([name, "Total Payment", round(per_person, 2)])

    print("\nReports exported successfully!")
    print("1. expense_breakdown.csv")
    print("2. tenant_shares.csv")


if __name__ == "__main__":
    main()
