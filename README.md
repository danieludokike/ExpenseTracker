# Personal Expense Tracker (Python)

A simple, beginner-friendly **Expense Tracker** built with **pure Python** — no external installations required.  
It allows you to **add, view, and categorize your expenses**, with data automatically saved to a **JSON file** for persistence.


## Project Structure

ExpenseTracker/
    main.py
    expense/
        expensetracker.py
    models/
        expenses.json


## Features

    Add new expenses with amount, category, and description  
    View total expenses  
    Filter expenses by category  
    Automatically saves expenses in a JSON file  
    Lightweight — **no installation needed**  
    Uses only Python’s built-in libraries (`uuid`, `json`, `os`)


## How It Works

- When you run the program, it creates a `models/expenses.json` file (if not present).  
- Each expense is stored with a **unique ID** using the `uuid` module.  
- Data is automatically saved and loaded across sessions.  


## Example Usage

**main.py**
```python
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

Sample Output
All expenses: [
  {'id': 'ab12cd...', 'data': {'amount': 50, 'category': 'Food', 'description': 'Lunch'}},
  {'id': 'ef34gh...', 'data': {'amount': 20, 'category': 'Transport', 'description': 'Bus fare'}}
]
Total: 70
Food expenses: [{'id': 'ab12cd...', 'data': {'amount': 50, 'category': 'Food', 'description': 'Lunch'}}]Data Storage Sample

expenses.json
[
    {
        "id": "f94b23cd-bf0a-4c5f-bd0d-18e01cc9b5ef",
        "data": {
            "amount": 50,
            "category": "Food",
            "description": "Lunch"
        }
    },
    {
        "id": "d12a99ef-cc22-4a71-badd-6c1ac8c18a22",
        "data": {
            "amount": 20,
            "category": "Transport",
            "description": "Bus fare"
        }
    }
]

Requirements
Python 3.7 or higher

Run the Project
# Step 1: Navigate to the project folder
cd ExpenseTracker

# Step 2: Run the program
python main.py