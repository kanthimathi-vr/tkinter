import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import sqlite3
import threading
import csv

DB_NAME = "support_tickets.db"

# ================= Initialize DB =================
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            issue TEXT NOT NULL,
            priority TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# ================= Main App =================
class SupportTicketApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Customer Support Ticket System")
        self.status_var = tk.StringVar()

        self.create_widgets()
        self.load_tickets_async()

    def create_widgets(self):
        # ---- Form ----
        form_frame = tk.LabelFrame(self.root, text="Submit New Ticket")
        form_frame.pack(fill=tk.X, padx=10, pady=5)

        tk.Label(form_frame, text="Name:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.name_entry = tk.Entry(form_frame)
        self.name_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Issue:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.issue_entry = tk.Entry(form_frame)
        self.issue_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Priority:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.priority_combo = ttk.Combobox(form_frame, values=["Low", "Medium", "High"], state="readonly")
        self.priority_combo.grid(row=2, column=1, padx=5, pady=5)
        self.priority_combo.current(0)

        tk.Button(form_frame, text="Submit Ticket", command=self.submit_ticket).grid(row=3, column=0, columnspan=2, pady=10)

        # ---- Ticket List ----
        list_frame = tk.LabelFrame(self.root, text="All Tickets")
        list_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        self.tree = ttk.Treeview(list_frame, columns=("Name", "Issue", "Priority"), show="headings")
        for col in ("Name", "Issue", "Priority"):
            self.tree.heading(col, text=col)
        self.tree.pack(fill=tk.BOTH, expand=True)

        # ---- Buttons ----
        button_frame = tk.Frame(self.root)
        button_frame.pack(fill=tk.X, padx=10)

        tk.Button(button_frame, text="Export Tickets", command=self.export_tickets).pack(side=tk.LEFT, padx=5, pady=5)
        tk.Button(button_frame, text="Import Tickets", command=self.import_tickets).pack(side=tk.LEFT, padx=5, pady=5)

        # ---- Status Bar ----
        status_bar = tk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN, anchor="w")
        status_bar.pack(fill=tk.X, side=tk.BOTTOM)
        self.status_var.set("Ready")

    # ================= Submit Ticket =================
    def submit_ticket(self):
        name = self.name_entry.get().strip()
        issue = self.issue_entry.get().strip()
        priority = self.priority_combo.get()

        if not name or not issue:
            messagebox.showwarning("Validation Error", "Name and Issue are required.")
            return

        try:
            conn = sqlite3.connect(DB_NAME)
            cursor = conn.cursor()
            cursor.execute("INSERT INTO tickets (name, issue, priority) VALUES (?, ?, ?)", (name, issue, priority))
            conn.commit()
            conn.close()

            self.name_entry.delete(0, tk.END)
            self.issue_entry.delete(0, tk.END)
            self.priority_combo.current(0)

            messagebox.showinfo("Success", "Ticket submitted successfully.")
            self.load_tickets_async()
        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    # ================= Load Tickets =================
    def load_tickets_async(self):
        self.status_var.set("Loading tickets...")
        threading.Thread(target=self._load_tickets_thread, daemon=True).start()

    def _load_tickets_thread(self):
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("SELECT name, issue, priority FROM tickets")
        records = cursor.fetchall()
        conn.close()
        self.root.after(100, lambda: self._update_tree(records))

    def _update_tree(self, records):
        self.tree.delete(*self.tree.get_children())
        for row in records:
            self.tree.insert("", tk.END, values=row)
        self.status_var.set(f"{len(records)} ticket(s) loaded.")

    # ================= Export Tickets =================
    def export_tickets(self):
        path = filedialog.asksaveasfilename(defaultextension=".csv",
                                            filetypes=[("CSV files", "*.csv")])
        if not path:
            return
        try:
            conn = sqlite3.connect(DB_NAME)
            cursor = conn.cursor()
            cursor.execute("SELECT name, issue, priority FROM tickets")
            records = cursor.fetchall()
            conn.close()

            with open(path, "w", newline='') as f:
                writer = csv.writer(f)
                writer.writerow(["Name", "Issue", "Priority"])
                writer.writerows(records)

            messagebox.showinfo("Exported", f"Tickets exported to:\n{path}")
        except Exception as e:
            messagebox.showerror("Export Error", str(e))

    # ================= Import Tickets =================
    def import_tickets(self):
        path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
        if not path:
            return
        try:
            with open(path, newline='') as f:
                reader = csv.DictReader(f)
                conn = sqlite3.connect(DB_NAME)
                cursor = conn.cursor()
                for row in reader:
                    cursor.execute("INSERT INTO tickets (name, issue, priority) VALUES (?, ?, ?)", 
                                   (row["Name"], row["Issue"], row["Priority"]))
                conn.commit()
                conn.close()
            messagebox.showinfo("Imported", f"Tickets imported from:\n{path}")
            self.load_tickets_async()
        except Exception as e:
            messagebox.showerror("Import Error", str(e))

# ================= Run App =================
if __name__ == "__main__":
    init_db()
    root = tk.Tk()
    app = SupportTicketApp(root)
    root.mainloop()
