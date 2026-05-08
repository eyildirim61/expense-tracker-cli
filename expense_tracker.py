"""
expense_tracker.py — Core logic for managing expenses.
"""

import json
import os
from datetime import datetime
from pathlib import Path

DATA_FILE = Path.home() / ".expense_tracker.json"


def _load() -> list:
    if DATA_FILE.exists():
        with open(DATA_FILE) as f:
            return json.load(f)
    return []


def _save(expenses: list) -> None:
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=2)


def add_expense(amount: float, description: str, category: str = "general") -> dict:
    expenses = _load()
    expense = {
        "id":          len(expenses) + 1,
        "date":        datetime.today().strftime("%Y-%m-%d"),
        "amount":      round(amount, 2),
        "description": description,
        "category":    category.lower(),
    }
    expenses.append(expense)
    _save(expenses)
    return expense


def list_expenses(category: str = None, month: int = None) -> list:
    expenses = _load()
    if category:
        expenses = [e for e in expenses if e["category"] == category.lower()]
    if month:
        expenses = [e for e in expenses if int(e["date"].split("-")[1]) == month]
    return expenses


def delete_expense(expense_id: int) -> bool:
    expenses = _load()
    new_list = [e for e in expenses if e["id"] != expense_id]
    if len(new_list) == len(expenses):
        return False
    _save(new_list)
    return True


def get_summary(month: int = None) -> dict:
    expenses = list_expenses(month=month)
    total = sum(e["amount"] for e in expenses)
    by_category = {}
    for e in expenses:
        by_category[e["category"]] = round(
            by_category.get(e["category"], 0) + e["amount"], 2
        )
    return {
        "total":       round(total, 2),
        "count":       len(expenses),
        "by_category": by_category,
    }


def clear_all() -> None:
    _save([])
