#Gross salary  nHiF
#Prmium Rates

Gross=float(input("Enter Gross income: "))
if Gross<0:
    print("Error")
elif Gross>=0 and Gross<6000:
    print("monthly contribution is 150.00")
elif Gross>=6000 and Gross<8000:
    print("monthly contribution is 300.00")
elif Gross>=8000 and Gross<12000:
    print("monthly contribution is 400.00")
elif Gross>=12000 and Gross<15000:
    print("monthly contribution is 500.00")
elif Gross>=15000 and Gross<20000:
    print("monthly contribution is 600.00")
elif Gross>=20000 and Gross<25000:
    print("monthly contribution is 750.00")
elif Gross>=25000 and Gross<30000:
    print("monthly contribution is 8500.00")
elif Gross>=30000 and Gross<50000:
    print("monthly contribution is 1000.00")
elif Gross>=50000 and Gross<100000:
    print("monthly contribution is 1500.00")
else:
    print("monthly contribution is 2000.00")