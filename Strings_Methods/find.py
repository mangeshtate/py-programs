#find() method searches for the firts occurrence of given value and returns the index where it is present.
#If given value is absent from the string then it returns -1

str1="He's name is Dan.He is an honest man."
print(str1.find("is"))#10
print(str1.find("'"))#2
print(str1.find("z"))#-1

#As we can see,this method is somewhat similar to the index() method.The major difference being that index() raises an exception if value is absent whereas find() does not