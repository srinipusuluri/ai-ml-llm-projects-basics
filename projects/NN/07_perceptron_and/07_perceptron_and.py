# A perceptron learns the AND truth table.
rows = [(0, 0), (0, 1), (1, 0), (1, 1)]
answers = [0, 0, 0, 1]
w1 = w2 = b = 0

for epoch in range(20):
    for (x1, x2), correct in zip(rows, answers):
        guess = int(x1 * w1 + x2 * w2 + b > 0)
        error = correct - guess          # 0 when right
        w1 += 0.1 * error * x1           # nudge only when wrong
        w2 += 0.1 * error * x2
        b += 0.1 * error

print("Learned weights:", round(w1, 1), round(w2, 1), "bias", round(b, 1))
for x1, x2 in rows:
    print(x1, "AND", x2, "=", int(x1 * w1 + x2 * w2 + b > 0))
