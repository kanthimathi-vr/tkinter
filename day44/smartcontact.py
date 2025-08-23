import tkinter as tk
from tkinter import ttk, messagebox

class ContactField(ttk.Frame):
    def __init__(self, master, label, **kwargs):
        super().__init__(master)
        self.configure(style="Field.TFrame")
        self.var = tk.StringVar()
        self.label = ttk.Label(self, text=label + ":")
        self.entry = ttk.Entry(self, textvariable=self.var, **kwargs)
        self.clear_btn = ttk.Button(self, text="X", width=2, command=self.clear)

        self.label.grid(row=0, column=0, padx=(0, 5))
        self.entry.grid(row=0, column=1, padx=(0, 5), sticky="ew")
        self.clear_btn.grid(row=0, column=2)

        self.columnconfigure(1, weight=1)

        # Hover highlighting
        self.entry.bind("<Enter>", lambda e: self.config(style="Hover.TFrame"))
        self.entry.bind("<Leave>", lambda e: self.config(style="Field.TFrame"))

    def get(self):
        return self.var.get().strip()

    def clear(self):
        self.var.set("")

    def is_valid(self):
        return bool(self.get())


class SmartContactForm:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Contact Entry Widget")
        self.root.geometry("400x250")
        self.root.resizable(False, False)

        self.root.bind("<Control-s>", self.save_contact)

        # Custom styles
        style = ttk.Style()
        style.configure("Field.TFrame", background="white")
        style.configure("Hover.TFrame", background="#e6f2ff")

        # Create contact fields
        self.name_field = ContactField(root, "Name")
        self.email_field = ContactField(root, "Email")
        self.phone_field = ContactField(root, "Phone")

        self.name_field.pack(fill=tk.X, padx=10, pady=5)
        self.email_field.pack(fill=tk.X, padx=10, pady=5)
        self.phone_field.pack(fill=tk.X, padx=10, pady=5)

        # Save button
        self.save_btn = ttk.Button(root, text="Save Contact", command=self.save_contact)
        self.save_btn.pack(pady=10)
        self.save_btn.config(state=tk.DISABLED)

        # Live validate entries
        for field in (self.name_field, self.email_field, self.phone_field):
            field.entry.bind("<KeyRelease>", self.validate_fields)

    def validate_fields(self, event=None):
        if all([
            self.name_field.is_valid(),
            self.email_field.is_valid(),
            self.phone_field.is_valid()
        ]):
            self.save_btn.config(state=tk.NORMAL)
        else:
            self.save_btn.config(state=tk.DISABLED)

    def save_contact(self, event=None):
        name = self.name_field.get()
        email = self.email_field.get()
        phone = self.phone_field.get()

        if all([name, email, phone]):
            messagebox.showinfo("Success", f"Contact Saved:\nName: {name}\nEmail: {email}\nPhone: {phone}")
        else:
            messagebox.showerror("Error", "Please fill all fields.")

# ======== Run App ========
if __name__ == "__main__":
    root = tk.Tk()
    app = SmartContactForm(root)
    root.mainloop()
