x = 10
print(x)

y = 23
print(y)

y = None
print(y)

y = 2

z = (x+y)/x + (78%3)
print(z)

name = "bobby"
name_type = type(name)
print(name_type)

age = 12
age_type = type(age)
print(age_type)

height = 6.5
height_type = type(height)
print(height_type)

has_date = False
has_date_type = type(has_date)
print(has_date_type)

comp = 7j
comp_type = type(comp)
print(comp_type)

message = f"Hi, my name is {name}, I am {age} years old."
print(message)

intHeight = int(height)
strHeight = str(height)
floatHeight = float(intHeight)

name = input("Enter  name: ")
print(name)

if 3 > 5:
    print("more")
else:
    print("less")

if 3 > 5: print("more")
else: print("less")

mark = input("Enter mark: ")
mark = int(mark)

if mark > 70:
    print("A")
elif mark > 60:
    print("B")
elif mark > 50:
    print("C")
else:
    print("F")

i = 1
while i < 10:
    print(i)
    i+=1
else:
    print("This is run when the loop condition is no longer met")

list = ["bob", "sally", "john"]
for j in list:
    print(j)

for i in range(0, 10, 2):
    print(i)



def add(a, b):
    return a + b

def printPerson(name, age, height):
    print(name, age, height)

printPerson(age=12, name ='bob', height=5)

def sayHello(fname, lname ='Smith'):
    print('Hello '+ fname + ' ' + lname)

sayHello('John')

sayHello('Bill', 'Young')

def multiReturnFunc(a, b):
    return a + b, a - b, a * b, a / b

numSum, numDiff, numMult, numDiv = multiReturnFunc(10,5) 
print(numSum, numDiff, numMult, numDiv)





list = ['item1', 'item2', 'item3']
list2 = [12, 33, 45, 58, 23]

print(list)

print(list2[-1])

print(list2[2:4])

print(len(list2))

list.append('item4')

item4 = list.pop()

list3 = list2.copy()

num = [1, 2, 3, 4]
doubled = [n * 2 for n in num]
print(doubled)
odd = [n for n in num if n % 2 == 1]
print(odd)

num = [1, 2, 3, 4]
[first, second, *rest] = num
print(first)
print(second)
print(rest)

num2 = [5, 6]
num3 = num + num2
print(num3)

num4 = num2.copy()