import tkinter as tk
from tkinter import ttk, filedialog, messagebox, simpledialog
import csv
import datetime

# App window
root = tk.Tk()
root.title("Personal Expense Tracker")
root.geometry("800x500")

# === Global Data ===
categories = ["Food", "Transport", "Bills"]
transactions = []

# === Functions ===

def add_transaction():
    category = category_var.get()
    desc = desc_entry.get()
    amount = amount_entry.get()
    date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if not desc or not amount:
        messagebox.showwarning("Input Error", "Please enter both description and amount.")
        return

    try:
        amount = float(amount)
    except ValueError:
        messagebox.showwarning("Invalid Input", "Amount must be a number.")
        return

    transactions.append((date, category, desc, amount))
    update_transaction_list()
    update_summary()
    clear_form()

def delete_transaction():
    selected = transaction_list.selection()
    if not selected:
        return

    confirm = messagebox.askyesno("Delete", "Are you sure you want to delete the selected transaction(s)?")
    if confirm:
        for i in selected:
            index = int(transaction_list.index(i))
            transactions.pop(index)
        update_transaction_list()
        update_summary()

def export_transactions():
    file_path = filedialog.asksaveasfilename(defaultextension=".csv",
                                             filetypes=[("CSV Files", "*.csv"), ("Text Files", "*.txt")])
    if file_path:
        with open(file_path, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["Date", "Category", "Description", "Amount"])
            writer.writerows(transactions)
        messagebox.showinfo("Export", "Transactions exported successfully!")

def clear_all():
    global transactions
    if messagebox.askyesno("Clear", "Clear all transactions?"):
        transactions = []
        update_transaction_list()
        update_summary()

def show_about():
    messagebox.showinfo("About", "Personal Expense Tracker v1.0\nBuilt with Tkinter")

def add_category_dialog():
    new_cat = simpledialog.askstring("Add Category", "Enter new category name:")
    if new_cat and new_cat not in categories:
        categories.append(new_cat)
        update_category_list()
        category_var.set(new_cat)

def update_transaction_list():
    transaction_list.delete(*transaction_list.get_children())
    for i, (date, cat, desc, amt) in enumerate(transactions):
        transaction_list.insert("", "end", iid=i, values=(date, cat, desc, f"{amt:.2f}"))

def update_summary():
    total = sum(t[3] for t in transactions)
    summary_label.config(text=f"Total Expenses: ₹{total:.2f}")

def clear_form():
    desc_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)

def update_category_list():
    category_list.delete(0, tk.END)
    for cat in categories:
        category_list.insert(tk.END, cat)
    category_combo["values"] = categories

def on_category_select(event):
    selected = category_list.curselection()
    if selected:
        selected_cat = category_list.get(selected[0])
        category_var.set(selected_cat)

# === MENU ===

menu_bar = tk.Menu(root)

# File Menu
file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="Export", command=export_transactions)
menu_bar.add_cascade(label="File", menu=file_menu)

# Edit Menu
edit_menu = tk.Menu(menu_bar, tearoff=0)
edit_menu.add_command(label="Clear", command=clear_all)
menu_bar.add_cascade(label="Edit", menu=edit_menu)

# Help Menu
help_menu = tk.Menu(menu_bar, tearoff=0)
help_menu.add_command(label="About", command=show_about)
menu_bar.add_cascade(label="Help", menu=help_menu)

root.config(menu=menu_bar)

# === TOOLBAR ===

toolbar = tk.Frame(root, bd=1, relief=tk.RAISED)
add_btn = tk.Button(toolbar, text="Add", command=add_transaction)
add_btn.pack(side=tk.LEFT, padx=2, pady=2)

del_btn = tk.Button(toolbar, text="Delete", command=delete_transaction)
del_btn.pack(side=tk.LEFT, padx=2, pady=2)

cat_btn = tk.Button(toolbar, text="Add Category", command=add_category_dialog)
cat_btn.pack(side=tk.LEFT, padx=2, pady=2)

toolbar.pack(side=tk.TOP, fill=tk.X)

# === TOP FORM ===

form_frame = tk.Frame(root, bd=2, relief=tk.GROOVE, padx=10, pady=10)
form_frame.pack(side=tk.TOP, fill=tk.X)

tk.Label(form_frame, text="Category:").grid(row=0, column=0, sticky="w")
category_var = tk.StringVar(value=categories[0])
category_combo = ttk.Combobox(form_frame, textvariable=category_var, values=categories, state="readonly")
category_combo.grid(row=0, column=1)

tk.Label(form_frame, text="Description:").grid(row=0, column=2, sticky="w", padx=5)
desc_entry = tk.Entry(form_frame, width=30)
desc_entry.grid(row=0, column=3)

tk.Label(form_frame, text="Amount (₹):").grid(row=0, column=4, sticky="w", padx=5)
amount_entry = tk.Entry(form_frame, width=10)
amount_entry.grid(row=0, column=5)

# === PANED WINDOW ===

paned = tk.PanedWindow(root, orient=tk.HORIZONTAL)
paned.pack(fill=tk.BOTH, expand=1)

# Left: Categories
left_frame = tk.Frame(paned)
tk.Label(left_frame, text="Categories", font=("Arial", 10, "bold")).pack()
category_list = tk.Listbox(left_frame, height=15)
category_list.pack(fill=tk.BOTH, expand=True)
category_list.bind('<<ListboxSelect>>', on_category_select)
update_category_list()

paned.add(left_frame, minsize=150)

# Right: Transactions List
right_frame = tk.Frame(paned)

columns = ("Date", "Category", "Description", "Amount")
transaction_list = ttk.Treeview(right_frame, columns=columns, show="headings")
for col in columns:
    transaction_list.heading(col, text=col)
    transaction_list.column(col, stretch=True)

transaction_list.pack(fill=tk.BOTH, expand=True)
paned.add(right_frame)

# === SUMMARY (BOTTOM) ===
summary_frame = tk.Frame(root, bd=1, relief=tk.SUNKEN)
summary_frame.pack(fill=tk.X, side=tk.BOTTOM)

summary_label = tk.Label(summary_frame, text="Total Expenses: ₹0.00", anchor="e")
summary_label.pack(fill=tk.X)

# Start app
root.mainloop()
