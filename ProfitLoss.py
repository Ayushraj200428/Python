cost=int(input("Enter the cost price of anythings:"))
sell=int(input("Enter the selling price of anythings"))
if(cost<sell):
    print("profit")
    print("The shopkeeper has",sell-cost,"profit")
elif(cost==sell):
    print("neither profit nor loss")
    print(sell-cost)
else:
    print("loss")
    print("The shopkeeper has",cost-sell,"loss")
