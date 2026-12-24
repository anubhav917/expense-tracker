import json
import os
import tkinter as tk
from tkinter import messagebox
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


def refresh_list():
    listbox.delete(0, tk.END)
    total = 0
    for e in expenses:
        listbox.insert(tk.END, f"Rs {e['amount']} | {e['category']} | {e['date']} | {e.get('note', '')}")
        total += e["amount"]
    total_label.config(text=f"Total: Rs {total:.2f}")


def add_expense():
    try:
        amount = float(amount_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Amount must be a number.")
        return
    if amount <= 0:
        messagebox.showerror("Error", "Amount must be more than 0.")
        return

    category = category_entry.get().lower().strip()
    if category == "":
        messagebox.showerror("Error", "Please enter a category.")
        return

    expenses.append({
        "amount": amount,
        "category": category,
        "date": str(date.today()),
        "note": note_entry.get().strip()
    })
    save_expenses()

    amount_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    note_entry.delete(0, tk.END)
    refresh_list()


def delete_selected():
    selection = listbox.curselection()
    if not selection:
        messagebox.showinfo("Info", "Click an expense in the list first.")
        return
    expenses.pop(selection[0])
    save_expenses()
    refresh_list()


window = tk.Tk()
window.title("Expense Tracker")

tk.Label(window, text="Amount (Rs):").grid(row=0, column=0, padx=10, pady=5, sticky="e")
amount_entry = tk.Entry(window, width=30)
amount_entry.grid(row=0, column=1, padx=10, pady=5)

tk.Label(window, text="Category:").grid(row=1, column=0, padx=10, pady=5, sticky="e")
category_entry = tk.Entry(window, width=30)
category_entry.grid(row=1, column=1, padx=10, pady=5)

tk.Label(window, text="Note:").grid(row=2, column=0, padx=10, pady=5, sticky="e")
note_entry = tk.Entry(window, width=30)
note_entry.grid(row=2, column=1, padx=10, pady=5)

tk.Button(window, text="Add Expense", command=add_expense).grid(row=3, column=0, columnspan=2, pady=10)

listbox = tk.Listbox(window, width=60, height=12)
listbox.grid(row=4, column=0, columnspan=2, padx=10, pady=5)

tk.Button(window, text="Delete Selected", command=delete_selected).grid(row=5, column=0, columnspan=2, pady=5)

total_label = tk.Label(window, text="Total: Rs 0.00", font=("Arial", 12, "bold"))
total_label.grid(row=6, column=0, columnspan=2, pady=10)

refresh_list()
window.mainloop()