

FinTrack tracks spending and budgets in Python. It uses classes, dictionaries, a 2D list, two pointers for refunds, and recursive binary search for dates.

HOW TO RUN

Install Python 3. Open the project folder in a terminal and run python FinalProject.py. Choose 1 and enter transactions.txt.

MENU

1. Load transactions
2. View transactions
3. Add a transaction and check the amount
4. View spending and budget warnings
5. View spending by month
6. Set a monthly budget
7. Find matching refunds
8. Search by date
9. Export a report
10. Save transactions and budgets
11. Load a saved session
12. Quit

FILE FORMATTING

MM/DD/YYYY,description,category,amount

One transaction per line, no header. Negative amounts are expenses. Positive amounts are income or refunds.

LIMITS

Dates and filenames must be correct. Categories are case-sensitive. Descriptions and categories cannot contain commas. Loading twice adds duplicates. Refunds do not reduce spending totals. The matrix combines years. Saving is manual.

TESTING SCREENSHOTS

Loading and viewing transactions

screenshot 1

Setting a budget and viewing spending

2

Monthly spending

3

Finding refunds

4

Searching by date

5

Saving and loading

6

Exporting a report

7

Quitting
8
