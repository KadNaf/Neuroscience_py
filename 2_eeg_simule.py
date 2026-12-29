"""Simulation d'un signal de type EEG (ondes alpha ou beta) dans une interface Tkinter."""

import tkinter as tk
import numpy as np
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


def build_gui():
    window = tk.Tk()
    window.title("Neuroscience: Brain Signal Visualizer")
    window.geometry("650x560")

    tk.Label(window, text="Brain Signal Visualizer",
             font=("Helvetica", 16, "bold")).pack(pady=10)

    # Le graphique est integre a la fenetre (plus de plt.show())
    fig = Figure(figsize=(6, 3), layout="tight")
    ax = fig.add_subplot()

    def simulate_wave(frequency, color, title):
        t = np.linspace(0, 1, 250, endpoint=False)
        eeg = 50 * np.sin(2 * np.pi * frequency * t) + 20 * np.random.randn(t.size)
        ax.clear()
        ax.plot(t, eeg, color=color)
        ax.set_title(f"Simulated EEG Signal: {title}")
        ax.set_xlabel("Time (s)")
        ax.set_ylabel("Amplitude (µV)")
        canvas.draw()

    controls = tk.Frame(window)
    controls.pack(side="bottom", pady=10)

    tk.Button(controls, text="Simulate Alpha Wave (10 Hz)", width=30, height=2,
              bg="#d1c4e9",
              command=lambda: simulate_wave(10, "purple", "Alpha Wave (10 Hz)")
              ).pack(pady=3)
    tk.Button(controls, text="Simulate Beta Wave (20 Hz)", width=30, height=2,
              bg="#bbdefb",
              command=lambda: simulate_wave(20, "blue", "Beta Wave (20 Hz)")
              ).pack(pady=3)
    tk.Button(controls, text="Quit", width=20, bg="#ffcdd2",
              command=window.destroy).pack(pady=6)

    canvas = FigureCanvasTkAgg(fig, master=window)
    canvas.get_tk_widget().pack(fill="both", expand=True, padx=10)
    simulate_wave(10, "purple", "Alpha Wave (10 Hz)")

    return window


def main():
    build_gui().mainloop()


if __name__ == "__main__":
    main()
