import tkinter as tk
from tkinter import ttk
import random

root = tk.Tk()
root.title("Improved Race Car Animation")
root.geometry("750x570")

# Global state
car1_x = car2_x = 0
car1_id = car2_id = None
car1_text = car2_text = None
car1_job = car2_job = None
race_running = False
paused = False

def draw_road():
    canvas.delete("all")
    canvas.create_rectangle(0, 0, 720, 200, fill="gray")  # road
    for i in range(0, 720, 40):
        canvas.create_line(i, 100, i + 20, 100, fill="white", width=2)

def reset_race():
    global car1_x, car2_x, car1_id, car2_id, car1_text, car2_text
    global race_running, paused, car1_job, car2_job

    if car1_job:
        root.after_cancel(car1_job)
    if car2_job:
        root.after_cancel(car2_job)

    draw_road()
    car1_x = car2_x = 0
    race_running = False
    paused = False
    car1_job = car2_job = None

    car1_id = canvas.create_rectangle(0, 50, 40, 80, fill="red")
    car1_text = canvas.create_text(20, 40, text="Red Racer", fill="black", font=("Arial", 10))

    car2_id = canvas.create_rectangle(0, 120, 40, 150, fill="blue")
    car2_text = canvas.create_text(20, 160, text="Blue Thunder", fill="black", font=("Arial", 10))

def start_race():
    global race_running, paused
    if race_running:
        return
    reset_race()
    race_running = True
    paused = False
    animate_car1()
    animate_car2()

def animate_car1():
    global car1_x, car1_job, race_running

    if not race_running or paused:
        return

    mode = speed_mode_var.get()
    interval = int(car1_speed_spinbox.get())

    if mode == "Slow":
        step = 2
    elif mode == "Fast":
        step = 6
    elif mode == "Random":
        step = random.randint(1, 6)
    else:
        step = 4

    car1_x += step
    canvas.move(car1_id, step, 0)
    canvas.move(car1_text, step, 0)

    if car1_x >= 660:
        declare_winner("Red Racer")
    else:
        car1_job = root.after(interval, animate_car1)

def animate_car2():
    global car2_x, car2_job, race_running

    if not race_running or paused:
        return

    mode = speed_mode_var.get()
    interval = int(car2_speed_spinbox.get())

    if mode == "Slow":
        step = 2
    elif mode == "Fast":
        step = 6
    elif mode == "Random":
        step = random.randint(1, 6)
    else:
        step = 4

    car2_x += step
    canvas.move(car2_id, step, 0)
    canvas.move(car2_text, step, 0)

    if car2_x >= 660:
        declare_winner("Blue Thunder")
    else:
        car2_job = root.after(interval, animate_car2)

def declare_winner(winner):
    global race_running
    race_running = False

    if car1_job:
        root.after_cancel(car1_job)
    if car2_job:
        root.after_cancel(car2_job)

    race_history.insert(tk.END, f"🏁 {winner} wins!")
    race_history.yview_moveto(1.0)

def toggle_pause(event):
    global paused
    if race_running:
        paused = not paused

# ==== UI ====

controls = tk.Frame(root)
controls.pack(pady=10)

# Speed Mode
tk.Label(controls, text="Speed Mode:").grid(row=0, column=0, padx=5)
speed_mode_var = tk.StringVar()
speed_mode_combo = ttk.Combobox(controls, textvariable=speed_mode_var,
                                 values=["Slow", "Fast", "Random"], state="readonly", width=10)
speed_mode_combo.current(0)
speed_mode_combo.grid(row=0, column=1)

# Car 1 speed
tk.Label(controls, text="Red Racer Speed (ms):").grid(row=0, column=2, padx=5)
car1_speed_spinbox = tk.Spinbox(controls, from_=10, to=200, increment=10, width=5)
car1_speed_spinbox.grid(row=0, column=3)
car1_speed_spinbox.delete(0, tk.END)
car1_speed_spinbox.insert(0, "50")

# Car 2 speed
tk.Label(controls, text="Blue Thunder Speed (ms):").grid(row=0, column=4, padx=5)
car2_speed_spinbox = tk.Spinbox(controls, from_=10, to=200, increment=10, width=5)
car2_speed_spinbox.grid(row=0, column=5)
car2_speed_spinbox.delete(0, tk.END)
car2_speed_spinbox.insert(0, "50")

# Buttons
start_button = tk.Button(controls, text="Start Race", command=start_race)
start_button.grid(row=0, column=6, padx=10)

reset_button = tk.Button(controls, text="Reset", command=reset_race)
reset_button.grid(row=0, column=7)

# Canvas
canvas = tk.Canvas(root, width=720, height=200, bg="white")
canvas.pack(pady=10)
canvas.bind("<Button-1>", toggle_pause)

# History Listbox + Scrollbar
history_frame = tk.Frame(root)
history_frame.pack()

scrollbar = tk.Scrollbar(history_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

race_history = tk.Listbox(history_frame, width=50, height=8, yscrollcommand=scrollbar.set)
race_history.pack(side=tk.LEFT)

scrollbar.config(command=race_history.yview)

# Draw initial road
reset_race()

# Run app
root.mainloop()
