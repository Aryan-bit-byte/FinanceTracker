import tkinter as tk


class FinanceTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("Personal Finance Tracker")
        self.root.geometry("700x550")

        self.income = 0
        self.expense = 0

        tk.Label(root, text="PERSONAL FINANCE TRACKER",
                 font=("Arial", 20, "bold")).pack(pady=15)

        # Type
        tk.Label(root, text="Transaction Type").pack()
        self.type = tk.StringVar(value="Expense")

        tk.Radiobutton(root, text="Income",
                       variable=self.type,
                       value="Income").pack()
        tk.Radiobutton(root, text="Expense",
                       variable=self.type,
                       value="Expense").pack()

        # Category
        tk.Label(root, text="Category").pack(pady=(10, 0))
        self.category = tk.Entry(root, width=30)
        self.category.pack()

        # Amount
        tk.Label(root, text="Amount").pack(pady=(10, 0))
        self.amount = tk.Entry(root, width=30)
        self.amount.pack()

        # Note
        tk.Label(root, text="Note").pack(pady=(10, 0))
        self.note = tk.Entry(root, width=30)
        self.note.pack()

        # Buttons
        tk.Button(root, text="Add Transaction",
                  command=self.add_transaction).pack(pady=10)

        tk.Button(root, text="Delete Selected",
                  command=self.delete_transaction).pack()

        # Transaction list
        tk.Label(root, text="TRANSACTIONS",
                 font=("Arial", 13, "bold")).pack(pady=10)

        self.listbox = tk.Listbox(root, width=80, height=10)
        self.listbox.pack()

        # Summary
        self.summary = tk.Label(
            root,
            text="Income: ₹0 | Expense: ₹0 | Balance: ₹0",
            font=("Arial", 12, "bold")
        )
        self.summary.pack(pady=15)

        # Clear button
        tk.Button(root, text="Clear Fields",
                  command=self.clear_fields).pack()

    def add_transaction(self):
        transaction_type = self.type.get()
        category = self.category.get()
        amount = self.amount.get()
        note = self.note.get()

        if category == "" or amount == "":
            self.summary.config(text="Please enter category and amount")
            return

        try:
            amount = float(amount)
        except:
            self.summary.config(text="Amount must be a number")
            return

        if amount <= 0:
            self.summary.config(text="Amount must be positive")
            return

        transaction = (
            transaction_type + " | " +
            category + " | ₹" +
            str(amount) + " | " +
            note
        )

        self.listbox.insert(tk.END, transaction)

        if transaction_type == "Income":
            self.income += amount
        else:
            self.expense += amount

        self.update_summary()
        self.clear_fields()

    def delete_transaction(self):
        selected = self.listbox.curselection()

        if not selected:
            self.summary.config(text="Select a transaction first")
            return

        item = self.listbox.get(selected[0])
        parts = item.split(" | ")

        transaction_type = parts[0]
        amount = float(parts[2].replace("₹", ""))

        if transaction_type == "Income":
            self.income -= amount
        else:
            self.expense -= amount

        self.listbox.delete(selected[0])
        self.update_summary()

    def update_summary(self):
        balance = self.income - self.expense

        self.summary.config(
            text="Income: ₹" + str(round(self.income, 2)) +
                 " | Expense: ₹" + str(round(self.expense, 2)) +
                 " | Balance: ₹" + str(round(balance, 2))
        )

    def clear_fields(self):
        self.category.delete(0, tk.END)
        self.amount.delete(0, tk.END)
        self.note.delete(0, tk.END)
        self.type.set("Expense")


root = tk.Tk()
app = FinanceTracker(root)
root.mainloop()