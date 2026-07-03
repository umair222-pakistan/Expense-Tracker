import tkinter as tk
from tkinter import messagebox
import ttkbootstrap as tb
from ttkbootstrap.constants import *


class AdvancedExpenseTracker(tb.Window):
    def __init__(self):
        super().__init__(themename="superhero")  # 'superhero', 'flatly', or 'darkly' are great choices
        self.title("Pro Expense Manager 2026")
        self.geometry("500x600")
        self.expenses = []

        # --- Header ---
        header = tb.Label(self, text="Daily Finance Tracker", font=("Helvetica", 20, "bold"),
                          bootstyle="inverse-primary")
        header.pack(fill=X, pady=10, padx=10)

        # --- Input Section ---
        # --- Input Section ---
        # Removed 'padding=15' and added external padding via pack() below
        input_frame = tb.LabelFrame(self, text="New Entry")
        input_frame.pack(fill=X, pady=20, padx=20)  # Apply spacing here instead

        self.amount_entry = tb.Entry(input_frame, font=("Helvetica", 12))
        self.amount_entry.pack(side=LEFT, fill=X, expand=True, padx=5)

        tb.Button(input_frame, text="Add", command=self.add_expense, bootstyle="success").pack(side=RIGHT, padx=5)

        # --- Display Section ---
        # 1. Define columns with IDs
        self.tree = tb.Treeview(self, columns=("ID", "Amount"), show="headings")

        # 2. Configure headings and column widths
        self.tree.heading("ID", text="No.")
        self.tree.column("ID", width=50, anchor="center")  # Centered

        self.tree.heading("Amount", text="Amount ($)")
        self.tree.column("Amount", width=150, anchor="e")  # Right-aligned for money

        self.tree.pack(fill=BOTH, expand=True, padx=20, pady=10)


    def add_expense(self):
        try:
            amt = float(self.amount_entry.get())
            self.expenses.append(amt)
            self.amount_entry.delete(0, END)
            self.refresh_table()
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid numerical amount.")

    def refresh_table(self):
        # Clear existing
        for item in self.tree.get_children():
            self.tree.delete(item)
        # Repopulate
        for i, amt in enumerate(self.expenses, 1):
            self.tree.insert("", END, values=(i, f"{amt:.2f}"))

        # Update Summary
        total = sum(self.expenses)
        avg = total / len(self.expenses) if self.expenses else 0
        self.summary_label.config(text=f"Total: ${total:.2f} | Avg: ${avg:.2f}")

    def clear_expenses(self):
        if messagebox.askyesno("Confirm", "Delete all expense data?"):
            self.expenses.clear()
            self.refresh_table()


if __name__ == "__main__":
    app = AdvancedExpenseTracker()
    app.mainloop()