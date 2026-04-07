import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="SAIsaran3#",  # put your password
    database="expense_db"
)

cursor = conn.cursor()

cursor.execute("SELECT * FROM expenses")

for row in cursor.fetchall():
    print(row)
    
cursor.execute("""
SELECT u.name, e.amount, e.category
FROM users u
JOIN expenses e ON u.user_id = e.user_id
""")

for row in cursor.fetchall():
    print(row)
    
def add_expense():
    user_id = int(input("Enter user ID: "))
    amount = float(input("Enter amount: "))
    category = input("Enter category (Food/Travel/etc): ")
    description = input("Enter description: ")
    date = input("Enter date (YYYY-MM-DD): ")

    query = """
    INSERT INTO expenses (user_id, amount, category, description, date)
    VALUES (%s, %s, %s, %s, %s)
    """

    values = (user_id, amount, category, description, date)

    cursor.execute(query, values)
    conn.commit()

    print("✅ Expense added successfully!")
add_expense()

# ---------------- VIEW EXPENSES ----------------
def view_expenses():
    user_id = int(input("Enter user ID: "))

    query = """
    SELECT u.name, e.amount, e.category, e.description, e.date
    FROM users u
    JOIN expenses e ON u.user_id = e.user_id
    WHERE u.user_id = %s
    """

    cursor.execute(query, (user_id,))
    data = cursor.fetchall()

    print("\n--- Your Expenses ---")
    for row in data:
        print(row)

    return data


# ---------------- FILTER BY CATEGORY ----------------
def filter_by_category(data):
    category = input("Enter category to filter: ")
    result = list(filter(lambda x: x[2] == category, data))

    print("\nFiltered (Category):")
    for r in result:
        print(r)


# ---------------- FILTER BY DATE ----------------
def filter_by_date(data):
    date = input("Enter date (YYYY-MM-DD): ")
    result = [x for x in data if str(x[4]) == date]

    print("\nFiltered (Date):")
    for r in result:
        print(r)


# ---------------- TOTAL EXPENSE ----------------
from functools import reduce

def total_expense(data):
    amounts = list(map(lambda x: x[1], data))
    total = reduce(lambda a, b: a + b, amounts, 0)

    print("\nTotal Expense:", total)


# ---------------- CATEGORY WISE ----------------
def category_wise(data):
    categories = {x[2] for x in data}

    result = {
        cat: sum([x[1] for x in data if x[2] == cat])
        for cat in categories
    }

    print("\nCategory-wise Spending:")
    for k, v in result.items():
        print(k, ":", v)


# ---------------- HIGHEST EXPENSE ----------------
def highest_expense(data):
    highest = reduce(lambda x, y: x if x[1] > y[1] else y, data)
    print("\nHighest Expense:", highest)


# ---------------- SMART INSIGHT ----------------
def smart_insight(data):
    categories = {x[2] for x in data}

    result = {
        cat: sum([x[1] for x in data if x[2] == cat])
        for cat in categories
    }

    max_cat = max(result, key=result.get)

    print(f"\n⚠️ You are spending too much on {max_cat}!")


# ---------------- MENU ----------------
while True:
    print("\n====== EXPENSE MANAGER ======")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Filter by Category")
    print("4. Filter by Date")
    print("5. Total Expense")
    print("6. Category-wise")
    print("7. Highest Expense")
    print("8. Smart Insight")
    print("9. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        data = view_expenses()

    elif choice == "3":
        filter_by_category(data)

    elif choice == "4":
        filter_by_date(data)

    elif choice == "5":
        total_expense(data)

    elif choice == "6":
        category_wise(data)

    elif choice == "7":
        highest_expense(data)

    elif choice == "8":
        smart_insight(data)

    elif choice == "9":
        print("Exiting...")
        break

    else:
        print("Invalid choice")