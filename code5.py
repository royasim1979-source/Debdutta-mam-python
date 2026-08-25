def isPrime(num):
    divisible = 0
    for i in range(2,num):
        if (num%i ==0):
            divisible = 1
        else:
            continue
    if (divisible ==0):
        return "is a prime number. "
    else:
        return "is a composite number. "
num = int(input("Enter the value:"))
print(num,isPrime(num))
