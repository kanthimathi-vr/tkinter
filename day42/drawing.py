import tkinter as tk
from tkinter import ttk

# Initialize main window
root = tk.Tk()
root.title("Interactive Drawing Pad")
root.geometry("600x500")

# Function to draw shape with animation
def draw_shape(event):
    shape = shape_var.get()
    size = int(size_spinbox.get())
    x, y = event.x, event.y

    # Initial small size for animation
    initial_size = 5
    steps = 10
    delay = 30

    def animate(grow_step):
        scale = initial_size + (size - initial_size) * (grow_step / steps)
        coords = {
            "Rectangle": (x - scale, y - scale, x + scale, y + scale),
            "Oval": (x - scale, y - scale, x + scale, y + scale),
            "Line": (x - scale, y - scale, x + scale, y + scale)
        }

        if shape == "Rectangle":
            shape_id = canvas.create_rectangle(*coords["Rectangle"], outline="black", width=2)
        elif shape == "Oval":
            shape_id = canvas.create_oval(*coords["Oval"], outline="blue", width=2)
        elif shape == "Line":
            shape_id = canvas.create_line(*coords["Line"], fill="green", width=2)
        else:
            return

        if grow_step < steps:
            # Delete the last drawn to create animation effect
            root.after(delay, lambda: [canvas.delete(shape_id), animate(grow_step + 1)])
        else:
            # Add to Listbox only after animation completes
            shape_list.insert(tk.END, f"{shape} at ({x},{y}) Size: {size}")

    animate(0)

# ==== UI ELEMENTS ====

# Shape selection
shape_var = tk.StringVar()
shape_label = tk.Label(root, text="Select Shape:")
shape_label.pack()
shape_combo = ttk.Combobox(root, textvariable=shape_var, values=["Rectangle", "Oval", "Line"], state="readonly")
shape_combo.current(0)
shape_combo.pack()

# Size selection
size_label = tk.Label(root, text="Select Size:")
size_label.pack()
size_spinbox = tk.Spinbox(root, from_=10, to=100, increment=5)
size_spinbox.pack()

# Canvas for drawing
canvas = tk.Canvas(root, bg="white", width=400, height=300)
canvas.pack(pady=10)
canvas.bind("<Button-1>", draw_shape)  # Left mouse click

# Frame for Listbox and Scrollbar
list_frame = tk.Frame(root)
list_frame.pack(pady=5)

# Scrollbar
scrollbar = tk.Scrollbar(list_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

# Listbox to show drawn shapes
shape_list = tk.Listbox(list_frame, height=8, width=40, yscrollcommand=scrollbar.set)
shape_list.pack(side=tk.LEFT)

scrollbar.config(command=shape_list.yview)

# Run the app
root.mainloop()
