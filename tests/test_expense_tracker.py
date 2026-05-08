import pytest
import json
from pathlib import Path
from unittest.mock import patch

# Point DATA_FILE to a temp location during tests
TEST_DATA = Path("/tmp/test_expenses.json")

import expense_tracker
expense_tracker.DATA_FILE = TEST_DATA


def setup_function():
    if TEST_DATA.exists():
        TEST_DATA.unlink()


def test_add_expense():
    e = expense_tracker.add_expense(25.50, "Lunch", "food")
    assert e["amount"] == 25.50
    assert e["description"] == "Lunch"
    assert e["category"] == "food"
    assert e["id"] == 1


def test_add_multiple_expenses():
    expense_tracker.add_expense(10.0, "Coffee", "food")
    expense_tracker.add_expense(50.0, "Uber", "transport")
    expenses = expense_tracker.list_expenses()
    assert len(expenses) == 2


def test_list_by_category():
    expense_tracker.add_expense(10.0, "Coffee", "food")
    expense_tracker.add_expense(50.0, "Uber", "transport")
    food = expense_tracker.list_expenses(category="food")
    assert len(food) == 1
    assert food[0]["category"] == "food"


def test_delete_expense():
    expense_tracker.add_expense(20.0, "Pizza", "food")
    result = expense_tracker.delete_expense(1)
    assert result is True
    assert expense_tracker.list_expenses() == []


def test_delete_nonexistent():
    result = expense_tracker.delete_expense(999)
    assert result is False


def test_summary():
    expense_tracker.add_expense(30.0, "Groceries", "food")
    expense_tracker.add_expense(20.0, "Bus", "transport")
    s = expense_tracker.get_summary()
    assert s["total"] == 50.0
    assert s["count"] == 2
    assert "food" in s["by_category"]


def test_clear_all():
    expense_tracker.add_expense(10.0, "Test", "general")
    expense_tracker.clear_all()
    assert expense_tracker.list_expenses() == []
