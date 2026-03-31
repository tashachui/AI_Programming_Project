#NESTED IF
distance=float(input("Enter distance:"))

if distance>=0 and distance<=100:
    print("The cost is shillings 5")
elif distance>100 and distance<=500:
    print("The cost of shilings 8")
elif distance>500 and distance<1000:
    print("THe cost is shilings 10")
else:
    if distance>10000:
        print("You have been awarded 20% discount your cost is shilling 10")
    else:
        print("The cost is shillings 12")