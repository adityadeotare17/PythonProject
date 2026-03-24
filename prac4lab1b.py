import numpy as np

# Generate two 3x3 matrices with random integers (1 to 9)
A = np.random.randint(1, 10, (3, 3))
B = np.random.randint(1, 10, (3, 3))

print("Matrix A:")
print(A)

print("Matrix B:")
print(B)

# Matrix Addition
addition = A + B
print("Addition of A and B:")
print(addition)

# Matrix Multiplication
multiplication = np.dot(A, B)
print("Multiplication of A and B:")
print(multiplication)