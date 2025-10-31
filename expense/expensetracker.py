# expense/expensetracker.py
import uuid
import json
import os

class ExpenseTracker:
    def __init__(self, data_file="models/expenses.json"):
        self.data_file = data_file
        self.expenses = self.load_expenses()

    def add_expense(self, amount, category, description=""):
        expense = {
            "id": str(uuid.uuid4()),
            "data": {
                "amount": amount,
                "category": category,
                "description": description
            }
        }
        self.expenses.append(expense)
        self.save_expenses()

    def get_total_expenses(self):
        return sum(expense["data"]["amount"] for expense in self.expenses)

    def get_expenses_by_category(self, category):
        """Get expenses filtered by category."""
        return [expense for expense in self.expenses if expense["data"]["category"] == category]

    def get_expenses_by_id(self, id):
        """Get expense(s) by their unique ID."""
        return [expense for expense in self.expenses if expense["id"] == id]

    # --- JSON persistence methods ---
    def save_expenses(self):
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True) # Ensure dir exists
        with open(self.data_file, "w", encoding="utf-8") as file:
            json.dump(self.expenses, file, indent=4, ensure_ascii=False)
            print(f"Expenses saved to {self.data_file}")

    def load_expenses(self):
        if not os.path.exists(self.data_file):
            return []
        try:
            with open(self.data_file, "r", encoding="utf-8") as file:
                content = file.read().strip()
                if not content:
                    return []
                return json.loads(content)
        except (json.JSONDecodeError, ValueError):
            # Invalid or empty JSON, gracefully return empty list
            return []
