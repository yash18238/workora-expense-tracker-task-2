# Expense Tracker

A menu-driven Python expense tracker that stores expenses in CSV files, calculates spending totals by category and month, and imports messy CSV data while reporting invalid and duplicate rows.

**Built for:** Workora Python Development — Task 2: Expense Tracker with CSV Files.

## Features

- Add expenses with date, category, amount, and note.
- Save expenses automatically in `expenses.csv`.
- Load previously saved expenses when the application starts.
- Display the latest 10 expenses.
- Calculate spending totals by category and month.
- Display each category's and month's share of total spending.
- Accept different date formats and amount formats, including Rs and commas.
- Correct common category misspellings.
- Import messy CSV files and report skipped rows with reasons.
- Prevent duplicate expenses from being imported again.

## Technologies Used

- Python 3.10+
- CSV module
- Datetime module
- Python standard library

No external packages are required.

## How to Run

1. Install Python 3.10 or newer.
2. Open the project folder in VS Code.
3. Open the terminal inside the project folder.
4. Run the application:

```bash
python tracker.py
```

5. Select an option from the menu:

| Option | Function |
|---|---|
| 1 | Add an expense |
| 2 | Show the last 10 expenses |
| 3 | Totals by category |
| 4 | Totals by month |
| 5 | Import a messy CSV file |
| 0 | Quit |

To import the provided practice CSV file, select option **5** and enter:

```text
data/python_expenses_messy_v1.csv
```

## How I Tested It

I ran the provided automated checker:

```bash
python check.py
```

**Result: 15 out of 15 checks passed.**

I also manually tested the application by:

- Adding a Food expense of Rs 250 with the note "Lunch".
- Displaying the saved expense.
- Checking category-wise and month-wise totals.
- Importing the provided messy CSV file.
- Importing the same file again to verify duplicate protection.

## CSV Import Results

The provided practice file contained 237 rows.

| Result | Rows |
|---|---:|
| Successfully imported | 217 |
| Blank amounts | 11 |
| Invalid amounts (N/A) | 5 |
| Duplicate records | 4 |
| Total skipped | 20 |

The 217 imported expenses added up to **Rs 236,905**.

On importing the same file again, the application imported zero new expenses and correctly identified the valid records as already present.

## Screenshots

### 1. Add Expense
![Add Expense](screenshots/01-add-expense.png)

Successfully adding and saving a new expense.

### 2. Show Expenses
![Show Expenses](screenshots/02-show-expenses.png)

Displaying the saved expense records.

### 3. Category Totals
![Category Totals](screenshots/03-category-totals.png)

Displaying spending totals by category.

### 4. Monthly Totals
![Monthly Totals](screenshots/04-monthly-totals.png)

Displaying monthly spending summaries.

### 5. CSV Import
![CSV Import](screenshots/05-csv-import.png)

Successfully importing 217 valid expenses and reporting 20 skipped rows.

### 6. Duplicate Import
![Duplicate Import](screenshots/06-duplicate-import.png)

Verifying that importing the same CSV file again does not create duplicate records.

## What I Learned

Through this project, I learned how to work with CSV files, validate user input, handle dates and amounts, and organise Python functions. The most interesting part was cleaning messy CSV data and detecting duplicate records during import. This project improved my understanding of file handling, data validation, and practical Python programming.

---

**Project:** Workora Python Development — Task 2  
**Status:** Completed — 15/15 automated checks passed.