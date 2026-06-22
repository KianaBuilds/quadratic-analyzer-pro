import tkinter as tk
from tkinter import messagebox
import numpy as np
import matplotlib.pyplot as plt
import math

history = []
def solve_quadratic(a, b, c):
    delta = b**2 - 4*a*c

    if delta > 0:
        x1 = (-b + math.sqrt(delta)) / (2*a)
        x2 = (-b - math.sqrt(delta)) / (2*a)
        return f"Two real roots: x1={x1}, x2={x2}"

    elif delta == 0:
        x = -b / (2*a)
        return f"One repeated root: x={x}"

    else:
        return "No real roots"

history = []
def get_info(a, b, c):
    delta = b**2 - 4*a*c

    axis = -b / (2*a)

    vertex_y = a*(axis**2) + b*axis + c

    if delta > 0:
        root_type = "Two real roots"
    elif delta == 0:
        root_type = "One repeated root"
    else:
        root_type = "No real roots"

    return delta, axis, vertex_y, root_type

history = []
def plot_parabola(a, b, c):
    x = np.linspace(-10, 10, 400)
    y = a*x**2 + b*x + c

    delta = b**2 - 4*a*c

    axis = -b / (2*a)
    vertex_y = a*(axis**2) + b*axis + c

    plt.axhline(0, color="black")
    plt.axvline(0, color="black")

    plt.plot(x, y, label=f"{a}x² + {b}x + {c}")

    plt.scatter(axis, vertex_y, s=80, label="Vertex")

    plt.axvline(axis, linestyle="--", label="Axis of Symmetry")

    if delta >= 0:
        x1 = (-b + np.sqrt(delta)) / (2*a)
        x2 = (-b - np.sqrt(delta)) / (2*a)

        plt.scatter(x1, 0, s=80, label="Root 1")
        plt.scatter(x2, 0, s=80, label="Root 2")

    plt.legend()
    plt.title("Quadratic Function")
    plt.grid(True)

    plt.savefig("parabola.png")
    plt.show()
 
history = []
def save_graph():
    try:
        plt.savefig("parabola.png")
        messagebox.showinfo("Saved", "Graph saved successfully")
    except:
        messagebox.showerror("Error", "No graph to save")

        tk.Button(app, text="Solve", command=calculate).pack()

history = []
def calculate():
    try:
        a = float(entry_a.get())
        b = float(entry_b.get())
        c = float(entry_c.get())

        if a == 0:
            messagebox.showerror("Error", "a cannot be zero")
            return

        result = solve_quadratic(a, b, c)
        history.append(result)
        delta, axis, vertex_y, root_type = get_info(a, b, c)

        result += f"\n\nDelta: {delta}"
        result += f"\nRoot type: {root_type}"
        result += f"\nAxis of symmetry: x = {axis}"
        result += f"\nVertex: ({axis}, {vertex_y})"

        messagebox.showinfo("Result", result)

    except:
        messagebox.showerror("Error", "Invalid input")

history = []
def draw():
    try:
        a = float(entry_a.get())
        b = float(entry_b.get())
        c = float(entry_c.get())

        if a == 0:
            messagebox.showerror("Error", "a cannot be zero")
            return

        plot_parabola(a, b, c)

    except:
        messagebox.showerror("Error", "Invalid input")

history = []
def show_history():
    if not history:
        messagebox.showinfo("History", "No calculations yet")
        return

    win = tk.Toplevel(app)
    win.title("History")
    win.geometry("300x300")

    text = tk.Text(win)
    text.pack(expand=True, fill="both")

    for item in history:
        text.insert(tk.END, item + "\n\n")

app = tk.Tk()
app.title("Quadratic Analyzer Pro")
app.geometry("500x400")

tk.Label(app, text="a").pack()

title_label = tk.Label(
    app,
    text="Quadratic Analyzer Pro",
    font=("Arial", 18, "bold")
)
title_label.pack(pady=15)

entry_a = tk.Entry(app)
entry_a.pack(pady=5)

tk.Label(app, text="b").pack()
entry_b = tk.Entry(app)
entry_b.pack(pady=5)

tk.Label(app, text="c").pack()
entry_c = tk.Entry(app)
entry_c.pack(pady=5)

button_frame = tk.Frame(app)
button_frame.pack(pady=20)

tk.Button(
    button_frame,
    text="Solve",
    command=calculate
).grid(row=0, column=0, padx=5)

tk.Button(
    button_frame,
    text="Plot",
    command=lambda: plot_parabola(
        float(entry_a.get()),
        float(entry_b.get()),
        float(entry_c.get())
    )
).grid(row=0, column=1, padx=5)

tk.Button(
    button_frame,
    text="Save Graph",
    command=save_graph
).grid(row=0, column=2, padx=5)

tk.Button(
    button_frame,
    text="History",
    command=show_history
).grid(row=0, column=3, padx=5)

app.mainloop()