import pandas as pd
import matplotlib.pyplot as plt
import json
import os
from datetime import date

FILE = "expenses.json"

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
    expense = {
        "amount": amount,
        "category": category,
        "date": str(date.today())
    }
    expenses.append(expense)
    save_expenses()
    print("Expense added!")
   

def view_expenses():
    if len(expenses) == 0:
        print("No expenses yet!")
    else:
        for i, e in enumerate(expenses, start=1):
            print(i, ".", e["amount"], "|", e["category"], "|", e["date"])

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

while True:
    print("\n1. Add expense")
    print("2. View expenses")
    print("3. Show total")
    print("4. Category totals")
    print("5. Show chart")
    print("6. Show insights")
    print("7. Exit")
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
        print("Bye!")
        break
    else:
         print("Invalid choice")