import pandas as pd
import matplotlib.pyplot as plt
import json
import os
from datetime import date

FILE = "expenses.json"
BUDGET_FILE = "budget.json"

def load_expenses():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

def save_expenses():
    with open(FILE, "w") as f:
        json.dump(expenses, f)

expenses = load_expenses()

def add_expense():
    while True:
        try:
            amount = float(input("Amount (₹): "))
            if amount <= 0:
                print("Amount must be more than 0.")
                continue
            break
        except:
            print("Please enter a number, like 50 or 99.5")

    category = input("Category (food/travel/study/other): ").lower().strip()
    note = input("Note (press Enter to skip): ").strip()

    expense = {
        "amount": amount,
        "category": category,
        "date": str(date.today()),
        "note": note
    }
    expenses.append(expense)
    save_expenses()
    check_budget()
    print("Expense added!")
   

def view_expenses():
    if len(expenses) == 0:
        print("No expenses yet!")
    else:
        for i, e in enumerate(expenses, start=1):
                        print(i, ".", e["amount"], "|", e["category"], "|", e["date"], "|", e.get("note", ""))

def show_total():
    total = 0
    for e in expenses:
        total += e["amount"]
    print("Total spent: ₹", total)

def category_totals():
    if len(expenses) == 0:
        print("No expenses yet!")
    else:
        totals = {}
        for e in expenses:
            cat = e["category"]
            if cat in totals:
                totals[cat] = totals[cat] + e["amount"]
            else:
                totals[cat] = e["amount"]
        for cat, amount in totals.items():
            print(cat, ": ₹", amount)   

def show_chart():
    if len(expenses) == 0:
        print("No expenses yet!")
        return

    totals = {}
    for e in expenses:
        cat = e["category"]
        if cat in totals:
            totals[cat] = totals[cat] + e["amount"]
        else:
            totals[cat] = e["amount"]

    plt.bar(totals.keys(), totals.values())
    plt.title("Spending by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount (Rs)")
    plt.show()  


def show_insights():
    if len(expenses) == 0:
        print("No expenses yet!")
        return

    df = pd.DataFrame(expenses)
    total = df["amount"].sum()
    by_category = df.groupby("category")["amount"].sum()

    top_category = by_category.idxmax()
    top_percent = by_category.max() / total * 100
    biggest = df.loc[df["amount"].idxmax()]
    average = df["amount"].mean()

    print("\n--- Your Spending Insights ---")
    print(f"Total spent: Rs {total:.2f}")
    print(f"Top category: {top_category} ({top_percent:.1f}% of your spending)")
    print(f"Biggest expense: Rs {biggest['amount']:.2f} on {biggest['category']} ({biggest['date']})")
    print(f"Average per expense: Rs {average:.2f}")    

def delete_expense():
    if len(expenses) == 0:
        print("No expenses yet!")
        return

    view_expenses()
    try:
        num = int(input("Number to delete (0 to cancel): "))
    except:
        print("Please type a number.")
        return

    if num == 0:
        return
    if num < 1 or num > len(expenses):
        print("No expense with that number.")
        return

    removed = expenses.pop(num - 1)
    save_expenses()
    print("Deleted:", removed["amount"], removed["category"])  

def load_budget():
    if os.path.exists(BUDGET_FILE):
        with open(BUDGET_FILE, "r") as f:
            return json.load(f)["budget"]
    return 0

def month_total():
    this_month = str(date.today())[:7]
    total = 0
    for e in expenses:
        if e["date"].startswith(this_month):
            total += e["amount"]
    return total

def check_budget():
    budget = load_budget()
    if budget == 0:
        return
    spent = month_total()
    percent = spent / budget * 100
    if spent > budget:
        print(f"WARNING: You are over budget! Spent Rs {spent:.2f} of Rs {budget:.2f}")
    elif percent >= 80:
        print(f"Careful: you have used {percent:.0f}% of your budget (Rs {spent:.2f} of Rs {budget:.2f})")

def set_budget():
    try:
        new_budget = float(input("Monthly budget (Rs): "))
    except:
        print("Please type a number.")
        return
    with open(BUDGET_FILE, "w") as f:
        json.dump({"budget": new_budget}, f)
    print(f"Budget set to Rs {new_budget:.2f}")
    print(f"Spent this month so far: Rs {month_total():.2f}")


def filter_by_category():
    if len(expenses) == 0:
        print("No expenses yet!")
        return

    cat = input("Which category? ").lower().strip()
    found = False
    for i, e in enumerate(expenses, start=1):
        if e["category"] == cat:
            print(i, ".", e["amount"], "|", e["category"], "|", e["date"], "|", e.get("note", ""))
            found = True

    if not found:
        print("No expenses in that category.")

def search_by_month():
    if len(expenses) == 0:
        print("No expenses yet!")
        return

    month = input("Month to search (like 2026-12): ").strip()
    total = 0
    found = False
    for i, e in enumerate(expenses, start=1):
        if e["date"].startswith(month):
            print(i, ".", e["amount"], "|", e["category"], "|", e["date"], "|", e.get("note", ""))
            total += e["amount"]
            found = True

    if found:
        print(f"Total for {month}: Rs {total:.2f}")
    else:
        print("No expenses found for that month.")

def edit_expense():
    if len(expenses) == 0:
        print("No expenses yet!")
        return

    view_expenses()
    try:
        num = int(input("Number to edit (0 to cancel): "))
    except:
        print("Please type a number.")
        return

    if num == 0:
        return
    if num < 1 or num > len(expenses):
        print("No expense with that number.")
        return

    e = expenses[num - 1]

    new_amount = input(f"New amount (Enter to keep {e['amount']}): ").strip()
    if new_amount != "":
        try:
            value = float(new_amount)
            if value <= 0:
                print("Amount must be more than 0. Amount not changed.")
            else:
                e["amount"] = value
        except:
            print("That was not a number. Amount not changed.")

    new_cat = input(f"New category (Enter to keep {e['category']}): ").lower().strip()
    if new_cat != "":
        e["category"] = new_cat

    new_note = input(f"New note (Enter to keep '{e.get('note', '')}'): ").strip()
    if new_note != "":
        e["note"] = new_note

    save_expenses()
    print("Expense updated!")

def export_csv():
    if len(expenses) == 0:
        print("No expenses yet!")
        return

    df = pd.DataFrame(expenses)
    df.to_csv("expenses.csv", index=False)
    print("Saved! Look for expenses.csv in your project folder.")

def show_trend():
    if len(expenses) == 0:
        print("No expenses yet!")
        return

    df = pd.DataFrame(expenses)
    df["date"] = pd.to_datetime(df["date"])
    daily = df.groupby("date")["amount"].sum()

    plt.plot(daily.index, daily.values, marker="o")
    plt.title("Spending Over Time")
    plt.xlabel("Date")
    plt.ylabel("Amount (Rs)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


while True:
    print("\n1. Add expense")
    print("2. View expenses")
    print("3. Show total")
    print("4. Category totals")
    print("5. Show chart")
    print("6. Show insights")
    print("7. Delete expense")
    print("8. Set monthly budget")
    print("9. Filter by category")
    print("10. Search by month")
    print("11. Edit expense")
    print("12. Export to CSV")
    print("13. Show spending trend")
    print("0. Exit")
    choice = input("Choose: ")


    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        show_total()
    elif choice == "4":
        category_totals()
    elif choice == "5":
        show_chart()
    elif choice == "6":
        show_insights()
    elif choice == "7":
        delete_expense()
    elif choice == "8":
        set_budget()
    elif choice == "9":
        filter_by_category()
    elif choice == "10":
        search_by_month()
    elif choice == "11":
        edit_expense()
    elif choice == "12":
        export_csv()
    elif choice == "13":
        show_trend()
    elif choice == "0":
        print("Bye!")
        break
    else:
         print("Invalid choice")