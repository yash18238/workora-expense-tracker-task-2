
"""expenses.py: reading, checking, saving and adding up expenses."""

from __future__ import annotations

import csv
import math
from datetime import datetime
from pathlib import Path

FIELDS = ['date', 'category', 'amount', 'note']

CATEGORIES = [
    'Bills', 'Entertainment', 'Food', 'Groceries',
    'Health', 'Rent', 'Shopping', 'Travel'
]

CATEGORY_FIXES = {
    'bill': 'Bills', 'utilities': 'Bills',
    'entertainmnt': 'Entertainment',
    'fod': 'Food',
    'grocery': 'Groceries', 'grocries': 'Groceries',
    'medical': 'Health',
    'shoping': 'Shopping',
    'transport': 'Travel', 'travl': 'Travel',
}

DATE_FORMATS = ['%Y-%m-%d', '%d/%m/%Y', '%d %b %Y']


# TODO 1: Read and validate an amount

def parse_amount(text: str) -> float:
    raw = text.strip() if isinstance(text, str) else ""

    if not raw:
        raise ValueError("amount is blank")

    cleaned = raw.replace(",", "").strip()
    upper = cleaned.upper()

    for prefix in ("INR", "RS.", "RS", "₹"):
        if upper.startswith(prefix):
            cleaned = cleaned[len(prefix):].strip()
            break

    if not cleaned:
        raise ValueError("amount is blank")

    try:
        amount = float(cleaned)
    except ValueError:
        raise ValueError(f"amount '{raw}' is not a number") from None

    if not math.isfinite(amount) or amount <= 0:
        raise ValueError("amount must be more than 0")

    return amount


# TODO 2: Read and validate a date

def parse_date(text: str) -> str:
    raw = text.strip() if isinstance(text, str) else ""

    for fmt in DATE_FORMATS:
        try:
            parsed = datetime.strptime(raw, fmt)
            return parsed.strftime("%Y-%m-%d")
        except ValueError:
            continue

    raise ValueError(f"date '{raw}' is not a date in a known format")


# TODO 3: Clean a category name

def clean_category(text: str) -> str:
    raw = text.strip() if isinstance(text, str) else ""
    key = raw.lower()

    for category in CATEGORIES:
        if key == category.lower():
            return category

    corrected = CATEGORY_FIXES.get(key)

    if corrected in CATEGORIES:
        return corrected

    raise ValueError(f"category '{raw}' is not one of the categories")


# Provided helper: validate and clean one expense row

def check_row(row: dict) -> dict:
    return {
        'date': parse_date(row.get('date')),
        'category': clean_category(row.get('category')),
        'amount': parse_amount(row.get('amount')),
        'note': (row.get('note') or '').strip()
    }


# Provided helper: identify duplicate expenses

def copy_key(expense: dict) -> tuple:
    return (
        expense['date'],
        expense['category'],
        round(expense['amount'], 2),
        expense['note'].lower()
    )


# TODO 4: Save one expense

def save_expense(path: Path, expense: dict):
    is_new_file = not path.exists() or path.stat().st_size == 0

    with path.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)

        if is_new_file:
            writer.writeheader()

        row = {field: expense[field] for field in FIELDS}
        row['amount'] = f"{float(expense['amount']):.2f}"

        writer.writerow(row)


# TODO 4: Load expenses

def load_expenses(path: Path) -> list[dict]:
    if not path.exists():
        return []

    with path.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        saved_expenses = []

        for row in reader:
            row['amount'] = float(row['amount'])
            saved_expenses.append(row)

    return saved_expenses


# TODO 5: Calculate totals by category

def totals_by_category(expenses: list[dict]) -> dict[str, float]:
    totals = {}

    for expense in expenses:
        category = expense['category']
        amount = float(expense['amount'])

        totals[category] = totals.get(category, 0.0) + amount

    return {
        category: round(total, 2)
        for category, total in sorted(
            totals.items(),
            key=lambda item: item[1],
            reverse=True
        )
    }


# TODO 5: Calculate totals by month

def totals_by_month(expenses: list[dict]) -> dict[str, float]:
    totals = {}

    for expense in expenses:
        month = expense['date'][:7]
        amount = float(expense['amount'])

        totals[month] = totals.get(month, 0.0) + amount

    return {
        month: round(totals[month], 2)
        for month in sorted(totals)
    }


# TODO 6: Import messy CSV data


def import_rows(
    path: Path,
    existing: list[dict]
) -> tuple[list[dict], list[tuple[int, str]]]:
    """Read a messy CSV file and return (new, skipped)."""

    new = []
    skipped = []

    existing_keys = {copy_key(expense) for expense in existing}
    seen_keys = set()

    with path.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            line_number = reader.line_num

            try:
                expense = check_row(row)
            except ValueError as err:
                skipped.append((line_number, str(err)))
                continue

            key = copy_key(expense)

            if key in existing_keys:
                skipped.append((line_number, "already in the expenses file"))
                continue

            if key in seen_keys:
                skipped.append((line_number, "copy of an earlier row"))
                continue

            seen_keys.add(key)
            new.append(expense)

    return new, skipped
