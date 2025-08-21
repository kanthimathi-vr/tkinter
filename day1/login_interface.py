import tkinter as tk
from tkinter import messagebox

# Create the main window
root = tk.Tk()
root.title("Login Interface")
root.geometry("300x250")
root.resizable(False, False)


# ==== Frame for the login form ====
login_frame = tk.Frame(root)
login_frame.pack(pady=20)

# Username label and entry
username_label = tk.Label(login_frame, text="Username:")
username_label.pack()
username_entry = tk.Entry(login_frame)
username_entry.pack(pady=5)

# Password label and entry
password_label = tk.Label(login_frame, text="Password:")
password_label.pack()
password_entry = tk.Entry(login_frame, show="*")
password_entry.pack(pady=5)

# Label to show messages
message_label = tk.Label(login_frame, text="", fg="red")
message_label.pack()

# ==== Functions ====
def clear_fields():
    username_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)
    message_label.config(text="")

def login():
    username = username_entry.get()
    password = password_entry.get()
    if username == "" or password == "":
        message_label.config(text="All fields are required!")
    else:
        show_welcome_screen(username)

# ==== Buttons ====
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

login_button = tk.Button(button_frame, text="Login", command=login)
login_button.pack(side=tk.LEFT, padx=10)

clear_button = tk.Button(button_frame, text="Clear", command=clear_fields)
clear_button.pack(side=tk.LEFT)

# ==== Welcome screen frame ====
welcome_frame = tk.Frame(root)

def show_welcome_screen(username):
    # Hide login widgets
    login_frame.pack_forget()
    button_frame.pack_forget()
    
    # Show welcome frame
    welcome_label = tk.Label(welcome_frame, text=f"Welcome, {username}!", font=("Helvetica", 14))
    welcome_label.pack(pady=40)
    welcome_frame.pack()

# Run the app
root.mainloop()
