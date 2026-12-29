import tkinter as tk
import numpy as np
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


def simulate_firing(intensity):
    """Train de spikes regulier : 20 spikes/s par unite d'intensite, sur 1 s."""
    rate = intensity * 20
    return (np.arange(rate) + 0.5) / rate


def update_plot():
    intensity = intensity_slider.get()
    spike_times = simulate_firing(intensity)
    ax.clear()
    ax.vlines(spike_times, 0, 1, color="crimson", linewidth=1)
    ax.set_title(f"Intensity: {intensity} ({spike_times.size} spikes/s)")
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Spike (1 = fired)")
    ax.set_xlim(0, 1)
    ax.set_ylim(-0.2, 1.2)
    canvas.draw()


window = tk.Tk()
window.title("Neuron Firing Rate Simulator")
window.geometry("600x550")

tk.Label(window, text="Neuron Firing Rate Simulator",
         font=("Helvetica", 16, "bold")).pack(pady=10)

intensity_slider = tk.Scale(window, from_=1, to=10, orient="horizontal",
                            label="Stimulus Intensity", length=200)
intensity_slider.pack(pady=5)

controls = tk.Frame(window)
controls.pack(side="bottom", pady=10)
tk.Button(controls, text="Simulate Firing", command=update_plot,
          bg="#6A5ACD", fg="white").pack(pady=4)
tk.Button(controls, text="Quit", command=window.destroy,
          bg="gray", fg="white").pack(pady=4)

fig = Figure(figsize=(6, 3), layout="tight")
ax = fig.add_subplot()
canvas = FigureCanvasTkAgg(fig, master=window)
canvas.get_tk_widget().pack(fill="both", expand=True)

update_plot()
window.mainloop()
