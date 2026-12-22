import math

inputs = [0.8, 0.4, 0.9]
weights = [0.5, 0.2, -0.3]   # how much each input matters
bias = 0.1

# Step 1: weighted sum = input x weight, added up, plus bias
total = sum(x * w for x, w in zip(inputs, weights)) + bias
# Step 2: sigmoid squashes the sum into 0 to 1
output = 1 / (1 + math.exp(-total))

print("Weighted sum:", round(total, 3))
print("Neuron output:", round(output, 3))
