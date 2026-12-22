import numpy as np

x = np.array([-3, -1, 0, 1, 3], float)   # five sample inputs

print("Input:  ", x)
print("ReLU:   ", np.maximum(0, x))                  # negatives -> 0
print("Sigmoid:", np.round(1 / (1 + np.exp(-x)), 3))  # squash to 0..1
print("Tanh:   ", np.round(np.tanh(x), 3))           # squash to -1..1
