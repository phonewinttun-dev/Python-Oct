import os

from budget_tracker import BudgetTracker, Expense


def test_slice_1_expense():
    e1 = Expense(3500, " food ", "Iced Coffee", "2026-12-21")
    assert e1.category == "Food"
    assert e1.amount == 3500
    assert e1.note == "Iced Coffee"
    assert e1.format_row() == "[2026-12-21] Food | 3500 MMK | Iced Coffee"

    e2 = Expense(5000, "Transport", "", "2026-12-21")
    assert e2.note == "-"
    assert e2.format_row() == "[2026-12-21] Transport | 5000 MMK | -"

    print("Slice 1 ALL TESTS PASSED!")


def test_slice_2_tracker():
    tracker = BudgetTracker()
    assert tracker.total_spent() == 0

    tracker.add_expense(3500, "food", "Coffee")
    tracker.add_expense(5000, "Transport", "Grab")
    tracker.add_expense(4500, " FOOD ", "Lunch")

    assert tracker.total_spent() == 13000
    assert len(tracker.filter_by_category("food")) == 2
    assert len(tracker.filter_by_category("FOOD")) == 2
    assert tracker.filter_by_category("Travel") == []
    assert tracker.category_summary() == {
        "Food": 8000,
        "Transport": 5000,
    }

    print("Slice 2 ALL TESTS PASSED!")


def test_slice_4_persistence():
    test_file = "test_expenses.json"
    if os.path.exists(test_file):
        os.remove(test_file)

    # Missing file returns 0
    tracker = BudgetTracker()
    assert tracker.load_from_file(test_file) == 0

    # Save expenses (including Burmese text)
    tracker.add_expense(3500, "food", "ကော်ဖီ")
    tracker.add_expense(5000, "Transport", "Grab")
    tracker.save_to_file(test_file)

    # Reload into a new tracker
    reloaded = BudgetTracker()
    assert reloaded.load_from_file(test_file) == 2
    assert reloaded.total_spent() == 8500
    first_expense = reloaded.expenses[0]
    assert first_expense.note == "ကော်ဖီ"

    os.remove(test_file)
    print("Slice 4 ALL TESTS PASSED!")


if __name__ == "__main__":
    test_slice_1_expense()
    test_slice_2_tracker()
    test_slice_4_persistence()
    print("ALL TESTS PASSED!")
