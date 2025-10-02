'''WAP to find the greatest of three numbers entered through
keyboard.'''

num1=float(input("enter the num1: "))
num2=float(input("enter the num2: "))
num3=float(input("enter the num3: "))
if num1>num2 and num1>num3:
    print("num1 is greater of three numbers")
elif num2>num1 and num2>num3:
    print("num2 is greater of three numbers")
elif num3>num1 and num3>num2:
    print("num2 is greater of three numbers")
elif num1==num2<num3:
    print("num3 is greater of three numbers")
elif num2==num3<num1:
    print("num1 is greater of three numbers")
elif num3==num1<num2:
    print("num2 is greater of three numbers")
elif num1==num2>num3:
    print("num1 and num2 is greater of three numbers")
elif num2==num3>num1:
    print("num2 and num3 is greater of three numbers")
elif num3==num1>num2:
    print("num1 and num3 is greater of three numbers")
elif num3==num1==num2:
    print(f"{num3} is all of three numbers are equal")



