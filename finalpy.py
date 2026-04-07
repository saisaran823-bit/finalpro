import mysql.connector
from abc import ABC, abstractmethod
from functools import reduce

# ---------------- DATABASE CONNECTION ----------------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="SAIsaran3#",
    database="expense_db"
)
cursor = conn.cursor()


# ---------------- ABSTRACT CLASS ----------------
class BaseSystem(ABC):
    @abstractmethod
    def show_menu(self):
        pass


# ---------------- USER CLASS ----------------
class User(BaseSystem):
    def __init__(self, name):
        self.__name = name   # encapsulation

    def create_user(self):
        query = "INSERT INTO users (name) VALUES (%s)"
        cursor.execute(query, (self.__name,))
        conn.commit()
        print("✅ User created successfully!")

    def show_menu(self):
        print("User Menu")


# ---------------- EXPENSE CLASS ----------------
class Expense(User):
    def __init__(self, name):
        super().__init__(name)

    def show_menu(self):  # method overriding
        print("Expense Menu")

    def add_expense(self):
        user_id = int(input("Enter user ID: "))
        amount = float(input("Enter amount: "))
        category = input("Enter category: ").capitalize()
        description = input("Enter description: ").capitalize()
        date = input("Enter date (YYYY-MM-DD): ")

        query = """
        INSERT INTO expenses (user_id, amount, category, description, date)
        VALUES (%s, %s, %s, %s, %s)
        """
        cursor.execute(query, (user_id, amount, category, description, date))
        conn.commit()
        print("✅ Expense added!")

    def view_expenses(self):
        user_id = int(input("Enter user ID: "))

        query = """
        SELECT u.name, e.amount, e.category, e.description, e.date
        FROM users u
        JOIN expenses e ON u.user_id = e.user_id
        WHERE u.user_id = %s
        """
        cursor.execute(query, (user_id,))
        data = cursor.fetchall()

        if not data:
            print("No data found")
            return []

        print("\n--- Expenses ---")
        for row in data:
            print(row)

        return data


# ---------------- FILTER ----------------
def filter_by_category(data):
    category = input("Enter category: ").lower()
    result = list(filter(lambda x: x[2].lower() == category, data))

    print("\nFiltered:")
    for r in result:
        print(r)


def filter_by_date(data):
    date = input("Enter date (YYYY-MM-DD): ")
    result = [x for x in data if str(x[4]) == date]

    print("\nFiltered:")
    for r in result:
        print(r)


# ---------------- TOTAL ----------------
def total_expense(data):
    amounts = list(map(lambda x: x[1], data))
    total = reduce(lambda a, b: a + b, amounts, 0)
    print("Total Expense:", total)


# ---------------- CATEGORY WISE ----------------
def category_wise(data):
    categories = {x[2] for x in data}
    result = {cat: sum([x[1] for x in data if x[2] == cat]) for cat in categories}

    for k, v in result.items():
        print(k, ":", v)


# ---------------- HIGHEST ----------------
def highest_expense(data):
    highest = reduce(lambda x, y: x if x[1] > y[1] else y, data)
    print("Highest Expense:", highest)


# ---------------- MONTHLY REPORT ----------------
def monthly_report(data):
    report = {}
    for x in data:
        month = x[4].strftime("%Y-%m")
        report[month] = report.get(month, 0) + x[1]

    print("\nMonthly Report:")
    for k, v in report.items():
        print(k, ":", v)


# ---------------- SMART INSIGHT ----------------
def smart_insight(data):
    categories = {x[2] for x in data}
    result = {cat: sum([x[1] for x in data if x[2] == cat]) for cat in categories}
    max_cat = max(result, key=result.get)

    print(f"⚠️ You are spending too much on {max_cat}!")


# ---------------- UPDATE ----------------
def update_expense():
    exp_id = int(input("Enter expense ID: "))
    amount = float(input("Enter new amount: "))

    query = "UPDATE expenses SET amount=%s WHERE exp_id=%s"
    cursor.execute(query, (amount, exp_id))
    conn.commit()
    print("Updated successfully!")


# ---------------- DELETE ----------------
def delete_expense():
    exp_id = int(input("Enter expense ID: "))

    query = "DELETE FROM expenses WHERE exp_id=%s"
    cursor.execute(query, (exp_id,))
    conn.commit()
    print("Deleted successfully!")


# ---------------- MAIN ----------------
exp = Expense("Sai")

while True:
    print("\n====== EXPENSE MANAGER ======")
    print("1. Add User")
    print("2. Add Expense")
    print("3. View Expenses")
    print("4. Filter by Category")
    print("5. Filter by Date")
    print("6. Total Expense")
    print("7. Category-wise")
    print("8. Highest Expense")
    print("9. Monthly Report")
    print("10. Smart Insight")
    print("11. Update Expense")
    print("12. Delete Expense")
    print("13. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter name: ")
        user = User(name)
        user.create_user()

    elif choice == "2":
        exp.add_expense()

    elif choice == "3":
        data = exp.view_expenses()

    elif choice == "4":
        filter_by_category(data)

    elif choice == "5":
        filter_by_date(data)

    elif choice == "6":
        total_expense(data)

    elif choice == "7":
        category_wise(data)

    elif choice == "8":
        highest_expense(data)

    elif choice == "9":
        monthly_report(data)

    elif choice == "10":
        smart_insight(data)

    elif choice == "11":
        update_expense()

    elif choice == "12":
        delete_expense()

    elif choice == "13":
        print("Exiting...")
        break

    else:
        print("Invalid choice")