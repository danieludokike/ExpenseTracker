from expense.expensetracker import ExpenseTracker

def main():
    tracker = ExpenseTracker()

    tracker.add_expense(50, "Food", "Lunch")
    tracker.add_expense(20, "Transport", "Bus fare")

    print("All expenses:", tracker.expenses)
    print("Total:", tracker.get_total_expenses())
    print("Food expenses:", tracker.get_expenses_by_category("Food"))

if __name__ == "__main__":
    main()
