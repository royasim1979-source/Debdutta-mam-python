import scipy
import numpy as np
from numpy import linalg
row = int(input("Enter the number of row:"))
column = int(input("Enter the number of column of square matrix:"))
A =[]
B = []
for i in range(column):
    r_1 = []
    for j in range(row):
        num = int(input("Enter the value in 1st matrix:"))
        r_1.append(num)
    A.append(r_1)
    r_2 = []
    for k in range(row):
        num = int(input("Enter the value in 2nd matrix:"))
        r_2.append(num)
    B.append(r_2)        
array1 = np.array(A)
array2 = np.array(B)
if (linalg.det(A) ==0):
    print("Inverse of matrix x not exist as it is singular matrix.")
else:
    print("The inverse is = ")
    print(linalg.inv(A))
print(linalg.det(B))
C = linalg.matmul(A,linalg.inv(A))
print("The matrix is = ")
print(C)
