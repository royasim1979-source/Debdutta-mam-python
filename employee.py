tuple_1 = eval(input("Enter the tuple of the name of 20 employee :"))
dic = {}
for a in tuple_1:
    if a not in dic:
        dic[a] = 1
    else:
        dic[a] += 1
name = dic.items()
print("The name of employee and it's frequency is =")
for b in name:
    print(b[0]," and ",b[1])
    print()
tuple_2 = ()
for c in tuple_1:
    if c not in tuple_2:
        tuple_2 +=(c,)
    else:
        continue
print("The number of distinct name in tuple is =",len(tuple_2))
maximum = max(dic.values())
key = dic.keys()
print("The name  of the employee having maximum frequency is =")
for b in key:
    if dic[b] == maximum:
        print(b)
sort = tuple(sorted(tuple_2))
print("The tuple is alphabetically order is =",sort)
employee_name = input("Enter the name of the employee:")
found = 0
for c in tuple_2:
    if c == employee_name:
        found = 1
    else:
        continue
if found == 1:
    print("Found .....!")
else:
    print("Not found.....!")
          
