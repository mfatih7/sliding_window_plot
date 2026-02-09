import numpy as np
import matplotlib.pyplot as plt
import imageio.v2 as imageio
from plt_func import plot_path

# Data
N = 100
x_all = np.arange(N)
y_all = np.sin(x_all * 0.15)

window_size = 20

plt.figure(figsize=(6, 4), dpi=100)

writer = imageio.get_writer(
    "trajectory_lossless.mp4",
    fps=5,
    codec="libx264",
    ffmpeg_params=["-crf", "0"]
)

# Growing window
for end in range(1, window_size):
    frame = plot_path(x_all[:end+1], y_all[:end+1], pause_time=0.3)
    writer.append_data(frame)

# Sliding window
for start in range(0, N - window_size + 1):
    end = start + window_size
    frame = plot_path(x_all[start:end], y_all[start:end], pause_time=0.3)
    writer.append_data(frame)

writer.close()
plt.show()
