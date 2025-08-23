import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import sqlite3
import threading
import json
import os

# ==== Database Setup ====
DB_NAME = "tasks.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT
        )
    """)
    conn.commit()
    conn.close()

# ==== Main App ====
class TaskManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Personal Task Manager")
        self.tasks = []
        self.status_var = tk.StringVar()
        
        self.create_widgets()
        self.load_tasks_async()

    def create_widgets(self):
        # Toolbar
        toolbar = tk.Frame(self.root)
        tk.Button(toolbar, text="Add Task", command=self.add_task).pack(side=tk.LEFT, padx=2)
        tk.Button(toolbar, text="Edit Task", command=self.edit_task).pack(side=tk.LEFT, padx=2)
        tk.Button(toolbar, text="Delete Task", command=self.delete_task).pack(side=tk.LEFT, padx=2)
        tk.Button(toolbar, text="Import", command=self.import_tasks).pack(side=tk.LEFT, padx=2)
        tk.Button(toolbar, text="Export", command=self.export_tasks).pack(side=tk.LEFT, padx=2)
        toolbar.pack(fill=tk.X, pady=5)

        # Task List
        self.tree = ttk.Treeview(self.root, columns=("Title", "Description"), show="headings")
        self.tree.heading("Title", text="Title")
        self.tree.heading("Description", text="Description")
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        # Status Bar
        status_bar = tk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN, anchor="w")
        status_bar.pack(fill=tk.X, side=tk.BOTTOM)
        self.status_var.set("Ready")

    def add_task(self):
        self.open_task_editor()

    def edit_task(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showinfo("Edit Task", "Please select a task to edit.")
            return
        title = self.tree.item(selected[0])['values'][0]
        description = self.tree.item(selected[0])['values'][1]
        self.open_task_editor(title=title, description=description)

    def delete_task(self):
        selected = self.tree.selection()
        if not selected:
            return
        title = self.tree.item(selected[0])['values'][0]
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE title=?", (title,))
        conn.commit()
        conn.close()
        self.load_tasks_async()

    def open_task_editor(self, title="", description=""):
        editor = tk.Toplevel(self.root)
        editor.title("Edit Task" if title else "Add Task")
        tk.Label(editor, text="Title:").grid(row=0, column=0, sticky="e")
        title_entry = tk.Entry(editor, width=40)
        title_entry.insert(0, title)
        title_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(editor, text="Description:").grid(row=1, column=0, sticky="e")
        desc_entry = tk.Entry(editor, width=40)
        desc_entry.insert(0, description)
        desc_entry.grid(row=1, column=1, padx=5, pady=5)

        def save():
            new_title = title_entry.get().strip()
            new_desc = desc_entry.get().strip()
            if not new_title:
                messagebox.showwarning("Input Error", "Title cannot be empty.")
                return
            conn = sqlite3.connect(DB_NAME)
            cursor = conn.cursor()
            if title:
                cursor.execute("UPDATE tasks SET title=?, description=? WHERE title=?", 
                               (new_title, new_desc, title))
            else:
                cursor.execute("INSERT INTO tasks (title, description) VALUES (?, ?)", 
                               (new_title, new_desc))
            conn.commit()
            conn.close()
            editor.destroy()
            self.load_tasks_async()

        tk.Button(editor, text="Save", command=save).grid(row=2, column=0, columnspan=2, pady=10)

    def load_tasks_async(self):
        self.status_var.set("Loading tasks...")
        threading.Thread(target=self._load_tasks_thread, daemon=True).start()

    def _load_tasks_thread(self):
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM tasks")
        self.tasks = cursor.fetchall()
        conn.close()
        self.root.after(100, self._update_tree)

    def _update_tree(self):
        self.tree.delete(*self.tree.get_children())
        for task in self.tasks:
            self.tree.insert("", tk.END, values=(task[1], task[2]))
        self.status_var.set(f"{len(self.tasks)} task(s) loaded.")

    def import_tasks(self):
        file_path = filedialog.askopenfilename(filetypes=[
            ("JSON files", "*.json"), ("Text files", "*.txt")
        ])
        if not file_path:
            return
        try:
            with open(file_path, "r") as f:
                if file_path.endswith(".json"):
                    imported_tasks = json.load(f)
                else:
                    imported_tasks = [{"title": line.strip(), "description": ""} for line in f.readlines()]
            conn = sqlite3.connect(DB_NAME)
            cursor = conn.cursor()
            for task in imported_tasks:
                cursor.execute("INSERT INTO tasks (title, description) VALUES (?, ?)", 
                               (task["title"], task.get("description", "")))
            conn.commit()
            conn.close()
            self.load_tasks_async()
            self.status_var.set("Tasks imported successfully.")
        except Exception as e:
            messagebox.showerror("Import Error", str(e))

    def export_tasks(self):
        dir_path = filedialog.askdirectory()
        if not dir_path:
            return
        file_path = filedialog.asksaveasfilename(defaultextension=".json", initialdir=dir_path,
                                                 filetypes=[("JSON files", "*.json"), ("Text files", "*.txt")])
        if not file_path:
            return
        try:
            data = [{"title": t[1], "description": t[2]} for t in self.tasks]
            with open(file_path, "w") as f:
                if file_path.endswith(".json"):
                    json.dump(data, f, indent=4)
                else:
                    for task in data:
                        f.write(task["title"] + "\n")
            self.status_var.set("Tasks exported successfully.")
        except Exception as e:
            messagebox.showerror("Export Error", str(e))

# Run the app
if __name__ == "__main__":
    init_db()
    root = tk.Tk()
    app = TaskManagerApp(root)
    root.mainloop()
