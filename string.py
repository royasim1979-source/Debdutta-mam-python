text = "Python Programming"
text_new = ""
lst = text.split()
Choice = int(input("Enter the choice value :"))
if Choice ==1:
    print(text[0:6])
elif Choice ==2:
    print(text[7:])
elif Choice ==3:
    if "Java" in text:
        print("present")
    else:
        text_new = lst[0] + " Java " + lst[1]
        print(text_new)
elif Choice ==4:
    print(len(text))
elif Choice ==5:
    text_new = lst[0] + " Java " + lst[1]
    print(len(text_new.split()))
elif Choice ==5:
    text_new = lst[0] + " Java " + lst[1]
    print(text_new.capitalize())
elif Choice ==6:
    text_new = lst[0] + " Java " + lst[1]
    remove_space = ""
    for a in lst_new.split():
        remove_space += a
    print(remove_space)
elif Choice ==7:
    dic = {}
    text_new = lst[0] + " Java " + lst[1]
    for a in text_new:
        if a in dic:
            dic[a] += 1
        else:
            dic[a] = 1
    print("The frequency of o , p , r , m is = ",dic['o'],dic['P'],dic['r'],dic['m'])
else:
    print("Invalid Choice .....!")
