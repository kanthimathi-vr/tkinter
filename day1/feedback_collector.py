import tkinter as tk
from tkinter import messagebox

# Create main window
root = tk.Tk()
root.title("Feedback Collector")
root.geometry("400x350")
root.resizable(False, False)

# ===== Feedback Form Frame =====
form_frame = tk.Frame(root, padx=10, pady=10)
form_frame.grid(row=0, column=0, sticky="w")

# ==== Name ====
name_label = tk.Label(form_frame, text="Name:")
name_label.grid(row=0, column=0, sticky="e", pady=5)
name_entry = tk.Entry(form_frame, width=40)
name_entry.grid(row=0, column=1, pady=5)

# ==== Email ====
email_label = tk.Label(form_frame, text="Email:")
email_label.grid(row=1, column=0, sticky="e", pady=5)
email_entry = tk.Entry(form_frame, width=40)
email_entry.grid(row=1, column=1, pady=5)

# ==== Feedback ====
feedback_label = tk.Label(form_frame, text="Feedback:")
feedback_label.grid(row=2, column=0, sticky="ne", pady=5)
feedback_text = tk.Text(form_frame, width=30, height=6, wrap="word")
feedback_text.grid(row=2, column=1, pady=5, sticky="w")

# Scrollbar for feedback Text box
scrollbar = tk.Scrollbar(form_frame, command=feedback_text.yview)
scrollbar.grid(row=2, column=2, sticky='ns')
feedback_text.config(yscrollcommand=scrollbar.set)

# ==== Thank-you message label ====
message_label = tk.Label(root, text="", fg="green", font=("Arial", 10, "italic"))
message_label.grid(row=2, column=0, pady=10)

# ==== Functions ====
def reset_form():
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    feedback_text.delete("1.0", tk.END)
   

def submit_feedback():
    name = name_entry.get().strip()
    email = email_entry.get().strip()
    feedback = feedback_text.get("1.0", tk.END).strip()
    
    if not name or not email or not feedback:
        messagebox.showwarning("Incomplete", "Please fill all the fields.")
        return
    
   
    reset_form()
     # Normally, you would save feedback to a file or database here
    message_label.config(text="Thank you for your feedback!")

# ==== Buttons ====
button_frame = tk.Frame(root)
button_frame.grid(row=1, column=0, pady=10)

submit_btn = tk.Button(button_frame, text="Submit", command=submit_feedback, width=10)
submit_btn.grid(row=0, column=0, padx=10)

reset_btn = tk.Button(button_frame, text="Reset", command=reset_form, width=10)
reset_btn.grid(row=0, column=1, padx=10)

# Run the app
root.mainloop()
