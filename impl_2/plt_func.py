import matplotlib.pyplot as plt
import numpy as np

def plot_path(x, y, pause_time=0.2):
    """
    Shows the plot AND returns the frame as a numpy RGB image.
    """
    if len(x) < 2 or len(y) < 2:
        return None

    plt.clf()

    plt.plot(x, y, 'o-', linewidth=2)
    plt.scatter(x[0], y[0], s=80, label="start")
    plt.scatter(x[-1], y[-1], s=80, label="end")

    plt.xlabel("X")
    plt.ylabel("Y")
    plt.title(f"Last {len(x)} movements")
    plt.grid(True)
    plt.legend()

    # Draw + show
    plt.draw()
    plt.pause(pause_time)

    # ---- Capture frame from current figure ----
    fig = plt.gcf()
    fig.canvas.draw()

    width, height = fig.canvas.get_width_height()
    image = np.asarray(fig.canvas.buffer_rgba())[:, :, :3]
    image = image.reshape((height, width, 3))

    return image
