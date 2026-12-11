'''Two types of Typecasting
1.Implicit Conversion
2.Explicit Typecasting
'''

print("-----Explicit Typecasting------")

string="15"
num=7
string_number=int(string)#throws error if given input in not valid integer #Explicit 
sum=num+string_number
print("The Sum of both numbers is:",sum)

print("-----Implicit Typecasting------")

a=7
print(type(a))#Prints "int" #Implicit 
b=3.0
print(type(b))#prints "float"
c=a+b
print(c)
print(type(c))#Prints float as float has higher order than int