import tkinter as tk
from tkinter import ttk, filedialog, messagebox, simpledialog
import csv

# ========== Main Window ==========
root = tk.Tk()
root.title("Student Information Manager")
root.geometry("800x500")

# ========== Global Data ==========
students = []  # List of dictionaries

# ========== Functions ==========

def update_student_list():
    student_tree.delete(*student_tree.get_children())
    for i, student in enumerate(students):
        student_tree.insert("", "end", iid=i, values=(student["ID"], student["Name"], student["Class"]))

def clear_form():
    id_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    class_entry.delete(0, tk.END)

def add_student():
    sid = id_entry.get().strip()
    name = name_entry.get().strip()
    sclass = class_entry.get().strip()

    if not (sid and name and sclass):
        messagebox.showwarning("Input Error", "Please fill all fields.")
        return

    students.append({"ID": sid, "Name": name, "Class": sclass})
    update_student_list()
    clear_form()

def remove_student():
    selected = student_tree.selection()
    if not selected:
        return
    if messagebox.askyesno("Confirm", "Delete selected student(s)?"):
        for item in selected:
            index = int(item)
            students.pop(index)
        update_student_list()
        student_details_text.config(state='normal')
        student_details_text.delete("1.0", tk.END)
        student_details_text.config(state='disabled')

def open_file():
    path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
    if not path:
        return
    students.clear()
    with open(path, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            students.append({"ID": row["ID"], "Name": row["Name"], "Class": row["Class"]})
    update_student_list()

def save_file():
    path = filedialog.asksaveasfilename(defaultextension=".csv",
                                        filetypes=[("CSV files", "*.csv")])
    if not path:
        return
    with open(path, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=["ID", "Name", "Class"])
        writer.writeheader()
        writer.writerows(students)
    messagebox.showinfo("Saved", "Student records saved.")

def show_about():
    messagebox.showinfo("About", "Student Information Manager v1.0\nBuilt with Tkinter")

def show_details(event):
    selected = student_tree.selection()
    if not selected:
        return
    student = students[int(selected[0])]
    detail = f"ID: {student['ID']}\nName: {student['Name']}\nClass: {student['Class']}"
    student_details_text.config(state='normal')
    student_details_text.delete("1.0", tk.END)
    student_details_text.insert(tk.END, detail)
    student_details_text.config(state='disabled')

def edit_student_dialog():
    selected = student_tree.selection()
    if not selected:
        return
    index = int(selected[0])
    student = students[index]

    def save_changes():
        students[index]["ID"] = id_var.get()
        students[index]["Name"] = name_var.get()
        students[index]["Class"] = class_var.get()
        update_student_list()
        top.destroy()

    top = tk.Toplevel(root)
    top.title("Edit Student")
    top.grab_set()
    tk.Label(top, text="ID").grid(row=0, column=0)
    tk.Label(top, text="Name").grid(row=1, column=0)
    tk.Label(top, text="Class").grid(row=2, column=0)

    id_var = tk.StringVar(value=student["ID"])
    name_var = tk.StringVar(value=student["Name"])
    class_var = tk.StringVar(value=student["Class"])

    tk.Entry(top, textvariable=id_var).grid(row=0, column=1)
    tk.Entry(top, textvariable=name_var).grid(row=1, column=1)
    tk.Entry(top, textvariable=class_var).grid(row=2, column=1)

    tk.Button(top, text="Save", command=save_changes).grid(row=3, column=0, columnspan=2, pady=5)

# ========== Menus ==========
menu_bar = tk.Menu(root)

# File menu
file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
menu_bar.add_cascade(label="File", menu=file_menu)

# Edit menu
edit_menu = tk.Menu(menu_bar, tearoff=0)
edit_menu.add_command(label="Add Student", command=add_student)
edit_menu.add_command(label="Delete Student", command=remove_student)
edit_menu.add_command(label="Edit Student", command=edit_student_dialog)
menu_bar.add_cascade(label="Edit", menu=edit_menu)

# Help menu
help_menu = tk.Menu(menu_bar, tearoff=0)
help_menu.add_command(label="About", command=show_about)
menu_bar.add_cascade(label="Help", menu=help_menu)

root.config(menu=menu_bar)

# ========== Toolbar ==========
toolbar = tk.Frame(root, bd=1, relief=tk.RAISED)
tk.Button(toolbar, text="Add Student", command=add_student).pack(side=tk.LEFT, padx=4, pady=2)
tk.Button(toolbar, text="Remove Student", command=remove_student).pack(side=tk.LEFT, padx=4, pady=2)
tk.Button(toolbar, text="Edit", command=edit_student_dialog).pack(side=tk.LEFT, padx=4, pady=2)
toolbar.pack(side=tk.TOP, fill=tk.X)

# ========== Form Frame ==========
form_frame = tk.Frame(root, pady=5)
form_frame.pack(side=tk.TOP, fill=tk.X)

tk.Label(form_frame, text="ID").grid(row=0, column=0, padx=5)
id_entry = tk.Entry(form_frame, width=10)
id_entry.grid(row=0, column=1, padx=5)

tk.Label(form_frame, text="Name").grid(row=0, column=2, padx=5)
name_entry = tk.Entry(form_frame, width=20)
name_entry.grid(row=0, column=3, padx=5)

tk.Label(form_frame, text="Class").grid(row=0, column=4, padx=5)
class_entry = tk.Entry(form_frame, width=10)
class_entry.grid(row=0, column=5, padx=5)

# ========== PanedWindow ==========
paned = tk.PanedWindow(root, orient=tk.HORIZONTAL)
paned.pack(fill=tk.BOTH, expand=True)

# Left: Student list
list_frame = tk.Frame(paned)
columns = ("ID", "Name", "Class")
student_tree = ttk.Treeview(list_frame, columns=columns, show="headings")
for col in columns:
    student_tree.heading(col, text=col)
student_tree.pack(fill=tk.BOTH, expand=True)
student_tree.bind("<<TreeviewSelect>>", show_details)
paned.add(list_frame, minsize=350)

# Right: Student detail view
detail_frame = tk.Frame(paned)
tk.Label(detail_frame, text="Student Details", font=("Arial", 12, "bold")).pack()
student_details_text = tk.Text(detail_frame, height=10, state='disabled')
student_details_text.pack(fill=tk.BOTH, expand=True)
paned.add(detail_frame)

# ========== Run App ==========
root.mainloop()
