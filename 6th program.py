'''Write a program that has following menu:
Enter 1 to find the area of rectangle.
Enter 2 to find the area of circle.
Values for length and width of a rectangle and value of a radius of
circle will be entered through keyboard.'''

menu=input(''' Select an option:
1. Area of rectange
2. Area of circle
''')


if menu=="1":
    length=float(input("Enter the length of the rectangle: "))
    breath=float(input("Enter the breath of the rectangle: "))
    area=length*breath
    print(f"Area of the Rectangle : {area}")
          
elif menu=="2":
    Radius=float(input("Enter the Radius of the circle: "))
    area1=3.14*(Radius**2)
    print(f"Area of the Circle: {area1}")
else:
    print("entered selection is invalid ")
