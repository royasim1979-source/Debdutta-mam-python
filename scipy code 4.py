import numpy as np
num = int(input("Enter the order of square matrix:"))
Lst = []
for i in range(num):
    row = []
    for j in range(num):
        val = int(input(f"Enter the element {i}{j}"))
        row.append(val)
    Lst.append(row)
array = np.array(Lst)
print("The eigen value and eigen vector of matrix is =")
print()
print(np.linalg.eig(array))
print("The upper triangular matrix is =")
print()
print(np.triu(array))
print()
print("The lower triangular matrix is =")
print()
print(np.tril(array))
