'''The marks obtain by a student in 5 different subjects are input
through keyboard. The student gets the division as per the following
rules:
Percentage above or equal to 60- first division
Percentage between 50 and 59- second division
Percentage between 40 and 49 – third division
Percentage below 40- fails.'''

hindi=float(input("enter the hindi marks: "))
english=float(input("enter the english marks: "))
maths=float(input("enter the maths marks: "))
science=float(input("enter the science marks: "))
computer=float(input("enter the computer marks: "))

if hindi>=40 and english>=40 and maths>=40 and science>=40 and computer>=40 :
    percentage=((hindi+english+maths+science+computer)*100)/500
    if percentage>=60 and percentage<=100:
      print("first division")
    elif percentage>=50 and percentage<60:
     print("second division")
    elif percentage>=40 and percentage<49:
     print("third division")
    elif percentage<40:
     print("fail")
    else:
     print("invalid marks")
else:
    print("fail")

