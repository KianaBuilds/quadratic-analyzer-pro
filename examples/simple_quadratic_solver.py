import math
import numpy as np
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import messagebox
import re


def parse_equation(equation):
    equation = equation.replace(" ", "")
    equation = equation.replace("-", "+-")
    parts = equation.split("+")

    a = 0
    b = 0
    c = 0

    for p in parts:
        if "x^2" in p:
            a = float(p.replace("x^2", "") or 1)
        elif "x" in p:
            b = float(p.replace("x", "") or 1)
        elif p != "":
            c = float(p)

    return a, b, c


def solve(a, b, c):
    d = b**2 - 4*a*c

    if d > 0:
        x1 = (-b + math.sqrt(d)) / (2*a)
        x2 = (-b - math.sqrt(d)) / (2*a)
        return f"x1={x1}, x2={x2}"

    elif d == 0:
        x = -b / (2*a)
        return f"x={x}"

    else:
        return "No real roots"


def plot(a, b, c):
    x = np.linspace(-10, 10, 400)
    y = a*x**2 + b*x + c

    plt.axhline(0)
    plt.axvline(0)
    plt.plot(x, y)
    plt.title("Quadratic Graph")
    plt.show()


def run():
    try:
        eq = entry.get()
        a, b, c = parse_equation(eq)

        if a == 0:
            messagebox.showerror("Error", "Not quadratic equation")
            return

        result = solve(a, b, c)
        messagebox.showinfo("Result", result)

    except:
        messagebox.showerror("Error", "Invalid input")


def draw():
    try:
        eq = entry.get()
        a, b, c = parse_equation(eq)
        plot(a, b, c)
    except:
        messagebox.showerror("Error", "Invalid input")


app = tk.Tk()
app.title("Quadratic Solver Pro")
app.geometry("350x200")

tk.Label(app, text="Enter equation like: x^2 - 3x + 2").pack()

entry = tk.Entry(app, width=30)
entry.pack()

tk.Button(app, text="Solve", command=run).pack()
tk.Button(app, text="Plot", command=draw).pack()

app.mainloop()