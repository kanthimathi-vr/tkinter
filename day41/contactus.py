import tkinter as tk
from tkinter import END

def submit_form():
    name = name_entry.get().strip()
    email = email_entry.get().strip()
    message = message_text.get("1.0", END).strip()

    # Validation
    if not name or not email or not message:
        output_label.config(text="All fields are required.", fg="red")
    elif "@" not in email:
        output_label.config(text="Invalid email address.", fg="red")
    else:
        result = f"Name: {name}\nEmail: {email}\nMessage: {message}"
        output_label.config(text=result, fg="green")

def clear_form():
    name_entry.delete(0, END)
    email_entry.delete(0, END)
    message_text.delete("1.0", END)
    output_label.config(text="")  # Clear the output label

# Main window
root = tk.Tk()
root.title("Contact Us Form")
root.geometry("400x400")

# Form title
tk.Label(root, text="Contact Us", font=("Helvetica", 16)).pack(pady=10)

# Name field
tk.Label(root, text="Name:").pack()
name_entry = tk.Entry(root, width=40)
name_entry.pack()

# Email field
tk.Label(root, text="Email:").pack()
email_entry = tk.Entry(root, width=40)
email_entry.pack()

# Message field (Text widget)
tk.Label(root, text="Message:").pack()
message_text = tk.Text(root, height=5, width=40)
message_text.pack()

# Submit and Clear buttons
tk.Button(root, text="Submit", command=submit_form).pack(pady=5)
tk.Button(root, text="Clear", command=clear_form).pack()

# Output label (dynamic result message)
output_label = tk.Label(root, text="", fg="red", wraplength=350, justify="left")
output_label.pack(pady=10)

# Start GUI loop
root.mainloop()
