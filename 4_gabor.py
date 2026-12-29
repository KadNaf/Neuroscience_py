import tkinter as tk
import numpy as np
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

root = tk.Tk()
root.title("Visual Cortex Receptive Field Simulator")
root.geometry("600x650")


def gabor_patch(orientation, frequency, contrast):
    x = np.linspace(-2, 2, 400)
    X, Y = np.meshgrid(x, x)
    theta = np.deg2rad(orientation)
    x_theta = X * np.cos(theta) + Y * np.sin(theta)
    return contrast * np.exp(-(X**2 + Y**2)) * np.cos(2 * np.pi * frequency * x_theta)


def update_plot(val=None):
    ax.clear()
    img = gabor_patch(orientation.get(), frequency.get(), contrast.get())
    # vmin/vmax fixes : sinon le contraste est annule par la mise a l'echelle
    ax.imshow(img, cmap="gray", vmin=-1, vmax=1, origin="lower",
              extent=(-2, 2, -2, 2))
    ax.set_title("Receptive Field (Gabor)")
    ax.axis("off")
    canvas.draw_idle()


def make_slider(**options):
    slider = tk.Scale(root, orient="horizontal", **options)
    slider.pack(side="bottom", fill="x")
    return slider


# Empiles depuis le bas, donc crees dans l'ordre inverse
contrast = make_slider(from_=0, to=1, resolution=0.1, label="Contrast")
frequency = make_slider(from_=1, to=10, label="Frequency")
orientation = make_slider(from_=0, to=180, label="Orientation")

contrast.set(1.0)   # la valeur initiale 0 donnait une image uniforme
frequency.set(2)
for slider in (orientation, frequency, contrast):
    slider.config(command=update_plot)

fig = Figure(figsize=(4, 4), layout="tight")
ax = fig.add_subplot()
canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack(fill="both", expand=True)

update_plot()
root.mainloop()
