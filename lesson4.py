#

distance=float(input("Enter distance cost: "))
if distance<0:
    print("Error")
elif distance>=0 and distance<500:
    print("cost of 5.00")
elif distance>=500 and distance<1000:
    print("cost of 10.00")
elif distance>=1000 and distance<9999:
    print("cost of 12.00")
elif distance>10000:
    print("cost of 10.00")#has a 20% discount
else:
    print("null")