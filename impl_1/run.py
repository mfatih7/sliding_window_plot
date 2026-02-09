import matplotlib.pyplot as plt
import numpy as np

from plt_func import plot_path

# Generate test data
N = 100
x_all = np.arange(N)
y_all = np.sin(x_all * 0.15)  # any signal you like

plt.figure()

window_size = 20

# Initial growing window: 0, 0-1, 0-2, ..., 0-9
for end in range(1, window_size):
    plot_path(x_all[:end+1], y_all[:end+1], pause_time=0.3)

# Sliding window: 0-9, 1-10, 2-11, ..., 90-99
for start in range(0, N - window_size + 1):
    end = start + window_size
    plot_path(x_all[start:end], y_all[start:end], pause_time=0.3)

plt.show()
