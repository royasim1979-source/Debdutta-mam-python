import numpy as np
from numpy import linalg
lst = []
for i in range(3):
    row = []
    for j in range(3):
        num = int(input(f"Enter the value of {i} , {j} element:"))
        row.append(num)
    lst.append(row)
print(np.transpose(lst))
print(linalg.matrix_rank(lst))
