def add(a,b):
    print(a+b)
def subtract(a,b):
    print(a-b)
def multiply(a,b):
    print(a*b)
def divide(a,b):
    print(a/b)

for end in range(1):
    print("-----calculater-----")
    a=float(input("enter first number:"))
    b=float(input("enter second number:"))
    funtion=input("enter the function you want to perform(add,subtract,multiply,divide):")

    if funtion=="add":
        add(a,b)
        break
    elif funtion=="subtract":
        subtract(a,b)
        break
    elif funtion=="multiply":
        multiply(a,b)
        break
    elif funtion=="divide":
        divide(a,b)
        break
    else:
        end = print("invalid function, please enter again")
    