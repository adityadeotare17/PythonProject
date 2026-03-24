import numpy as np

# Input 5x3 matrix
print("Enter elements for 5x3 matrix:")
A = []
for i in range(5):
    row = list(map(int, input(f"Enter row {i+1} (3 values): ").split()))
    A.append(row)

# Input 3x2 matrix
print("Enter elements for 3x2 matrix:")
B = []
for i in range(3):
    row = list(map(int, input(f"Enter row {i+1} (2 values): ").split()))
    B.append(row)

# Convert to NumPy arrays
A = np.array(A)
B = np.array(B)

print("Matrix A:")
print(A)

print("Matrix B:")
print(B)

# Multiply matrices
product = np.dot(A, B)

print("Product Matrix:")
print(product)