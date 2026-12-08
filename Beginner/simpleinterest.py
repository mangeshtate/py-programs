p=int(input("Enter Principal Amount:"))
r=float(input("Enter Rate(in %):"))
t=int(input("Enter time(in years):"))
s=(p*r*t)/100
a=p+s
print("Simple Interest of given amount is",s,"for given data")
print("Total Amount is",a,"for given data")