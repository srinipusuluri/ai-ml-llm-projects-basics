import numpy as np

np.random.seed(2)
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], float)
y = np.array([[0], [1], [1], [0]], float)     # XOR answers
sig = lambda z: 1 / (1 + np.exp(-z))

W1, b1 = np.random.randn(2, 4), np.zeros((1, 4))   # hidden layer
W2, b2 = np.random.randn(4, 1), np.zeros((1, 1))   # output layer
for _ in range(12000):
    h = sig(X @ W1 + b1); out = sig(h @ W2 + b2)    # forward pass
    d = (out - y) * out * (1 - out)                  # backpropagation
    dh = (d @ W2.T) * h * (1 - h)
    W2 -= h.T @ d / 4; b2 -= d.mean(0, keepdims=True)
    W1 -= X.T @ dh / 4; b1 -= dh.mean(0, keepdims=True)

print("Inputs:", X.astype(int).tolist())
print("XOR predictions:", np.round(sig(sig(X @ W1 + b1) @ W2 + b2).ravel(), 2))
