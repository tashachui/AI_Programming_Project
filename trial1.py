#Comparison and logical operators
#student grading program
# marks=40

marks=float(input('Enter Student Marks: '))

if marks<0:
    print('Invalid Input')
    marks=float(input('Please Re-enter marks: '))
elif marks>0 and marks<30:
    print('Below average')
elif marks>=30 and marks<40:
    print('Average')
elif marks>=40 and marks<70:
    print('Above average')
elif marks>=70 and marks<=100:
    print('Exellent')
else:
    print('Invalid!')