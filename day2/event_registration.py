import tkinter as tk
from tkinter import messagebox

# === Function to handle registration ===
def register(event=None):
    name = name_entry.get().strip()
    email = email_entry.get().strip()

    if not name or not email:
        result_label.config(text="Please enter both name and email.", fg="red")
    else:
        result_label.config(text=f"Registered: {name} ({email})", fg="green")
        name_entry.delete(0, tk.END)
        email_entry.delete(0, tk.END)

# === Main window ===
root = tk.Tk()
root.title("Event Registration App")
root.geometry("400x300")
root.resizable(False, False)

# Optional: Set icon (requires .ico file in same folder)
# root.iconbitmap("icon.ico")

# === Frame for form fields ===
form_frame = tk.Frame(root, padx=20, pady=20)
form_frame.grid(row=0, column=0)

# === Name ===
name_label = tk.Label(form_frame, text="Name:")
name_label.grid(row=0, column=0, sticky="e", pady=5)

name_entry = tk.Entry(form_frame, width=30)
name_entry.grid(row=0, column=1, pady=5)
name_entry.focus()

# === Email ===
email_label = tk.Label(form_frame, text="Email:")
email_label.grid(row=1, column=0, sticky="e", pady=5)

email_entry = tk.Entry(form_frame, width=30)
email_entry.grid(row=1, column=1, pady=5)

# === Register Button ===
register_button = tk.Button(form_frame, text="Register", command=register, width=15)
register_button.grid(row=2, column=0, columnspan=2, pady=10)

# === Result Label ===
result_label = tk.Label(root, text="", fg="green", font=("Arial", 10, "italic"))
result_label.grid(row=1, column=0)

# === Bind Enter/Return key to Register ===
root.bind("<Return>", register)

# === Run the app ===
root.mainloop()
