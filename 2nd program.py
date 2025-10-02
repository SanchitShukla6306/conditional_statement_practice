'''If cost price and selling price of an item is input through keyboard.
Write a program to check profit or loss.'''

cost_price=float(input("enter the cost price: "))
selling_price=float(input("enter the selling price: "))
if cost_price>selling_price:
    print("ohh! you have a Loss")
elif cost_price==selling_price:
    print("No profit and No loss")        
else:
    print("Yes its Profit")
                 
