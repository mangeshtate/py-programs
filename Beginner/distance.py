#Finding Distance between 2 given coordinates
import math
#x1=int(input("Enter values of x1:"))
#y1=int(input("Enter values of y1:"))
x1,y1=map(int, input("Enter values of x1,y1:").split(","))#Alternative
# x2=int(input("Enter values of x2:"))
# y2=int(input("Enter values of y2:"))
x2,y2=map(int, input("Enter values of x2,y2:").split(","))#Alternative
dif=(x2-x1)**2+(y2-y1)**2
d=math.sqrt(dif)
print("Distance between given coordinates is",d)