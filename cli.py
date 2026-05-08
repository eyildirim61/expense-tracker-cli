#!/usr/bin/env python3
"""
cli.py — Command-line interface for Expense Tracker.

Usage:
    python cli.py add 25.50 "Lunch" --category food
    python cli.py list
    python cli.py list --category food
    python cli.py list --month 5
    python cli.py summary
    python cli.py summary --month 5
    python cli.py delete 3
"""

import argparse
import sys
from expense_tracker import add_expense, list_expenses, delete_expense, get_summary, clear_all

# ANSI colors
GREEN  = "\033[92m"
YELLOW = "\033[93m"
RED    = "\033[91m"
CYAN   = "\033[96m"
BOLD   = "\033[1m"
RESET  = "\033[0m"

CATEGORIES = ["food", "transport", "housing", "health", "entertainment", "shopping", "general"]


def print_table(expenses: list) -> None:
    if not expenses:
        print(f"{YELLOW}No expenses found.{RESET}")
        return

    print(f"\n{BOLD}{'ID':<5} {'Date':<12} {'Category':<15} {'Amount':>10}  Description{RESET}")
    print("─" * 60)
    for e in expenses:
        print(f"{e['id']:<5} {e['date']:<12} {e['category']:<15} {GREEN}${e['amount']:>9.2f}{RESET}  {e['description']}")
    print("─" * 60)
    total = sum(e["amount"] for e in expenses)
    print(f"{BOLD}{'Total':<34} {GREEN}${total:>9.2f}{RESET}")


def cmd_add(args) -> None:
    if args.amount <= 0:
        print(f"{RED}Error: Amount must be positive.{RESET}")
        sys.exit(1)
    if args.category not in CATEGORIES:
        print(f"{RED}Invalid category. Choose from: {', '.join(CATEGORIES)}{RESET}")
        sys.exit(1)

    expense = add_expense(args.amount, args.description, args.category)
    print(f"{GREEN}✓ Added:{RESET} #{expense['id']} — {expense['description']} "
          f"(${expense['amount']:.2f}) [{expense['category']}] on {expense['date']}")


def cmd_list(args) -> None:
    expenses = list_expenses(
        category=args.category,
        month=args.month,
    )
    print_table(expenses)


def cmd_summary(args) -> None:
    summary = get_summary(month=args.month)
    label   = f"Month {args.month}" if args.month else "All time"

    print(f"\n{BOLD}{CYAN}📊 Expense Summary — {label}{RESET}")
    print("─" * 40)
    print(f"  Total expenses : {GREEN}${summary['total']:.2f}{RESET}")
    print(f"  Total records  : {summary['count']}")
    if summary["by_category"]:
        print(f"\n{BOLD}  By Category:{RESET}")
        for cat, amt in sorted(summary["by_category"].items(), key=lambda x: -x[1]):
            bar = "█" * int(amt / max(summary["by_category"].values()) * 20)
            print(f"    {cat:<15} {GREEN}${amt:>8.2f}{RESET}  {CYAN}{bar}{RESET}")
    print()


def cmd_delete(args) -> None:
    success = delete_expense(args.id)
    if success:
        print(f"{GREEN}✓ Deleted expense #{args.id}{RESET}")
    else:
        print(f"{RED}Expense #{args.id} not found.{RESET}")


def cmd_clear(args) -> None:
    confirm = input(f"{YELLOW}Are you sure you want to delete ALL expenses? (yes/no): {RESET}")
    if confirm.lower() == "yes":
        clear_all()
        print(f"{GREEN}✓ All expenses cleared.{RESET}")
    else:
        print("Aborted.")


def main():
    parser = argparse.ArgumentParser(
        description="💰 Expense Tracker CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python cli.py add 12.50 "Coffee" --category food
  python cli.py add 45.00 "Uber" --category transport
  python cli.py list
  python cli.py list --category food
  python cli.py list --month 5
  python cli.py summary
  python cli.py summary --month 5
  python cli.py delete 2
        """
    )

    subparsers = parser.add_subparsers(dest="command")

    # add
    p_add = subparsers.add_parser("add", help="Add a new expense")
    p_add.add_argument("amount",      type=float, help="Amount spent")
    p_add.add_argument("description", type=str,   help="Description")
    p_add.add_argument("--category",  type=str,   default="general",
                       choices=CATEGORIES, help="Category (default: general)")

    # list
    p_list = subparsers.add_parser("list", help="List expenses")
    p_list.add_argument("--category", type=str, help="Filter by category")
    p_list.add_argument("--month",    type=int, help="Filter by month (1-12)")

    # summary
    p_sum = subparsers.add_parser("summary", help="Show spending summary")
    p_sum.add_argument("--month", type=int, help="Summarize a specific month")

    # delete
    p_del = subparsers.add_parser("delete", help="Delete an expense by ID")
    p_del.add_argument("id", type=int, help="Expense ID")

    # clear
    subparsers.add_parser("clear", help="Delete all expenses")

    args = parser.parse_args()

    commands = {
        "add":     cmd_add,
        "list":    cmd_list,
        "summary": cmd_summary,
        "delete":  cmd_delete,
        "clear":   cmd_clear,
    }

    if args.command in commands:
        commands[args.command](args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
