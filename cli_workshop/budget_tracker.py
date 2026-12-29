from datetime import date
import json
import os


class Expense:
    def __init__(self, amount, category, note="", spent_date=""):
        clean_category = category.strip().title()
        clean_note = note.strip()
        if clean_note == "":
            clean_note = "-"

        if spent_date == "":
            spent_date = str(date.today())

        self.amount = amount
        self.category = clean_category
        self.note = clean_note
        self.date = spent_date

    def format_row(self):
        return f"[{self.date}] {self.category} | {self.amount} MMK | {self.note}"

    def to_dict(self):
        return {
            "amount": self.amount,
            "category": self.category,
            "note": self.note,
            "date": self.date,
        }


class BudgetTracker:
    def __init__(self):
        self.expenses = []

    def add_expense(self, amount, category, note=""):
        expense = Expense(amount, category, note)
        self.expenses.append(expense)
        return expense

    def total_spent(self):
        total = 0
        for expense in self.expenses:
            total = total + expense.amount
        return total

    def filter_by_category(self, category):
        target = category.strip().lower()
        matched = []
        for expense in self.expenses:
            if expense.category.lower() == target:
                matched.append(expense)
        return matched

    def category_summary(self):
        summary = {}
        for expense in self.expenses:
            cat = expense.category
            if cat in summary:
                summary[cat] = summary[cat] + expense.amount
            else:
                summary[cat] = expense.amount
        return summary

    def save_to_file(self, filepath="expenses.json"):
        data = []
        for expense in self.expenses:
            data.append(expense.to_dict())

        with open(filepath, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2, ensure_ascii=False)

    def load_from_file(self, filepath="expenses.json"):
        # shortcut: assumes JSON file is valid, add try/except json.JSONDecodeError when teaching exceptions
        if not os.path.exists(filepath):
            return 0

        with open(filepath, "r", encoding="utf-8") as file:
            raw_list = json.load(file)

        self.expenses = []
        for item in raw_list:
            expense = Expense(
                item["amount"],
                item["category"],
                item["note"],
                item["date"],
            )
            self.expenses.append(expense)

        return len(self.expenses)


def read_amount():
    while True:
        raw = input("Amount (MMK): ")
        raw = raw.strip().replace(",", "")
        if raw.isdigit():
            amount = int(raw)
            if amount > 0:
                return amount
            else:
                print("  ! Amount must be > 0 MMK.")
        else:
            print("  ! Numbers only (e.g. 3500).")


def read_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value != "":
            return value
        else:
            print("  ! Field cannot be empty.")


def print_expenses(expenses):
    if len(expenses) == 0:
        print("  No expenses found.")
    else:
        number = 1
        for expense in expenses:
            print(f"  {number}. {expense.format_row()}")
            number = number + 1


def print_summary(tracker):
    summary = tracker.category_summary()
    if len(summary) == 0:
        print("  No expenses found.")
    else:
        print("-- Spending Summary --")
        for category, total in summary.items():
            print(f"  {category}: {total} MMK")
        print(f"  TOTAL: {tracker.total_spent()} MMK")


def run_cli():
    tracker = BudgetTracker()
    loaded = tracker.load_from_file()
    print("=== Personal Budget Tracker (MMK) ===")
    print(f"Loaded {loaded} expense(s) from expenses.json.")

    while True:
        print("\n1. Add | 2. View | 3. Filter | 4. Summary | 5. Exit")
        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            amount = read_amount()
            category = read_non_empty("Category (Food/Transport/Study): ")
            note = input("Note (optional): ").strip()
            expense = tracker.add_expense(amount, category, note)
            print(f"  + Saved: {expense.format_row()}")
        elif choice == "2":
            print_expenses(tracker.expenses)
        elif choice == "3":
            category = read_non_empty("Filter category: ")
            print_expenses(tracker.filter_by_category(category))
        elif choice == "4":
            print_summary(tracker)
        elif choice == "5":
            tracker.save_to_file()
            print(f"Saved {len(tracker.expenses)} expense(s) to expenses.json. Goodbye!")
            break
        else:
            print("  ! Invalid choice. Enter 1 to 5.")


if __name__ == "__main__":
    run_cli()
