'''WAP that implements the simple calculator that has following menu:
Enter 1 to find the True division of 2 numbers.
Enter 2 to find the square of a number.
Enter 3 to find the cube of a number.'''


menu=input('''Select an option
1.true division
2.square a number
3.cube a number
''')

if menu=="1":
    num1=float(input("enter the num1: "))
    num2=float(input("enter the num2: "))
    print(f"True Division of two number is: {num1/num2}")
elif menu=="2":
    num=float(input("enter the number: "))
    print(f"the square of a number is: {num**2} ")
elif menu=="3":
    num=float(input("enter the number: "))
    print(f"the cube of a number is: {num**3} ")
else:
    print("Invalid selection")
