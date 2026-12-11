#endswith() method checks if the string ends with a given value.If yes then returns True else False 
str1="Welcome to Console!!!"
print(str1.endswith("!!!"))#o/p:True

#We can also check for a value in betwwen the string by providing the start and end index position

str1="Welcome to Console!!!"
print(str1.endswith("to",4,10))#o/p:True
print(str1.endswith("C",3,13))#o/p:False