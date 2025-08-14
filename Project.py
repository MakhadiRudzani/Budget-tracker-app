import matplotlib.pyplot as plt
def main():
    income = 0
    expenses = {}

    print("💵 Budget Tracker App- developed by Makhadi Rudzani Junior ")

    while True:
        print("\n--- Menu ---")
        print("1. Enter Income")
        print("2. Add Expense")
        print("3. View Summary")
        print("4. Show Charts")
        print("5. Exit")
        choice = input("Choose an option (1-5): ")

        if choice == "1":
            income = float(input("Enter your income: R"))
            print(f"Income set to: R{income:.2f}")

        elif choice == "2":
            category = input("Enter expense category (e.g., 'Food'): ")
            amount = float(input(f"Enter amount for {category}: R"))
            expenses[category] = expenses.get(category, 0) + amount
            print(f"Added R{amount:.2f} to {category}.")

        elif choice == "3":
            if not income or not expenses:
                print("⚠️ Please enter income and expenses first!")
                continue

            total_expenses = sum(expenses.values())
            balance = income - total_expenses

            print("\n--- Budget Summary ---")
            print(f"Income: R{income:.2f}")
            print("Expenses:")
            for cat, amt in expenses.items():
                print(f"  {cat}: R{amt:.2f}")
            print(f"Total Expenses: R{total_expenses:.2f}")
            print(f"Remaining Balance: R{balance:.2f}")

        elif choice == "4":
            if not expenses:
                print("⚠️ No expenses to visualize!")
                continue

            # Enable interactive mode for Replit
            plt.switch_backend('agg')  # Prevents GUI errors in Replit
            plt.figure(figsize=(10, 5))
            plt.bar(expenses.keys(), expenses.values(), color='skyblue')
            plt.title("Expenses by Category")
            plt.xlabel("Category")
            plt.ylabel("Amount (R)")
            plt.xticks(rotation=45)
            plt.tight_layout()

            # Save the plot to a file and display it
            plt.savefig('expenses_bar.png')  # Save as image
            print("📊 Bar chart saved as 'expenses_bar.png' (check the files panel)")
            plt.close()

            # Pie Chart
            plt.figure(figsize=(8, 8))
            plt.pie(expenses.values(), labels=expenses.keys(), autopct="%1.1f%%", startangle=140)
            plt.title("Expense Distribution")
            plt.savefig('expenses_pie.png')  # Save as image
            print("📊 Pie chart saved as 'expenses_pie.png' (check the files panel)")
            plt.close()

        elif choice == "5":
            print("Thank you for using budget tracker app, Goodbye! 👋")
            break

        else:
            print("⚠️ Invalid choice. Please try again.")

if __name__ == "__main__":
    main()