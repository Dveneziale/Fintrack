def pad(text, width): # adds spaces to read columns
    text = str(text)
    while len(text) < width:
        text = text + " "
    return text


# amount displayed 2 decimal places
def money(amount):
    text = str(round(amount, 2))
    if "." in text:
        parts = text.split(".")
        while len(parts[1]) < 2:
            parts[1] = parts[1] + "0"
        text = parts[0] + "." + parts[1]
    else:
        text = text + ".00"
    return "$" + text


# year goes first to compare in chronological order
def date_number(date):
    parts = date.split("/")
    return int(parts[2]) * 10000 + int(parts[0]) * 100 + int(parts[1])


#asks for number until valid one is put in
def get_number(message):
    valid = False
    while valid == False:
        text = input(message).strip()
        valid = True
        digits = 0
        decimal_points = 0
        for i in range(len(text)):
            letter = text[i]
            if letter in "0123456789":
                digits = digits + 1
            elif letter == ".":
                decimal_points = decimal_points + 1
            elif letter == "-" or letter == "+":
                if i != 0:
                    valid = False
            else:
                valid = False
        #needs at least one digit and can only have one decimal point
        if digits == 0 or decimal_points > 1:
            valid = False
        if valid == False:
            print("Enter a valid number.")
    return float(text)


def categorize_amount(amount):
    if amount < 0:
        return "Expense"
    elif amount > 0:
        return "Income or refund"
    else:
        return "Zero"


def is_over_budget(amount, limit):
    return amount > limit


class Transaction:
    def __init__(self, date, description, category, amount):
        self.date = date
        self.description = description
        self.category = category
        self.amount = amount

    def to_line(self):
        return self.date + "," + self.description + "," + self.category + "," + str(self.amount)

    def display(self):
        return pad(self.date, 14) + pad(self.description, 25) + pad(self.category, 18) + pad(money(self.amount), 15) + categorize_amount(self.amount)


class BudgetTracker:
    def __init__(self):
        self.transactions = []
        self.budget_limits = {}

    def add_from_line(self, line):
        parts = line.strip().split(",")
        transaction = Transaction(parts[0], parts[1], parts[2], float(parts[3]))
        self.transactions.append(transaction)

    def load_transactions(self, filename):
        file = open(filename, "r")
        line = file.readline()
        while line != "":
            if line.strip() != "":
                self.add_from_line(line)
            line = file.readline()
        file.close()
        print("Transactions loaded.")

    def view_transactions(self):
        print(pad("Date", 14) + pad("Description", 25) + pad("Category", 18) + pad("Amount", 15) + "Type")
        for transaction in self.transactions:
            print(transaction.display())

    def add_transaction(self):
        date = input("Date (MM/DD/YYYY): ")
        description = input("Description: ")
        category = input("Category: ")
        amount = get_number("Amount: ")
        transaction = Transaction(date, description, category, amount)
        self.transactions.append(transaction)
        print("Transaction added.")

    def category_summary(self):
        category_totals = {}
        monthly_totals = {}
        for transaction in self.transactions:
            category = transaction.category
            # Starts the totals at zero for new category
            if category not in category_totals:
                category_totals[category] = 0
                monthly_totals[category] = {}
            # negative = spent
            if transaction.amount < 0:
                spending = -transaction.amount
                category_totals[category] = category_totals[category] + spending
                parts = transaction.date.split("/")
                # same months in different years must be seperated
                month = parts[0] + "/" + parts[2]
                if month not in monthly_totals[category]:
                    monthly_totals[category][month] = 0
                monthly_totals[category][month] = monthly_totals[category][month] + spending

        report = "Category Summary\n"
        report = report + pad("Category", 20) + pad("Total spent", 18) + "Monthly limit\n"
        for category in category_totals:
            report = report + pad(category, 20) + pad(money(category_totals[category]), 18)
            if category in self.budget_limits:
                limit = self.budget_limits[category]
                report = report + money(limit) + "\n"
                # checks spending in budget limit
                for month in monthly_totals[category]:
                    spent = monthly_totals[category][month]
                    if is_over_budget(round(spent, 2), limit):
                        report = report + "  " + month + ": " + money(spent) + " *** OVER BUDGET ***\n"
                    if limit > 0:
                        percent = round(spent / limit * 100, 2)
                        report = report + "  " + month + ": " + str(percent) + "% of budget used\n"
            else:
                report = report + "No limit\n"
        return report

    # one row per category and month
    def monthly_matrix(self):
        categories = []
        monthly_matrix = []
        for transaction in self.transactions:
            if transaction.category not in categories:
                categories.append(transaction.category)
                row = []
                for month in range(12):
                    row.append(0)
                monthly_matrix.append(row)
        for transaction in self.transactions:
            # negative = spent
            if transaction.amount < 0:
                parts = transaction.date.split("/")
                # Subtracts 1 index starts at 0
                month = int(parts[0]) - 1
                for i in range(len(categories)):
                    if categories[i] == transaction.category:
                        monthly_matrix[i][month] = monthly_matrix[i][month] - transaction.amount

        report = "Monthly Spending Matrix\n"
        report = report + pad("Category", 20)
        for month in range(1, 13):
            report = report + pad(month, 12)
        report = report + "\n"
        for i in range(len(categories)):
            report = report + pad(categories[i], 20)
            for j in range(12):
                report = report + pad(money(monthly_matrix[i][j]), 12)
            report = report + "\n"
        return report

    def set_budget(self):
        category = input("Category: ")
        limit = get_number("Monthly budget limit: ")
        while limit < 0:
            print("Budget cannot be negative.")
            limit = get_number("Monthly budget limit: ")
        self.budget_limits[category] = limit
        print("Budget saved.")

    # sort by amount or date
    def sort_transactions(self, sort_type):
        for i in range(len(self.transactions)):
            for j in range(len(self.transactions) - 1 - i):
                first = self.transactions[j]
                second = self.transactions[j + 1]
                if sort_type == "amount":
                    first_value = first.amount
                    second_value = second.amount
                else:
                    first_value = date_number(first.date)
                    second_value = date_number(second.date)
                # Swaps swaps transactions that are out of order
                if first_value > second_value:
                    temp = self.transactions[j]
                    self.transactions[j] = self.transactions[j + 1]
                    self.transactions[j + 1] = temp

    def find_refund_matches(self):
        self.sort_transactions("amount")
        # one pointer at each end of list
        left = 0
        right = len(self.transactions) - 1
        found = False
        while left < right:
            purchase = self.transactions[left]
            refund = self.transactions[right]
            # stops when no pairs
            if purchase.amount >= 0 or refund.amount <= 0:
                left = right
            else:
                total = round(purchase.amount + refund.amount, 2)
                # A purchase and refund are a possible match if they cancel out
                if total == 0:
                    print("Possible refund match:")
                    print(purchase.display())
                    print(refund.display())
                    found = True
                    left = left + 1
                    right = right - 1
                # Moves the left pointer if the total is too low, otherwise moves the right pointer
                elif total < 0:
                    left = left + 1
                else:
                    right = right - 1
        if found == False:
            print("No refund matches found.")

    def find_transaction_by_date(self, date, left, right, matches):
        # Stops when no transactions left to search
        if left > right:
            return
        middle = (left + right) // 2
        middle_date = date_number(self.transactions[middle].date)
        # Searches the half of the list that could contain the date
        if date < middle_date:
            self.find_transaction_by_date(date, left, middle - 1, matches)
        elif date > middle_date:
            self.find_transaction_by_date(date, middle + 1, right, matches)
        else:
            # Checks both sides for other transactions with the same date
            self.find_transaction_by_date(date, left, middle - 1, matches)
            matches.append(self.transactions[middle])
            self.find_transaction_by_date(date, middle + 1, right, matches)

    def search_date(self):
        date = date_number(input("Date (MM/DD/YYYY): "))
        self.sort_transactions("date")
        matches = []
        self.find_transaction_by_date(date, 0, len(self.transactions) - 1, matches)
        if len(matches) == 0:
            print("No transactions found.")
        else:
            for transaction in matches:
                print(transaction.display())

    def export_report(self):
        filename = input("Report filename (example: report.txt): ")
        file = open(filename, "w")
        file.write(self.category_summary())
        file.write("\n")
        file.write(self.monthly_matrix())
        file.close()
        print("Report exported.")

    def save_session(self):
        filename = input("Save filename: ")
        file = open(filename, "w")
        # Saves the number of transactions
        file.write(str(len(self.transactions)) + "\n")
        for transaction in self.transactions:
            file.write(transaction.to_line() + "\n")
        for category in self.budget_limits:
            file.write(category + "," + str(self.budget_limits[category]) + "\n")
        file.close()
        print("Session saved.")

    def load_session(self):
        filename = input("Save filename: ")
        file = open(filename, "r")
        # Reads the transaction count before loading the saved data
        count = int(file.readline())
        self.transactions = []
        self.budget_limits = {}
        # Loads the transactions first, then the remaining lines are budgets
        for i in range(count):
            self.add_from_line(file.readline())
        line = file.readline()
        while line != "":
            if line.strip() != "":
                parts = line.strip().split(",")
                self.budget_limits[parts[0]] = float(parts[1])
            line = file.readline()
        file.close()
        print("Session loaded.")


def main():
    tracker = BudgetTracker()
    choice = ""
    # Keeps the menu running until the user quits
    while choice != "12":
        print("\nFinTrack")
        print("1. Load transactions")
        print("2. View transactions")
        print("3. Add transaction")
        print("4. Category summary")
        print("5. Monthly spending matrix")
        print("6. Set budget limit")
        print("7. Find refund matches")
        print("8. Search by date")
        print("9. Export report")
        print("10. Save session")
        print("11. Load session")
        print("12. Quit")
        choice = input("Choose an option: ")
        if choice == "1":
            filename = input("Transaction filename: ")
            tracker.load_transactions(filename)
        elif choice == "2":
            tracker.view_transactions()
        elif choice == "3":
            tracker.add_transaction()
        elif choice == "4":
            print(tracker.category_summary())
        elif choice == "5":
            print(tracker.monthly_matrix())
        elif choice == "6":
            tracker.set_budget()
        elif choice == "7":
            tracker.find_refund_matches()
        elif choice == "8":
            tracker.search_date()
        elif choice == "9":
            tracker.export_report()
        elif choice == "10":
            tracker.save_session()
        elif choice == "11":
            tracker.load_session()
        elif choice == "12":
            print("Goodbye")
        else:
            print("Invalid option.")


main()
