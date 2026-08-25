# Making the calculator app
print("1 => Addition")
print("2 =>Subtraction")
print("3 =>Multiplication")
print("4 => Divide")
Choice = int(input("Enter your Choice:"))
num1 = int(input("Enter your 1st number :"))
num2 = int(input("Enter your 2nd number: "))
if Choice ==1:
    val = num1 + num2
    print("The addition is = ",val)
elif Choice ==2:
    val = num1 - num2
    print("The subtraction is = ",val)
elif Choice ==3:
    val = num1*num2
    print("The multiplication is = ",val)
elif Choice ==4:
    print("The division is = ",val)
else:
    print("Invalid Choice.....!") 
    
