#index() method searches for the first occurrence of the given value and returns the index where it is present.
#If given value is absent from the string then it raises an exception

str1="He's name is Dan.He is an honest man."
print(str1.index("is"))#10
print(str1.index("'"))#2
# print(str1.index("z"))#Will give error as substring not found

#string.index finds the occurrence of a given value and returns the index value of the position however, if it is unable to find it will give an error causing the program to exit