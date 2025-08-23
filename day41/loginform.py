import tkinter as tk

# Function to handle login
def login():
    username = username_entry.get()
    password = password_entry.get()

    if not username or not password:
        message_label.config(text="Both fields are required.", fg="red")
    elif username == "admin" and password == "password":  # Example static credentials
        message_label.config(text="Login Successful", fg="green")
    else:
        message_label.config(text="Invalid Credentials", fg="red")

# Function to clear both entry fields
def clear_fields():
    username_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)
    message_label.config(text="")  # Clear message as well

# Create main window
root = tk.Tk()
root.title("User Login Form")
root.geometry("300x220")

# Instruction label
instruction_label = tk.Label(root, text="Please enter your login credentials:")
instruction_label.pack(pady=10)

# Username label and entry
tk.Label(root, text="Username:").pack()
username_entry = tk.Entry(root)
username_entry.pack()

# Password label and entry (masked)
tk.Label(root, text="Password:").pack()
password_entry = tk.Entry(root, show="*")
password_entry.pack()

# Message label for feedback
message_label = tk.Label(root, text="", fg="red")
message_label.pack(pady=10)

# Login button
login_button = tk.Button(root, text="Login", command=login)
login_button.pack(pady=5)

# Clear button
clear_button = tk.Button(root, text="Clear", command=clear_fields)
clear_button.pack()

# Start the GUI event loop
root.mainloop()
