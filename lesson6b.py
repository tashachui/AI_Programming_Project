#we now use our lesson6a.py modules here
#we use the keyword import

#method 1
import lesson6a
#Accessing function in lesson6a
#we name the filesource and dot to access the functions
lesson6a.add()
lesson6a.subtract()


#method 2
from lesson6a import add,subtract,bmi
add()
subtract()
bmi(60,1.8)

#method 1
import lesson6a
lesson6a.bmi(59,1.8)
 #bmi
def ans():
    height=float(input("height:"))
    weight=float(input("weight :"))
    lesson6a.bmi(height,weight)
ans()


