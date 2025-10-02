'''Write a program that has following menu:

Enter 1 to find out whether the entered number is even or odd.
Enter 2 to find out whether the entered number is positive or
negative.'''

menu=input('''Select an option:
1.even or odd
2.positive or negative
''')

if menu=="1":
    num=int(input("enter the number: "))
    if num%2==0:
            print(f"{num} is even")
    else:
                print(f"{num} is odd")

elif menu=="2":
    num=int(input("enter the number: "))
    if num>=0:
            print(f"{num} is positive")
    else:
                print(f"{num} is negative")

else:
    print("invalid selection")
    
