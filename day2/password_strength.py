import tkinter as tk
import re

# === Function to evaluate password strength ===
def check_strength(event=None):
    password = password_entry.get()
    
    # Update window title
    root.title("Checking password strength...")
    
    strength = "Weak"
    color = "red"
    
    if len(password) >= 8:
        if re.search(r"[A-Z]", password) and re.search(r"[a-z]", password) and \
           re.search(r"\d", password) and re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
            strength = "Strong"
            color = "green"
        elif (re.search(r"[A-Za-z]", password) and re.search(r"\d", password)) or \
             (re.search(r"[A-Za-z]", password) and re.search(r"[!@#$%^&*()]")):
            strength = "Moderate"
            color = "orange"

    strength_label.config(text=f"Strength: {strength}", fg=color)
    root.title("Password Strength Checker")

# === Function to clear form ===
def clear_fields():
    password_entry.delete(0, tk.END)
    strength_label.config(text="")
    root.title("Password Strength Checker")

# === Submit button (dummy for now) ===
def submit_password():
    password = password_entry.get()
    if password:
        tk.messagebox.showinfo("Submitted", "Password submitted.")
    else:
        tk.messagebox.showwarning("Empty", "Please enter a password.")

# === Create main window ===
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("400x200")
root.resizable(False, False)

# === Top Frame ===
top_frame = tk.Frame(root, padx=10, pady=10)
top_frame.grid(row=0, column=0)

# === Password Entry ===
password_label = tk.Label(top_frame, text="Enter Password:")
password_label.grid(row=0, column=0, sticky="w")

password_entry = tk.Entry(top_frame, show="*", width=30)
password_entry.grid(row=0, column=1, padx=10)
password_entry.bind("<KeyRelease>", check_strength)

# === Strength Label ===
strength_label = tk.Label(top_frame, text="", font=("Arial", 10, "bold"))
strength_label.grid(row=1, column=0, columnspan=2, pady=10)

# === Buttons ===
submit_btn = tk.Button(top_frame, text="Submit", width=10, command=submit_password)
submit_btn.grid(row=2, column=0, pady=10)

clear_btn = tk.Button(top_frame, text="Clear", width=10, command=clear_fields)
clear_btn.grid(row=2, column=1, pady=10)

# === Run the app ===
root.mainloop()
