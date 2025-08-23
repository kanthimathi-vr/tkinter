import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

class PasswordEntry(ttk.Frame):
    def __init__(self, master=None, **kwargs):
        super().__init__(master)

        self.show_password = False

        self.entry = ttk.Entry(self, show="*", **kwargs)
        self.entry.pack(side=tk.LEFT, fill=tk.X, expand=True)

        self.eye_icon = tk.Label(self, text="👁", cursor="hand2", fg="gray")
        self.eye_icon.pack(side=tk.RIGHT, padx=5)

        self.eye_icon.bind("<Button-1>", self.toggle_password)
        self.eye_icon.bind("<Enter>", lambda e: self.eye_icon.config(fg="blue"))
        self.eye_icon.bind("<Leave>", lambda e: self.eye_icon.config(fg="gray"))

    def toggle_password(self, event=None):
        self.show_password = not self.show_password
        self.entry.config(show="" if self.show_password else "*")

    def get(self):
        return self.entry.get()

    def insert(self, index, text):
        self.entry.insert(index, text)

    def delete(self, first, last=None):
        self.entry.delete(first, last)

    def bind(self, *args, **kwargs):
        self.entry.bind(*args, **kwargs)

    def config(self, **kwargs):
        self.entry.config(**kwargs)

    def configure(self, **kwargs):
        self.entry.configure(**kwargs)

# ======= Main Login App ========
class LoginApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Secure Login")

        self.username_var = tk.StringVar()
        self.password_var = tk.StringVar()

        ttk.Label(root, text="Username:").pack(pady=(10, 0))
        self.username_entry = ttk.Entry(root, textvariable=self.username_var)
        self.username_entry.pack(padx=20, pady=5, fill=tk.X)

        ttk.Label(root, text="Password:").pack()
        self.password_frame = PasswordEntry(root)
        self.password_frame.pack(padx=20, pady=5, fill=tk.X)

        self.login_button = ttk.Button(root, text="Login", command=self.login, state=tk.DISABLED)
        self.login_button.pack(pady=10)

        self.message_label = ttk.Label(root, text="", foreground="red")
        self.message_label.pack()

        # Bindings
        self.username_entry.bind("<KeyRelease>", self.validate_inputs)
        self.password_frame.bind("<KeyRelease>", self.validate_inputs)
        root.bind("<Return>", self.login)

    def validate_inputs(self, event=None):
        if self.username_var.get().strip() and self.password_frame.get().strip():
            self.login_button.config(state=tk.NORMAL)
        else:
            self.login_button.config(state=tk.DISABLED)

    def login(self, event=None):
        username = self.username_var.get().strip()
        password = self.password_frame.get().strip()

        # Dummy login check
        if username == "admin" and password == "1234":
            self.message_label.config(text="Login Successful!", foreground="green")
        else:
            self.message_label.config(text="Invalid credentials", foreground="red")
            self.disable_widgets_temporarily()

    def disable_widgets_temporarily(self):
        self.username_entry.config(state=tk.DISABLED)
        self.password_frame.config(state=tk.DISABLED)
        self.login_button.config(state=tk.DISABLED)

        self.root.after(5000, self.enable_widgets)

    def enable_widgets(self):
        self.username_entry.config(state=tk.NORMAL)
        self.password_frame.config(state=tk.NORMAL)
        self.validate_inputs()  # Re-enable login if fields are filled

# ======= Run App ========
if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("300x250")
    app = LoginApp(root)
    root.mainloop()
