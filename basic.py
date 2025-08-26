from typing import Any

def add (x,y):
    return x+y
def subtract (x,y):
    return x-y
def multiply (x,y):
    return x*y
def divide (x,y):
    if y == 0:
        return " error cannot "
    return x/y

print ("select operation")

print("1:add")
print("2.subtract")
print("3: multi")
print("4: divide")

choice =input("choice:1/2/3/4: ")

if choice not in ('1','2','3','4'):

    print(" invalid ")

else:
    num1= int(input("enter first number: "))
    num2=int(input("enter second number: "))

if choice =='1':
    print("result: ", add(num1,num2))
    print(" all goods")

elif choice =='2':
    print("result:", subtract(num1,num2))
    print("nice pogi")
elif choice=='3':
    print("result:", multiply(num1,num2))

elif choice=='4':
    print("result:", divide(num1,num2))