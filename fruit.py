set1 = {"mango","papaya","licchi","banana","strawberry","blue berry","cran berry","watermelon","apple","grapes"}
set2 = {"apple","licchi","watermelon","mango","pinepple"}
set3 = {"orange","strawberry","jack fruit"}
total_set = set1 | set2 | set3
Common_fruit = set1 & set3
Summer_fruit = set2 -set1
fruits = (set2 & set3) - set1
Choice = int(input("Enter the choice :"))
if Choice ==1:
    print(total_set)
elif Choice ==2:
    print(Common_set)
elif Choice ==3:
    print(Summer_fruit)
elif Choice ==4:
    print(fruits)
else:
    pass

    
    
    
