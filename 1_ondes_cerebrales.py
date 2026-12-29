import tkinter as tk
from tkinter import ttk
import numpy as np
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

BG = "#0d1117"

root = tk.Tk()
root.title("Neuroscience: Brain Signal Visualizer")
root.geometry("700x500")
root.config(bg=BG)

# Figure() plutot que plt.subplots() : le programme se ferme avec la fenetre
fig = Figure(figsize=(6, 4), facecolor=BG, layout="tight")
ax = fig.add_subplot()


def style_axes(title):
    ax.set_facecolor("black")
    ax.set_title(title, color="white")
    ax.set_xlabel("Time (s)", color="white")
    ax.set_ylabel("Amplitude", color="white")
    ax.tick_params(colors="white")


def generate_wave(freq, color):
    t = np.linspace(0, 1, 1000, endpoint=False)
    y = np.sin(2 * np.pi * freq * t) + 0.3 * np.random.randn(t.size)
    ax.clear()
    ax.plot(t, y, color=color)
    style_axes(f"{freq} Hz Brainwave")
    canvas.draw()


# Les boutons sont places en premier pour rester visibles
frame = tk.Frame(root, bg=BG)
frame.pack(side="bottom", pady=10)

buttons = [("Alpha (10 Hz)", 10, "lime"),
           ("Beta (20 Hz)", 20, "deepskyblue"),
           ("Gamma (40 Hz)", 40, "orange")]
for col, (text, freq, color) in enumerate(buttons):
    ttk.Button(frame, text=text,
               command=lambda f=freq, c=color: generate_wave(f, c)
               ).grid(row=0, column=col, padx=5)

canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)
style_axes("Brainwave Signal")

root.mainloop()
