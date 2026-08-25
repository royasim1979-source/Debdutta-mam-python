def factorial(num):
    if num ==0:
        return 1
    elif num ==1:
        return 1
    else:
        return num*factorial(num-1)
num = int(input("Enter the number:"))
print("The factorial of ",num," is = ",factorial(num))
