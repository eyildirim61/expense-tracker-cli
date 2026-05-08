# 💰 Expense Tracker CLI

A clean command-line expense tracker built with pure Python. Track your spending by category, filter by month, and view visual summaries — all from your terminal.

## ✨ Features

- ➕ Add expenses with category tagging
- 📋 List all expenses with filters (category, month)
- 📊 Visual spending summary with bar chart
- 🗑️ Delete individual expenses
- 💾 Persistent storage via JSON
- 🧪 Unit tested

## ⚡ Quick Start

```bash
git clone https://github.com/eyildirim61/expense-tracker-cli
cd expense-tracker-cli

# No dependencies needed — pure Python!
python cli.py --help
```

## 🖥️ Usage

```bash
# Add expenses
python cli.py add 12.50 "Morning coffee" --category food
python cli.py add 45.00 "Uber to airport" --category transport
python cli.py add 9.99 "Netflix" --category entertainment

# List all expenses
python cli.py list

# Filter by category or month
python cli.py list --category food
python cli.py list --month 5

# View summary with visual breakdown
python cli.py summary
python cli.py summary --month 5

# Delete an expense by ID
python cli.py delete 2

# Clear everything
python cli.py clear
```

## 📊 Example Output

```
ID    Date         Category         Amount  Description
────────────────────────────────────────────────────────────
1     2024-05-08   food             $  12.50  Morning coffee
2     2024-05-08   transport        $  45.00  Uber to airport
3     2024-05-08   entertainment    $   9.99  Netflix
────────────────────────────────────────────────────────────
Total                               $  67.49

📊 Expense Summary — All time
────────────────────────────────────────
  Total expenses : $67.49
  Total records  : 3

  By Category:
    transport        $  45.00  ████████████████████
    food             $  12.50  █████
    entertainment    $   9.99  ████
```

## 🗂️ Categories

`food` `transport` `housing` `health` `entertainment` `shopping` `general`

## 🧪 Run Tests

```bash
pip install pytest
pytest tests/ -v
```

## 📁 Project Structure

```
expense-tracker-cli/
├── cli.py              # CLI interface (argparse)
├── expense_tracker.py  # Core logic
├── tests/
│   └── test_expense_tracker.py
└── requirements.txt
```
# expense-tracker-cli
# expense-tracker-cli
# expense-tracker-cli
