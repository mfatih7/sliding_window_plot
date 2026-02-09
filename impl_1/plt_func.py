import matplotlib.pyplot as plt
import numpy as np

def plot_path(x, y, pause_time=0.2):
    """
    Plot line segments between consecutive (x, y) points.
    Assumes x and y are 1D arrays of equal length >= 2.
    """
    if len(x) < 2 or len(y) < 2:
        return

    plt.clf()

    # Plot points
    plt.plot(x, y, 'o-', linewidth=2)

    # Highlight start and end
    plt.scatter(x[0], y[0], s=80, label="start")
    plt.scatter(x[-1], y[-1], s=80, label="end")

    plt.xlabel("X")
    plt.ylabel("Y")
    plt.title(f"Last {len(x)} movements")
    plt.grid(True)
    plt.legend()

    plt.pause(pause_time)
